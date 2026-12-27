# Qwen 编码能力 & 效率基准测试 (qwen3.8-27b, profile=qwen3.8-27b-ninfer)

时间: 2026-12-27 20:16:52
硬件: RTX 5090D 24G
服务端: llama-swap @ http://localhost:8080/v1/chat/completions -> llama-server :5802
每任务运行: 3 次
reasoning_effort: medium  |  max_tokens: 32768

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5802/props

**进程** (PID 121947, port 5802):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 200000
  --context-capacity auto
  --memory-headroom 0B
  --no-vision
  --media-cache-capacity 1B
  --max-concurrency 1
  --kv-dtype nvfp4
  --spec dflash2
  --draft-tokens 7
  --proposal-head optimized
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --thinking-budget 8192
  --port 5802
  --model-id local-qwen3.8-27b
```

> \* 速度为客户端估算: 生成速度=输出Tok/首Tok后耗时, Prompt速度=输入Tok/首Tok延迟; 总Tok 来自 API usage (精确)。
> 推理词数/代码词数为按空格分词的估算值 (非精确token数)。
> 通过率分两类: **严格**=strict 任务 (代码自带测试必须全过, 看退出码), **冒烟**=smoke 任务 (stderr 无 Traceback 即通过, **不看退出码** —— CLI 缺参数和演示脚本故意留的失败用例都不是崩溃)。
> 缺第三方依赖 (env_issue) 的运行单独剔除, 不计入任何通过率分母。

## qwen3.8-27b -- 无数据

## 对比总结

| 指标 | qwen3.8-27b |
|------|-------|
| 首字延迟-推理 (s) | N/A |
| 首字延迟-代码 (s) | N/A |
| 总耗时 (s) | N/A |
| 生成速度 (tok/s)* | N/A |
| Prompt 速度 (tok/s)* | N/A |
| 推理词数(估) | N/A |
| 代码词数(估) | N/A |
| 代码通过率(严格/自带测试) | N/A |

## 代码输出样例
