# EvalPlus HumanEval+ 基准测试报告

- **profile**: `qwen3.8-27b-ninfer`  (display: qwen3.8-27b)
- **openai_model (llama-swap)**: `local-qwen3.8-27b-ninfer`
- **端点 base_url**: `http://localhost:8080/v1`
- **数据集**: humaneval (HumanEval+ 增强测试用例)
- **解码**: greedy (temp=0)
- **max_tokens**: 8192
- **题目数**: 164
- **模型加载耗时 (warmup)**: 8.6s
- **时间**: 2026-12-27 00:07:43

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: HTTPConnectionPool(host='127.0.0.1', port=5802): Max retries exceeded with url: /props (Caused by NewConnectionError("HTTPConnection(host='127.0.0.1', port=5802): Failed to establish a new connection: [Errno 111] Connection refused"))

**进程** (PID 164594, port 5802):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 200000
  --context-capacity 5GiB
  --max-concurrency 1
  --kv-dtype nvfp4
  --spec mtp
  --draft-tokens 3
  --proposal-head optimized
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --thinking-budget 8192
  --port 5802
  --model-id local-qwen3.8-27b-ninfer
```

## 汇总

| 指标 | 值 |
|------|-----|
| pass@1 (base) | 0.982  (161/164) |
| pass@1 (base+plus) | 0.939  (154/164) |
| 总生成时间 (Σ decode) | 740.5s |
| 总输出 tokens | 160896 |
| 整体生成速度 (Σtok/Σt) | 217.3 tok/s |
| 生成速度 tok/s (mean/median/min/max) | 194.6 / 214.8 / 9.7 / 229.2 |
| 平均每题输出 tokens | 981.1 |
| 平均每题 prompt tokens | 175.0 |

## 每题明细

| task_id | base | plus | 输出tok | 生成时间(s) | 生成tok/s |
|---|---|---|---|---|---|
| HumanEval/0 | ✅ | ✅ | 1063 | 5.0 | 42.3 |
| HumanEval/1 | ✅ | ✅ | 746 | 3.5 | 31.9 |
| HumanEval/2 | ✅ | ✅ | 557 | 2.7 | 23.6 |
| HumanEval/3 | ✅ | ✅ | 258 | 1.2 | 11.5 |
| HumanEval/4 | ✅ | ✅ | 795 | 3.6 | 32.0 |
| HumanEval/5 | ✅ | ✅ | 589 | 2.7 | 26.1 |
| HumanEval/6 | ✅ | ✅ | 1239 | 5.9 | 45.6 |
| HumanEval/7 | ✅ | ✅ | 215 | 1.0 | 9.7 |
| HumanEval/8 | ✅ | ✅ | 446 | 2.0 | 18.9 |
| HumanEval/9 | ✅ | ✅ | 719 | 3.2 | 31.0 |
| HumanEval/10 | ✅ | ✅ | 1153 | 5.4 | 42.4 |
| HumanEval/11 | ✅ | ✅ | 535 | 2.5 | 22.2 |
| HumanEval/12 | ✅ | ✅ | 449 | 2.1 | 18.8 |
| HumanEval/13 | ✅ | ✅ | 497 | 2.2 | 21.6 |
| HumanEval/14 | ✅ | ✅ | 361 | 1.8 | 13.3 |
| HumanEval/15 | ✅ | ✅ | 350 | 1.7 | 15.5 |
| HumanEval/16 | ✅ | ✅ | 267 | 1.2 | 12.2 |
| HumanEval/17 | ✅ | ✅ | 700 | 3.1 | 28.3 |
| HumanEval/18 | ✅ | ✅ | 736 | 3.4 | 214.4 |
| HumanEval/19 | ✅ | ✅ | 690 | 3.1 | 219.2 |
| HumanEval/20 | ✅ | ✅ | 984 | 4.4 | 221.5 |
| HumanEval/21 | ✅ | ✅ | 527 | 2.4 | 217.2 |
| HumanEval/22 | ✅ | ✅ | 913 | 4.6 | 198.8 |
| HumanEval/23 | ✅ | ✅ | 103 | 0.5 | 201.9 |
| HumanEval/24 | ✅ | ✅ | 762 | 3.5 | 213.8 |
| HumanEval/25 | ✅ | ✅ | 1077 | 5.0 | 212.9 |
| HumanEval/26 | ✅ | ✅ | 683 | 3.1 | 216.5 |
| HumanEval/27 | ✅ | ✅ | 622 | 3.0 | 202.4 |
| HumanEval/28 | ✅ | ✅ | 235 | 1.1 | 208.2 |
| HumanEval/29 | ✅ | ✅ | 311 | 1.4 | 211.2 |
| HumanEval/30 | ✅ | ✅ | 311 | 1.4 | 214.7 |
| HumanEval/31 | ✅ | ✅ | 1745 | 8.0 | 216.9 |
| HumanEval/32 | ❌ | ❌ | 3327 | 16.1 | 205.4 |
| HumanEval/33 | ✅ | ✅ | 878 | 4.1 | 212.1 |
| HumanEval/34 | ✅ | ✅ | 318 | 1.5 | 203.5 |
| HumanEval/35 | ✅ | ✅ | 264 | 1.2 | 219.6 |
| HumanEval/36 | ✅ | ✅ | 2101 | 9.8 | 213.2 |
| HumanEval/37 | ✅ | ✅ | 826 | 3.7 | 219.5 |
| HumanEval/38 | ✅ | ✅ | 1133 | 5.3 | 212.4 |
| HumanEval/39 | ✅ | ❌ | 1236 | 5.5 | 224.8 |
| HumanEval/40 | ✅ | ✅ | 947 | 4.6 | 204.5 |
| HumanEval/41 | ✅ | ✅ | 528 | 2.6 | 196.8 |
| HumanEval/42 | ✅ | ✅ | 333 | 1.4 | 226.2 |
| HumanEval/43 | ✅ | ✅ | 956 | 4.5 | 210.9 |
| HumanEval/44 | ✅ | ✅ | 973 | 4.4 | 219.4 |
| HumanEval/45 | ✅ | ✅ | 185 | 0.8 | 207.6 |
| HumanEval/46 | ✅ | ✅ | 1399 | 6.2 | 224.6 |
| HumanEval/47 | ✅ | ✅ | 2094 | 9.6 | 217.6 |
| HumanEval/48 | ✅ | ✅ | 317 | 1.5 | 209.4 |
| HumanEval/49 | ✅ | ✅ | 628 | 3.1 | 201.0 |
| HumanEval/50 | ✅ | ✅ | 434 | 2.1 | 206.3 |
| HumanEval/51 | ✅ | ✅ | 639 | 2.9 | 219.1 |
| HumanEval/52 | ✅ | ✅ | 405 | 1.9 | 212.4 |
| HumanEval/53 | ✅ | ✅ | 154 | 0.7 | 198.1 |
| HumanEval/54 | ✅ | ✅ | 801 | 3.6 | 218.5 |
| HumanEval/55 | ✅ | ✅ | 358 | 1.7 | 211.2 |
| HumanEval/56 | ✅ | ✅ | 530 | 2.6 | 199.1 |
| HumanEval/57 | ✅ | ✅ | 737 | 3.4 | 214.9 |
| HumanEval/58 | ✅ | ✅ | 572 | 2.6 | 219.5 |
| HumanEval/59 | ✅ | ✅ | 1195 | 5.5 | 217.5 |
| HumanEval/60 | ✅ | ✅ | 431 | 1.9 | 217.8 |
| HumanEval/61 | ✅ | ✅ | 596 | 2.9 | 204.0 |
| HumanEval/62 | ✅ | ✅ | 711 | 3.3 | 210.5 |
| HumanEval/63 | ✅ | ✅ | 848 | 3.8 | 223.2 |
| HumanEval/64 | ✅ | ✅ | 816 | 3.7 | 216.7 |
| HumanEval/65 | ✅ | ✅ | 1288 | 6.1 | 208.8 |
| HumanEval/66 | ✅ | ✅ | 436 | 1.9 | 221.8 |
| HumanEval/67 | ✅ | ✅ | 887 | 4.0 | 217.9 |
| HumanEval/68 | ✅ | ✅ | 1224 | 5.6 | 216.0 |
| HumanEval/69 | ✅ | ✅ | 1017 | 4.5 | 222.4 |
| HumanEval/70 | ✅ | ✅ | 915 | 4.2 | 214.1 |
| HumanEval/71 | ✅ | ✅ | 972 | 4.5 | 212.8 |
| HumanEval/72 | ✅ | ✅ | 651 | 2.9 | 220.3 |
| HumanEval/73 | ✅ | ✅ | 928 | 4.2 | 218.8 |
| HumanEval/74 | ✅ | ✅ | 811 | 3.7 | 217.9 |
| HumanEval/75 | ✅ | ✅ | 1226 | 5.5 | 222.4 |
| HumanEval/76 | ✅ | ✅ | 2623 | 13.1 | 199.9 |
| HumanEval/77 | ✅ | ✅ | 1106 | 5.5 | 199.5 |
| HumanEval/78 | ✅ | ✅ | 607 | 2.7 | 221.8 |
| HumanEval/79 | ✅ | ✅ | 739 | 3.5 | 209.6 |
| HumanEval/80 | ✅ | ✅ | 952 | 4.4 | 213.8 |
| HumanEval/81 | ✅ | ✅ | 1070 | 4.7 | 227.9 |
| HumanEval/82 | ✅ | ✅ | 468 | 2.1 | 222.5 |
| HumanEval/83 | ✅ | ✅ | 1902 | 8.6 | 219.3 |
| HumanEval/84 | ✅ | ✅ | 892 | 3.9 | 228.8 |
| HumanEval/85 | ✅ | ✅ | 533 | 2.5 | 209.3 |
| HumanEval/86 | ✅ | ✅ | 1160 | 5.5 | 210.8 |
| HumanEval/87 | ✅ | ✅ | 1130 | 5.0 | 222.9 |
| HumanEval/88 | ✅ | ✅ | 1069 | 4.8 | 220.8 |
| HumanEval/89 | ✅ | ✅ | 1091 | 4.9 | 221.4 |
| HumanEval/90 | ✅ | ✅ | 661 | 3.0 | 214.7 |
| HumanEval/91 | ✅ | ❌ | 896 | 4.4 | 202.1 |
| HumanEval/92 | ✅ | ✅ | 716 | 3.3 | 213.3 |
| HumanEval/93 | ✅ | ✅ | 1652 | 7.6 | 215.7 |
| HumanEval/94 | ✅ | ✅ | 2211 | 9.6 | 229.2 |
| HumanEval/95 | ❌ | ❌ | 1076 | 4.9 | 216.7 |
| HumanEval/96 | ✅ | ✅ | 1090 | 4.8 | 227.0 |
| HumanEval/97 | ✅ | ✅ | 681 | 3.0 | 223.6 |
| HumanEval/98 | ✅ | ✅ | 723 | 3.3 | 218.1 |
| HumanEval/99 | ✅ | ✅ | 1292 | 5.9 | 216.0 |
| HumanEval/100 | ✅ | ✅ | 734 | 3.4 | 214.5 |
| HumanEval/101 | ✅ | ✅ | 558 | 2.8 | 196.9 |
| HumanEval/102 | ✅ | ✅ | 1014 | 4.6 | 219.7 |
| HumanEval/103 | ✅ | ✅ | 1029 | 4.6 | 224.4 |
| HumanEval/104 | ✅ | ✅ | 702 | 3.2 | 217.4 |
| HumanEval/105 | ✅ | ✅ | 1072 | 4.7 | 224.5 |
| HumanEval/106 | ✅ | ✅ | 886 | 3.9 | 226.4 |
| HumanEval/107 | ✅ | ✅ | 1028 | 4.5 | 226.4 |
| HumanEval/108 | ✅ | ✅ | 1228 | 5.6 | 216.7 |
| HumanEval/109 | ✅ | ✅ | 1472 | 6.9 | 213.1 |
| HumanEval/110 | ✅ | ✅ | 1022 | 4.8 | 210.4 |
| HumanEval/111 | ✅ | ✅ | 1027 | 4.5 | 228.0 |
| HumanEval/112 | ✅ | ✅ | 767 | 3.4 | 224.9 |
| HumanEval/113 | ✅ | ✅ | 1330 | 6.0 | 219.9 |
| HumanEval/114 | ✅ | ✅ | 841 | 4.0 | 207.5 |
| HumanEval/115 | ✅ | ✅ | 1466 | 6.6 | 221.1 |
| HumanEval/116 | ✅ | ✅ | 1613 | 7.4 | 217.3 |
| HumanEval/117 | ✅ | ✅ | 1217 | 5.6 | 213.6 |
| HumanEval/118 | ✅ | ✅ | 1563 | 7.1 | 217.5 |
| HumanEval/119 | ✅ | ✅ | 831 | 3.9 | 211.6 |
| HumanEval/120 | ✅ | ✅ | 1208 | 5.3 | 224.7 |
| HumanEval/121 | ✅ | ✅ | 688 | 3.1 | 219.8 |
| HumanEval/122 | ✅ | ✅ | 925 | 4.2 | 218.4 |
| HumanEval/123 | ✅ | ✅ | 1256 | 5.6 | 223.5 |
| HumanEval/124 | ✅ | ❌ | 2195 | 10.2 | 213.9 |
| HumanEval/125 | ✅ | ✅ | 1242 | 5.8 | 212.1 |
| HumanEval/126 | ✅ | ✅ | 1230 | 5.6 | 218.0 |
| HumanEval/127 | ✅ | ✅ | 1339 | 5.9 | 225.6 |
| HumanEval/128 | ✅ | ✅ | 936 | 4.1 | 227.9 |
| HumanEval/129 | ✅ | ✅ | 2245 | 10.8 | 207.5 |
| HumanEval/130 | ✅ | ✅ | 1905 | 8.7 | 218.8 |
| HumanEval/131 | ✅ | ✅ | 735 | 3.4 | 216.6 |
| HumanEval/132 | ✅ | ❌ | 2139 | 10.7 | 198.2 |
| HumanEval/133 | ✅ | ✅ | 898 | 4.1 | 218.5 |
| HumanEval/134 | ✅ | ✅ | 1464 | 7.0 | 207.5 |
| HumanEval/135 | ✅ | ✅ | 871 | 4.0 | 214.7 |
| HumanEval/136 | ✅ | ✅ | 775 | 3.6 | 210.5 |
| HumanEval/137 | ✅ | ✅ | 840 | 3.8 | 218.4 |
| HumanEval/138 | ✅ | ✅ | 731 | 3.4 | 212.3 |
| HumanEval/139 | ✅ | ✅ | 640 | 3.0 | 214.0 |
| HumanEval/140 | ✅ | ✅ | 735 | 3.4 | 213.0 |
| HumanEval/141 | ✅ | ❌ | 1209 | 5.4 | 222.7 |
| HumanEval/142 | ✅ | ✅ | 4488 | 20.4 | 219.3 |
| HumanEval/143 | ✅ | ✅ | 875 | 3.8 | 225.7 |
| HumanEval/144 | ✅ | ✅ | 927 | 4.2 | 216.2 |
| HumanEval/145 | ❌ | ❌ | 4384 | 20.7 | 211.6 |
| HumanEval/146 | ✅ | ✅ | 1348 | 5.9 | 226.5 |
| HumanEval/147 | ✅ | ✅ | 2955 | 13.3 | 220.6 |
| HumanEval/148 | ✅ | ✅ | 951 | 4.4 | 212.7 |
| HumanEval/149 | ✅ | ✅ | 1026 | 4.7 | 218.1 |
| HumanEval/150 | ✅ | ✅ | 577 | 2.6 | 219.9 |
| HumanEval/151 | ✅ | ✅ | 1227 | 5.8 | 208.2 |
| HumanEval/152 | ✅ | ✅ | 467 | 2.0 | 227.7 |
| HumanEval/153 | ✅ | ✅ | 1105 | 4.9 | 224.6 |
| HumanEval/154 | ✅ | ❌ | 1087 | 5.2 | 209.6 |
| HumanEval/155 | ✅ | ✅ | 775 | 3.5 | 217.8 |
| HumanEval/156 | ✅ | ✅ | 818 | 3.7 | 218.4 |
| HumanEval/157 | ✅ | ✅ | 506 | 2.4 | 209.3 |
| HumanEval/158 | ✅ | ✅ | 1180 | 5.6 | 210.9 |
| HumanEval/159 | ✅ | ✅ | 739 | 3.2 | 224.1 |
| HumanEval/160 | ✅ | ✅ | 1003 | 4.8 | 206.9 |
| HumanEval/161 | ✅ | ✅ | 524 | 2.3 | 222.8 |
| HumanEval/162 | ✅ | ✅ | 311 | 1.4 | 217.6 |
| HumanEval/163 | ✅ | ❌ | 1014 | 4.7 | 213.0 |

## 说明

- evalplus 0.3.1 的输出不含逐题时间戳, 生成时间/token 数在生成时直接从 llama-server OpenAI 响应的 `usage` + `timings` 捕获。
- **生成 tok/s** = `timings.predicted_per_token` (decode 阶段吞吐, 含思考 token); 缺失时用 输出tokens/墙钟时间 估算。
- **pass@1 (base)**: 仅基础测试用例通过; **pass@1 (base+plus)**: 基础+增强测试全部通过。
- 生成路径走 llama-swap (8080) OpenAI 端点, 用 profile 的 `openai_model` 触发按需加载/切换。