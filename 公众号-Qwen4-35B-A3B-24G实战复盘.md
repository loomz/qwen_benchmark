# 24G 5090D 跑 Qwen4-35B-A3B：Basalt NVFP4 实战复盘与参数调优

> **一句话总结**：在 24G 的 5090D 上跑 Qwen4-35B-A3B，关键是**别想着把 32 GiB 的包塞进显存**——让 MoE 专家全部驻留 VRAM、把 20B 参数的 n-gram（PLE）表留在 NVMe 上按需 4 KiB 读取，再用 `--kv int8` 和投机解码把速度拉到 **680–760 tok/s**。本文所有数字都来自我们自己的实测日志与基准脚本，官方规格引自 ModelScope 模型卡。

**实测环境**：RTX 5090 D v2（24455 MiB）+ 62 GB 内存 + 致态 TiPlus7100 4TB NVMe + Basalt v0.7.2 + `Qwen4-35B-A3B-NVFP4.basalt`（32.02 GiB）

---

## 一、先看清模型：官方模型卡说了什么

来源：[ModelScope · Qwen/Qwen4-35B-A3B](https://www.modelscope.cn/models/Qwen/Qwen4-35B-A3B)（Apache-2.0，`image-text-to-text`，下载量 43,908）

### 1.1 参数构成：35B 只是"主干"

官方 Model Overview 原文要点：

| 项目 | 官方数值 |
|---|---|
| 类型 | Causal Language Model **with Vision Encoder**（多模态） |
| 参数 | **35B（激活 3B）+ 20B n-gram embedding + 2B MTP** |
| 隐藏维度 | 2048 |
| Token Embedding | 248320（padded） |
| **N-gram Embedding** | **10,000,000 条（bigrams/trigrams，位于 layer 2）** |
| 层数 | 40 |
| 层布局 | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| MoE | **256 个专家，激活 8 routed + 1 shared**，专家中间维 512 |
| MTP | 1 层，多步训练 |
| **原生上下文** | **1,048,576（1M）** |

Gated DeltaNet（线性注意力）：V 32 头 / QK 16 头，head dim 128。
Qwen Sparse Attention：Q 16 头 / KV 2 头，head dim 256，RoPE dim 64，索引器为 MQA（4 Q 头 + 1 共享 K 头，head dim 128），预算 512 blocks 或 2048 tokens。

**这张表里对 24G 玩家最要命的两行**：

1. `+ 20B n-gram embedding` —— 这是一块**独立于主干的巨大查表**，官方明确说它"improves model quality without extra compute or accelerator memory overhead"，前提是**你不把它放进显存**。
2. `1,048,576 natively` —— 原生 1M 上下文。24G 卡上谈 256K 已经是妥协，谈 1M 纯属想太多。

另外注意官方 2026/12/07 的更新说明：**MTP 模块被更新以提升生成速度，主干权重未变，输出质量不受影响**。这直接关系到下面的投机解码表现。

### 1.2 官方推荐采样参数（很多人忽略）

| 模式 | temperature | top_p | top_k | min_p | presence_penalty | repetition_penalty |
|---|---|---|---|---|---|---|
| Thinking | **1.0** | **0.95** | 20 | 0.0 | 0.0 | 1.0 |
| Non-thinking | 0.7 | 0.80 | 20 | 0.0 | 1.5 | 1.0 |

官方还建议：`presence_penalty` 可在 0–2 之间调用来抑制无限重复，但**调太高可能出现语种混杂并轻微掉性能**。

输出长度建议（在 1M 上下文内）：推理内容最多 **262,144** tokens，最终回答最多 **131,072** tokens。

### 1.3 思考控制：`reasoning_effort`

官方支持档位只有四个：**`xhigh` / `high` / `low` / `off`**，默认 `high`，且 `preserve_thinking` 默认开启。`enable_thinking=False` 等价于 `reasoning_effort="off"`。

官方一句很实在的提醒（原文直译）：

> 在多轮 agentic 任务中，**更低的 reasoning effort 不一定缩短任务总耗时**。它可能让单轮响应更快，但也可能导致分析不足、失败更多、反复重试，反而增加总延迟和 token 消耗。

### 1.4 Tokenizer：官方自己就警告过 ID 不一致

官方原文要点：随权重发布了 **Qwen4 Tokenizer/Processor 参考实现**，带原始 BPE 词表，依赖 `tiktoken`，创建 tokenizer 实例需要 `trust_remote_code=True`，**官方建议使用这个实现**。

而 `tokenizer-compat/` 里的 Jinja 模板**仅供向后兼容**，官方明说：

> 虽然它产出的格式化文本相同，但**得到的 token ID 可能不同**，因为参考实现在 ID 层面区分控制 token 与普通 token。

这条后面第七节会再提——它是我们这次踩坑的认知基础。

---

## 二、算一笔账：24G 为什么放不下"全量"

不用听社区传言，直接算：

| 项目 | 数值 | 来源 |
|---|---|---|
| 官方 BF16 仓库 | **105.8 GiB**（33 个 safetensors 分片，113.6 GB） | ModelScope 文件列表实测求和 |
| 我们用的 NVFP4 包 | **32.02 GiB**（34,384,266,513 B） | 本地文件实测 |
| 显卡可用显存 | **24455 MiB ≈ 23.9 GiB** | `nvidia-smi` |
| Basalt 实际占用 | **21838 MiB ≈ 21.3 GiB** | `nvidia-smi --query-compute-apps` |

32.02 GiB 的包对 23.9 GiB 的卡，**差 8 GiB，物理上就是放不下**。所以问题从来不是"要不要量化"，而是：

> **这 32 GiB 里，哪些必须进显存，哪些可以留在外面？**

Basalt 给出的答案（来自引擎启动日志，逐行可查）：

```text
[server] placed   ram 0.5GiB 0.2s
[server] placed   cuda0 19.1GiB 3.1s
[server] loaded   19.6GiB 6.7s  cuda0=19.1GiB ram=0.5GiB
```

**19.6 GiB 驻留 + 12.4 GiB 留在 NVMe 上按需读**——这才是 24G 能跑起来的真正原因。

---

## 三、启动命令（原样，已从进程 cmdline 核对）

```bash
BASE_DIR="/home/loomz/.llama.cpp/basalt"
BIN="$BASE_DIR/basalt-v0.7.2-linux-x64/bin/basalt"
MODEL="$BASE_DIR/models/Qwen4-35B-A3B-Basalt/Qwen4-35B-A3B-NVFP4.basalt"

python3 -m serve.server \
  --engine-bin "$BIN" \
  --model "$MODEL" \
  --max-context 262144 \
  --kv int8 \
  --ple-io direct \
  --spec 8 \
  --max-running 1 \
  --prefill-cpu-share 0.0 \
  --alias local-llm
```

启动后引擎自己打印的一行，就是最权威的"当前配置回执"：

```text
[server] local-llm  ctx=262144 kv=int8 ple-io=direct prefill-cpu-share=0.0
         max-running=1 spec=8 temp=1.0 top_p=0.95 top_k=20
```

注意最后三个：**服务端默认采样参数 `temp=1.0 / top_p=0.95 / top_k=20`，正好等于官方推荐的 Thinking 模式参数**。你不在请求里覆盖，就是官方建议值。（我们基准脚本覆盖了它，见第八节的坦白。）

### 参数逐条对照引擎文档

下面每条"为什么"都引自 `basalt --help` 原文，不是社区传说：

| 参数 | 引擎文档原文 / 默认值 | 我们的选择与理由 |
|---|---|---|
| `--max-context 262144` | `KV/state capacity (default 8192)` | 24G 上的现实上限。原生 1M 别想 |
| `--kv int8` | `int8 codes + fp16 scale per 64 values, **half the VRAM**; default fp16` | 24G 长上下文的刚需。另有 `nvfp4`/`q4_0`/`k8v4`/`k8v5`/`fp8` 可选 |
| `--ple-io direct` | `direct (default): **4 KiB SSD reads, the table stays out of the engine's memory**; ram: mmap with the whole table locked in RAM at start` | 20B n-gram 表不进显存的关键。**这本来就是默认值** |
| `--spec 8` | `default: the pack's drafter decides, **8 with an MTP drafter** and 6 with a DSpark or DFly2 one` | 8 不是"社区黄金档位"，**它就是 MTP drafter 的引擎默认值**。显式写出来只是为了可读 |
| `--max-running 1` | `default 1; ... **1 is the same as leaving it out**` | 同上，默认值。写出来是为了表明"单请求"是有意的 |
| `--prefill-cpu-share 0.0` | `share of the streamed prompt experts the CPU computes, 0 to 1 (**default 0.6**; 0 = the GPU streams them all). ... **a weaker CPU may prefer a lower value**` | **这是本文唯一真正"调"了的参数**。见下 |

#### 为什么 `--prefill-cpu-share` 必须改成 0

启动日志里有一条明确的硬件警告：

```text
[server] warning: this CPU has no AVX-512: the expert kernels run on AVX-2
         (multi-token for the i-quant gate/up rows)
```

这台机器没有 AVX-512，专家内核跑在 AVX-2 上。而 `--prefill-cpu-share` 的默认值是 **0.6**——意味着 60% 的流式 prompt 专家要交给这颗"没有 AVX-512 的 CPU"去算。引擎文档自己都写了"a weaker CPU may prefer a lower value"，设为 `0.0` 就是让 GPU 全包。

实测效果在第五节：未缓存 prompt 的预填充能跑到 **29,237 tok/s** 均值。

---

## 四、显存到底花在哪：把日志逐行翻译一遍

这是最容易被误传的一节。我们直接贴原始日志。

### 4.1 显存侧（cuda0 = 19.1 GiB）

引擎日志：

```text
basalt generate: expert cache auto: 19.43 GiB free, 700 MiB reserved
                 (+0 MiB for the draft head, +347 MiB for what the start loads after,
                  +61 MiB for the first requests) -> 10240 slots
basalt generate: expert cache 10240 slots, 16.88 GiB of VRAM
basalt generate: experts live in VRAM 16.9 GiB (100%), peer GPU 0.0 GiB (0%),
                 RAM 0.0 GiB (0%), file (SSD) 0.0 GiB (0%); 16.9 GiB in all
basalt generate: 1 slots: 0.06 GiB of KV cache and state per slot (131072 tokens)
[server] kv       0.1/3.0GiB cuda0 elastic slots=1 ceiling=262144
```

翻译成人话：

- **专家 16.9 GiB，100% 在显存里，SSD 上 0 GiB**。256 个专家、每 token 激活 8+1 个，这块是刚需，必须进显存。专家缓存开了 **10240 个 slot**。
- **KV 启动时只占 0.1 GiB**，弹性上限 3.0 GiB（`ceiling=262144`）。引擎原话：`elastic KV: 4096 cells backed per session, the other 1.43 GiB of KV are the expert cache's last 867 slots until a request needs them`——**KV 不够时是从专家缓存尾部"借页"的，请求结束立刻还**。
- 所以"设了 256K 上下文、显存却没涨"不是没生效，是**弹性 KV 还没被触发**。

### 4.2 内存侧（ram = 0.5 GiB）——这里流传着一个错误说法

很多文章（包括我们之前的草稿）说这 0.5 GiB 是"PLE 热行缓存"。**不对。**

引擎日志写得很清楚：

```text
basalt generate: .../Qwen4-35B-A3B-NVFP4.basalt experts (largest blob 1.77 MB),
                 token embedding Q8_0 in mapped host memory (515 MiB, 0.1 s),
                 its first 8192 rows in VRAM (17.0 MiB)
```

**515 MiB ≈ 0.5 GiB，这是 Q8_0 量化的 token embedding 本体**，放在 mapped host memory 里，只有前 8192 行（17.0 MiB）进显存。

验算一下也对得上：248320 × 2048 = 508,559,360 个参数，Q8_0 约 1 字节/参数 ≈ 515 MiB。完全吻合。

而真正的 PLE 行缓存是另一个独立参数：

```text
--ple-row-cache N   bounded cache of fetched rows, 90 B each
                    (default 1048576; 0 = off)
```

默认 1,048,576 行 × 90 B ≈ **90 MiB**，量级和 0.5 GiB 差了一个数量级。

### 4.3 还有一块容易被漏掉的：10.44 GiB 的 page-locked 内存

```text
basalt: FileExpertSource: allocating 10.44 GiB page-locked cache complement
basalt: FileExpertSource: mapped pinned cache complement ready: resident 10.44 GiB,
        pinned 10.44 GiB in 5 s; page-locked and mapped
basalt generate: resident RAM mode: 10.44 GiB of experts in RAM (page-locked),
                 10240 in the GPU cache; adaptive swaps exchange them with the GPU cache
                 (no file reads)
```

**Basalt 还会在系统内存里 page-lock 约 10.4–11.9 GiB 作为专家缓存的"后备层"**，和 GPU 缓存之间做自适应换入换出，全程不读文件。后续几次启动这个值涨到了 11.86 / 11.93 GiB。

这解释了为什么 62 GB 内存的机器上，Basalt 一启动就吃掉十几 GB——**这是设计如此，不是泄漏**。

### 4.4 那 12.4 GiB 到底在哪

```text
basalt generate: PLE on, table 160003584 rows of .../Qwen4-35B-A3B-NVFP4.basalt
basalt generate: the SSD is kept awake while rows are read: one page of the table
                 after 40 ms without a read, until 60 s after the last request
```

PLE（n-gram）表**共 160,003,584 行**，就躺在 `.basalt` 文件里，按需从 NVMe 读。引擎甚至专门做了"让 SSD 别睡着"的保活：40 ms 没读就读一页，最后一次请求后再保活 60 秒。

算一下：包 32.02 GiB − 驻留 19.6 GiB ≈ **12.4 GiB 是这部分留在盘上的内容**。

> ⚠️ **更正一处流传数据**：不少文章写"PLE 表约 20.3 GiB"。按我们实测的包大小和驻留量反推是 **约 12.4 GiB**。20.3 GiB 这个数我们没有找到任何依据，建议不要引用。

---

## 五、实测性能数据

### 5.1 编码能力基准（`model_bench.py`）

**测试口径**：5 个任务（Fibonacci 记忆化 / LRU Cache / 异步任务队列 / SQL Parser / HTTP 下载器），每任务 3 次，**共跑了 7 轮 = 105 条结果**，全部 `reasoning_effort=medium`，`max_tokens` 从 16384 逐步调到 32768。

**生成速度（客户端估算，n=105）**：

| 指标 | 值 |
|---|---|
| 均值 | **681.0 tok/s** |
| 中位数 | 653.4 tok/s |
| P25 / P75 | 623.6 / 729.2 tok/s |
| 最小 / 最大 | 584.9 / 876.7 tok/s |
| **7 轮均值的极差** | **674.4 – 690.5 tok/s（2.4%）** |

轮与轮之间的一致性相当好，说明这套配置是稳的，不是碰运气。

**分任务速度**：

| 任务 | 难度 | 生成 tok/s |
|---|---|---|
| LRU Cache | medium | **798.9** |
| HTTP Downloader | hard | 714.2 |
| Async Task Queue | hard | 645.6 |
| Fibonacci Memoization | easy | 627.9 |
| SQL Parser | hard | **618.6** |

**延迟**：

| 指标 | 范围（7 轮均值） |
|---|---|
| TTFT-推理（首个 thinking token） | **0.03 – 0.07 s** |
| TTFT-代码（首个 text token） | 7.10 – 9.30 s |
| 单任务总耗时 | 9.90 – 12.37 s |

**0.05 秒的推理首字延迟**是这次最惊喜的数字——投机解码 + prompt 缓存共同作用的结果。

**通过率**（后 3 轮改用新口径：严格 = 代码自带测试必须全过；冒烟 = stderr 无 Traceback 即通过，不看退出码）：

| 轮次 | 严格通过率 | 冒烟通过率 | 用例级 |
|---|---|---|---|
| 第 5 轮 | 3/9 (33%) | 4/6 (67%) | 44/60 |
| 第 6 轮 | 5/9 (56%) | 3/6 (50%) | 41/51 |
| 第 7 轮 | 3/9 (33%) | 6/6 (100%) | 30/35 |

分任务看，**SQL Parser 是稳定的短板**：三轮严格通过率全是 **0/9**。LRU Cache 在 1/3、3/3、0/3 之间剧烈摆动，Fibonacci 是 2/3、2/3、3/3。

> 这里必须诚实地说一句：**同配置同任务，通过率在 33%–56% 之间跳**。原因见第八节——我们的采样参数偏离了官方推荐，而且没加 `--reproducible`。

### 5.2 EvalPlus HumanEval+（`evalplus_bench.py`，164 题全量）

**口径**：greedy（temp=0），`max_tokens=8192`，未覆盖服务端采样参数，0 次请求错误，164/164 全部 `finish_reason=stop`。

| 指标 | 值 |
|---|---|
| **pass@1 (base)** | **0.963（158/164）** |
| **pass@1 (base+plus)** | **0.909（149/164）** |
| 总生成时间 | 225.5 s |
| 总输出 tokens | 171,736 |
| **整体生成速度（Σtok/Σt）** | **761.6 tok/s** |
| 逐题速度 mean / median | 743.6 / 741.8 tok/s |
| 逐题速度 min / max | 541.8 / 959.0 tok/s |
| 平均每题输出 | 1047.2 tokens |
| 平均每题 prompt | 186.0 tokens |

**失败题分布**：

- base 失败 6 题：HumanEval/32、93、103、116、145、160
- 仅 plus 失败 10 题：22、55、76、91、99、124、132、141、151、163

也就是说，**在增强测试用例上多掉的 9 题，全部是"基础用例过了但增强用例挂了"**——典型的边界条件覆盖不足，不是完全不会写。

**思考量**：164 题**没有一题是零思考**（`reasoning_chars` 最小 12、中位 498、最大 22186，平均 1436 字符）。这印证了官方"默认 `reasoning_effort=high`"的说法——即使 greedy 解码，模型也每题都在想。

**一个反直觉的发现**：输出 token 数与生成速度的相关系数只有 **−0.124**。也就是说，**"生成得越多速度越慢"在这台机器上基本不成立**——最慢的几题（HumanEval/53、23）反而只输出了 250 多个 token。速度瓶颈不在输出长度上。

### 5.3 引擎侧观测（`qwen4.log`，69 个被记录的请求）

这一节的数据来自引擎自己的日志，和上面的客户端估算**测量口径不同**，分开列避免混淆。

**解码**：

| 指标 | 值 |
|---|---|
| 每窗口生成速度 | mean 491.1 / median 472.0 tok/s（区间 361.8 – 805.4） |
| 仅统计 ≥100 token 的窗口 | mean 495.7 / median 482.4 tok/s |

**投机解码实测（`--spec 8`）**：

| 指标 | 值 |
|---|---|
| 草稿接受率 `acc` | **mean 65.7% / median 65%**（min 52%，max 88%） |
| 接受率 ≥70% 的窗口占比 | 18% |
| 接受率 <60% 的窗口占比 | 8% |
| 每窗口产出 `dl` | mean 2.70 / median 2.60（min 1.8，max 5.1） |

**这才是 `--spec 8` 的真实画像**：不是"8 就是最优"，而是**平均接受率 65.7%、平均每窗口吐出 2.7 个 token**。接受率高的窗口能到 88%（dl=5.1），低的只有 52%（dl=1.8）。想调优的话，`--drafter` 和 `--relaxed-drafting` 是下一步该试的旋钮——但注意后者官方明确标注"**NOT the exact sampling distribution**"。

**预填充**：

| 场景 | 样本数 | 均值 | 区间 |
|---|---|---|---|
| 未缓存 prompt | 15 | **29,237 tok/s** | 13,394 – 32,274 |
| 命中缓存的 prompt | 40 | 16,613 tok/s | 3,058 – 24,333 |
| **prompt 缓存命中率** | — | **83.7%**（中位 83.6%，最高 98.4%） | — |

83.7% 的缓存命中率意味着**日常多轮对话里，大部分 prompt 根本不用重算**。这是 0.05 秒 TTFT 的真正来源。

引擎还提示了流式专家的路径：`prompt chunks stream every expert from 3072 tokens on (47.7 GB/s link)`——prompt 超过 3072 token 后开始流式送专家，走的是 47.7 GB/s 的链路。

**一个真实踩到的坑**：64 次请求里有 1 次触发了

```text
[server] warning: max tokens reached while thinking, no answer
           (set reasoning_budget_tokens, or start with --reasoning-budget-tokens)
```

**思考把 token 预算吃光了，一个字的答案都没吐出来。** 引擎给了明确的解法：设 `--reasoning-budget-tokens`。日志里能看到几种预算档：`thinking budget 196565 / output cap 262108`、`12272 / 16384`、`1568 / 2112`。**长任务一定要留足余量，或者显式设思考预算。**

---

## 六、`--ple-io direct` 还是 `ram`？看你的空闲内存

引擎文档原文：

```text
--ple-io direct|ram
    n-gram table reads.
    direct (default): 4 KiB SSD reads, the table stays out of the engine's memory;
    ram: mmap with the whole table locked in RAM at start
```

**怎么选：**

- **`direct`（默认）**：表留在盘上，4 KiB 粒度按需读。我们这台 62 GB 内存的机器用的就是它，实测**没有成为瓶颈**——因为 PLE 是稀疏查表，NVMe 随机读完全扛得住，而且引擎还做了 SSD 保活（40 ms 无读就读一页，请求后再保活 60 s）。
- **`ram`**：启动时把**整张表 mmap 并锁进内存**。注意是"整张表"，不是"热行"。

**这台机器的具体判断**：62 GB 总内存，Basalt 启动时报告 `44.3–48.6 GiB free`，但**它自己已经 page-lock 了 10.4–11.9 GiB 做专家缓存后备层**。再把整张 PLE 表锁进内存，剩下的余量非常危险——一旦开始换页，速度会比 `direct` 更差。

**结论：内存不超过 64 GB，老实用 `direct`。** 想试 `ram` 的话，验证方法很简单：改参数重启，看启动日志里 `placed ram` 的数值——`direct` 是 **0.5 GiB**（token embedding），`ram` 会跳到 **十几 GiB 量级**。

顺带一提，引擎还有个相关的保命参数：

```text
--stall-seconds N   --serve: end the engine when a request's heartbeat stops for N s
                    and restart it, rather than leave a stuck kernel holding the GPU
                    (default 60, 0 = never).
                    A prompt layer reading experts from the SSD can take longer than a decode step
```

默认 60 秒，注释里明确说了"从 SSD 读专家的 prompt 层可能比一个解码步还慢"——**这是引擎作者自己承认 SSD 路径存在长尾**，但默认值给得足够宽容。

---

## 七、Tokenizer：Basalt 用户要确认的是"血统"，不是模板

回到第 1.4 节官方那段话：`tokenizer-compat/` 的 Jinja 模板产出的**文本相同但 token ID 可能不同**。

这个坑主要砸在**高度依赖 Jinja 聊天模板的工具链**上（llama.cpp / ollama 那一类）。而 Basalt 的 `.basalt` 包是**自包含**的——词表、BPE merges、源张量全部打包在一个文件里，引擎内部按自己的规则处理，**不需要你手动替换任何模板**。

所以对 Basalt 用户，唯一要做的事是：**确认包的来源可靠。**

我们这次的实测情况：

| 项目 | 值 |
|---|---|
| 下载源 | ModelScope **`megaminiplayer/Qwen4-35B-A3B-Basalt`**（由包内 `.mdl` 元数据确认） |
| 文件 | `Qwen4-35B-A3B-NVFP4.basalt` |
| 大小 | 34,384,266,513 B（32.02 GiB） |
| SHA256 | `82D6BDEE6EC49ECF56BA38C55265D698D0954070CA8089C368820C14BFDD9371` |

**建议**：国内优先用 ModelScope 镜像下载（速度快），下载完**核对 sha256**。如果要更严格，可以做一次 A/B：同一段文本，分别用包内 tokenizer 和官方 `tiktoken` 参考实现编码，对比 token ID 序列是否一致。

---

## 八、`reasoning_effort` 的真相：我们差点被自己的报告骗了

这一节是全文最重要的踩坑记录。

### 8.1 报告里写着 `medium`，实际上跑的是默认档

我们的基准脚本 7 轮全部标注 `reasoning_effort: medium`。但去翻每轮的 JSON，**每一条记录的字段都是**：

```json
"effort": "medium",
"rendered_effort": "",
"effort_confirmed": false,
"effort_detail": ""
```

**`effort_confirmed` 全是 `false`，`rendered_effort` 全是空串。**

原因：脚本里配置的校验路径是 `~/.llama.cpp/logs/Qwen4-35B-A3B-basalt.log`，而 **Basalt 根本不写这个文件**（它的引擎日志在 `~/.cache/basalt/<hash>/engine.log`，服务端日志在 `~/.llama.cpp/basalt/run/qwen4.log`）。那个校验函数在这套后端上**结构性失效**——它一直在 grep 一个不存在的文件里的关键字。

### 8.2 Basalt 上 `reasoning_effort` 到底是什么机制

实测结论：

- **它是被尊重、被校验的**。传一个不存在的值会返回 HTTP 400：
  `unknown reasoning effort 'bogus': use none, low, medium, high or max`
- **但整个机制就是注入一句话**，作为 system message：
  `Reasoning effort is set to <level>.`
  这就是全部的 prompt 差异，没有别的。
- **`medium` 不是真实档位**。Qwen4 的原生档位是 `xhigh / high / low / off`，Basalt 的 `effort_level()` 把 `medium` 映射到 `high`——**`medium` 和 `high` 渲染出的 prompt 字节完全相同**。
- **不传 `reasoning_effort` 字段，也等于 `high`**（官方默认）。
- 注意上面那条 400 报错里列的 `none / low / medium / high / max` 是 **Basalt 自己的别名表**，不是 Qwen 官方档位。别把它当成官方规范写进文章。

### 8.3 这直接解释了 5.1 节那个"通过率 33%–56% 乱跳"

既然 `medium` ≡ `high` ≡ 默认，那 7 轮跑的其实是**同一个配置**。既然同一个配置，为什么 SQL Parser 三轮全挂、LRU Cache 却在 1/3 和 3/3 之间摆？

看同一个任务跨 7 轮的推理 token 量分布：

| 任务 | min | median | max |
|---|---|---|---|
| LRU Cache | **6** | 95 | 681 |
| HTTP Downloader | **0** | 761 | 2449 |
| Fibonacci Memoization | 262 | 786 | 1766 |
| Async Task Queue | 1289 | 3296 | 5262 |
| SQL Parser | 3146 | 5254 | **9231** |

**LRU Cache 最少一次只想了 6 个 token，最多想了 681 个。** 一句模糊的自然语言指令（"Reasoning effort is set to high."）配上非零温度，产出就是这个量级的双峰分布。**噪声底噪比任何 effort 档位的效应都大。**

### 8.4 那 `low` 有没有用？有

实测 `low` **确实能压住思考**（推理词数 0–6 vs 高档位的 60–950）。所以：

- 想省 token、要快速响应：`low` 或 `off`，**有效**；
- 想在 `high` / `medium` / `xhigh` 之间调深度：**在 Basalt 上目前是无效操作**，差异全在采样噪声里。

### 8.5 方法论修正清单

如果我们重跑，会改这几处：

1. **采样参数改回官方推荐**：Thinking 模式 `temperature=1.0, top_p=0.95, top_k=20`。我们脚本里写死的是 `temp=0.3, top_p=0.9`，**偏离官方建议**，这是噪声偏大的重要来源。
2. **加 `--reproducible`**：引擎文档原文——`decisions use fixed costs instead of measured times, so greedy requests replayed one at a time repeat their text and expert placement (benchmarks)`。**这就是为跑分准备的开关**，我们没用。
3. **修掉 effort 校验**：改用 Basalt 自己的 `/apply-template`（免费渲染 prompt）或 `/api/monitor`（抓实时请求），别去 grep 一个不存在的日志文件。
4. **报告里别再写 `medium`**：它等于 `high`，写出来只会误导读者。
5. **明确标注通过率口径**：严格（自带测试全过）和冒烟（无 Traceback）是两个数，混在一个"通过率"里毫无意义。

---

## 九、最终配置清单

```bash
python3 -m serve.server \
  --engine-bin "$BIN" \
  --model "$MODEL" \
  --max-context 262144 \
  --kv int8 \
  --ple-io direct \
  --spec 8 \
  --max-running 1 \
  --prefill-cpu-share 0.0 \
  --alias local-llm
```

**只有 `--prefill-cpu-share 0.0` 是真正需要动脑的**，其余都是默认值或明示化。

**日常使用三件事：**

1. **长任务留足输出余量，或显式设 `--reasoning-budget-tokens`**——我们真的遇到过"思考吃光预算、一个字没吐"的情况。
2. **PLE 留在 SSD（`direct`）**，除非你的空闲内存远超 64 GB 再考虑 `ram`。
3. **跑分前加 `--reproducible`，采样参数用官方推荐值**，否则你的通过率会在 33%–56% 之间随机漂移。

---

## 十、写在最后

24G 跑 Qwen4-35B-A3B，不是"把 35B 硬塞进显存"，而是一道分配题：

- **16.9 GiB 专家**，必须进显存，100% 驻留；
- **0.5 GiB token embedding**，放内存，Q8_0；
- **0.1 → 3.0 GiB 弹性 KV**，从专家缓存尾部借页，用完就还；
- **约 12.4 GiB 的 PLE 表**，留在 NVMe，4 KiB 按需读；
- **10.4–11.9 GiB page-locked 内存**，做专家缓存的后备层。

合计显存 21.3 GiB / 23.9 GiB，换来 **681 tok/s（编码任务）/ 761.6 tok/s（HumanEval+）/ 0.963 pass@1** 和 **0.05 秒的推理首字延迟**。

而这次复盘最大的收获其实不在参数上：**我们自己跑了 7 轮、105 条结果，才发现报告里那个 `reasoning_effort: medium` 从头到尾都是假的**——它等于 `high`，而校验代码一直在 grep 一个不存在的日志文件。**跑分工具本身也需要被跑分。**

---

## 附：数据来源与可复现信息

| 数据 | 来源 |
|---|---|
| 官方架构 / 参数 / 采样建议 / reasoning_effort / tokenizer 说明 | ModelScope `Qwen/Qwen4-35B-A3B` 模型卡 README（2026-12-10 抓取） |
| 官方 BF16 仓库体积 105.8 GiB | ModelScope 文件列表 API 求和（33 分片） |
| 显存 / 内存 / 磁盘型号 | `nvidia-smi`、`free -g`、`lsblk`（2026-12-10） |
| 启动日志、专家分布、KV 弹性、PLE 行数 | `~/.llama.cpp/basalt/run/qwen4.log`、`~/.cache/basalt/<hash>/engine.log` |
| 参数默认值与语义 | `basalt --help`（v0.7.2）原文 |
| 编码基准 105 条 | `results/2026-12-10/benchmark_qwen4-35b-a3b_*.json`（7 轮） |
| EvalPlus 164 题 | `results/2026-12-10/evalplus_qwen4-35b-a3b_20261210_012012/` |
| 模型包 | ModelScope `megaminiplayer/Qwen4-35B-A3B-Basalt`，SHA256 `82D6BDEE…D9371` |

> **关于外部宣称数据**：网络上流传的一些数字（如"官方 RTX 5090 实测 555 tok/s 对话解码 / 1,187 tok/s 结构化输出"、"专家命中率 99%"、"NInfer 工件 21.22 GiB / 31.8–33.2 GiB"、"24G 可跑 512K 上下文"），**我们均未实测，也无法从官方模型卡核实**，因此本文正文一律不引用。文中所有性能数字都出自我们自己的日志与基准脚本。