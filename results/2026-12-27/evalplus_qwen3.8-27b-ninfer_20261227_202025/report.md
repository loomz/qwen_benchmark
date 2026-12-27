# EvalPlus HumanEval+ 基准测试报告

- **profile**: `qwen3.8-27b-ninfer`  (display: qwen3.8-27b)
- **openai_model (llama-swap)**: `local-qwen3.8-27b`
- **端点 base_url**: `http://localhost:8080/v1`
- **数据集**: humaneval (HumanEval+ 增强测试用例)
- **解码**: greedy (temp=0)
- **max_tokens**: 8192
- **题目数**: 164
- **模型加载耗时 (warmup)**: 0.0s
- **时间**: 2026-12-27 20:28:18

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

## 汇总

| 指标 | 值 |
|------|-----|
| pass@1 (base) | 0.976  (160/164) |
| pass@1 (base+plus) | 0.939  (154/164) |
| 总生成时间 (Σ decode) | 460.2s |
| 总输出 tokens | 163223 |
| 整体生成速度 (Σtok/Σt) | 354.7 tok/s |
| 生成速度 tok/s (mean/median/min/max) | 363.6 / 363.8 / 228.4 / 439.1 |
| 平均每题输出 tokens | 995.3 |
| 平均每题 prompt tokens | 175.0 |

## 每题明细

| task_id | base | plus | 输出tok | 生成时间(s) | 生成tok/s |
|---|---|---|---|---|---|
| HumanEval/0 | ✅ | ✅ | 696 | 2.0 | 347.0 |
| HumanEval/1 | ✅ | ✅ | 1051 | 2.9 | 352.4 |
| HumanEval/2 | ✅ | ✅ | 548 | 1.5 | 344.3 |
| HumanEval/3 | ✅ | ✅ | 334 | 0.8 | 388.8 |
| HumanEval/4 | ✅ | ✅ | 584 | 1.7 | 343.8 |
| HumanEval/5 | ✅ | ✅ | 708 | 1.7 | 398.2 |
| HumanEval/6 | ✅ | ✅ | 989 | 2.5 | 392.9 |
| HumanEval/7 | ✅ | ✅ | 215 | 0.6 | 359.2 |
| HumanEval/8 | ✅ | ✅ | 385 | 1.0 | 357.4 |
| HumanEval/9 | ✅ | ✅ | 736 | 1.9 | 376.7 |
| HumanEval/10 | ✅ | ✅ | 999 | 2.9 | 338.5 |
| HumanEval/11 | ✅ | ✅ | 709 | 2.0 | 355.1 |
| HumanEval/12 | ✅ | ✅ | 531 | 1.5 | 339.2 |
| HumanEval/13 | ✅ | ✅ | 517 | 1.2 | 417.5 |
| HumanEval/14 | ✅ | ✅ | 184 | 0.5 | 357.8 |
| HumanEval/15 | ✅ | ✅ | 207 | 0.5 | 392.6 |
| HumanEval/16 | ✅ | ✅ | 220 | 0.6 | 367.2 |
| HumanEval/17 | ✅ | ✅ | 686 | 1.7 | 393.9 |
| HumanEval/18 | ✅ | ✅ | 678 | 2.0 | 339.4 |
| HumanEval/19 | ✅ | ✅ | 717 | 1.9 | 376.7 |
| HumanEval/20 | ✅ | ✅ | 978 | 2.7 | 355.1 |
| HumanEval/21 | ✅ | ✅ | 656 | 2.0 | 324.4 |
| HumanEval/22 | ✅ | ❌ | 709 | 2.6 | 272.4 |
| HumanEval/23 | ✅ | ✅ | 107 | 0.3 | 325.7 |
| HumanEval/24 | ✅ | ✅ | 861 | 2.5 | 333.5 |
| HumanEval/25 | ✅ | ✅ | 1058 | 3.0 | 346.7 |
| HumanEval/26 | ✅ | ✅ | 626 | 1.7 | 365.7 |
| HumanEval/27 | ✅ | ✅ | 533 | 1.5 | 342.2 |
| HumanEval/28 | ✅ | ✅ | 175 | 0.5 | 352.3 |
| HumanEval/29 | ✅ | ✅ | 306 | 0.8 | 382.0 |
| HumanEval/30 | ✅ | ✅ | 318 | 0.8 | 377.5 |
| HumanEval/31 | ✅ | ✅ | 1459 | 3.9 | 371.1 |
| HumanEval/32 | ❌ | ❌ | 2876 | 8.3 | 342.8 |
| HumanEval/33 | ✅ | ✅ | 829 | 2.1 | 390.2 |
| HumanEval/34 | ✅ | ✅ | 276 | 0.7 | 360.0 |
| HumanEval/35 | ✅ | ✅ | 192 | 0.5 | 353.6 |
| HumanEval/36 | ✅ | ✅ | 2872 | 8.1 | 351.3 |
| HumanEval/37 | ✅ | ✅ | 719 | 2.0 | 358.4 |
| HumanEval/38 | ✅ | ✅ | 1229 | 3.3 | 364.0 |
| HumanEval/39 | ❌ | ❌ | 8192 | 35.8 | 228.4 |
| HumanEval/40 | ✅ | ✅ | 1074 | 3.0 | 355.0 |
| HumanEval/41 | ✅ | ✅ | 660 | 2.1 | 303.3 |
| HumanEval/42 | ✅ | ✅ | 203 | 0.5 | 401.0 |
| HumanEval/43 | ✅ | ✅ | 1030 | 3.0 | 336.7 |
| HumanEval/44 | ✅ | ✅ | 925 | 2.4 | 375.9 |
| HumanEval/45 | ✅ | ✅ | 166 | 0.5 | 322.8 |
| HumanEval/46 | ✅ | ✅ | 1432 | 3.5 | 400.2 |
| HumanEval/47 | ✅ | ✅ | 1340 | 3.8 | 350.8 |
| HumanEval/48 | ✅ | ✅ | 348 | 1.0 | 340.9 |
| HumanEval/49 | ✅ | ✅ | 738 | 2.2 | 334.3 |
| HumanEval/50 | ✅ | ✅ | 709 | 2.3 | 308.1 |
| HumanEval/51 | ✅ | ✅ | 743 | 1.9 | 389.9 |
| HumanEval/52 | ✅ | ✅ | 403 | 1.1 | 348.9 |
| HumanEval/53 | ✅ | ✅ | 223 | 0.7 | 297.3 |
| HumanEval/54 | ✅ | ✅ | 865 | 2.2 | 391.5 |
| HumanEval/55 | ✅ | ✅ | 383 | 1.0 | 357.9 |
| HumanEval/56 | ✅ | ✅ | 545 | 1.6 | 328.1 |
| HumanEval/57 | ✅ | ✅ | 735 | 1.9 | 377.3 |
| HumanEval/58 | ✅ | ✅ | 537 | 1.3 | 413.6 |
| HumanEval/59 | ✅ | ✅ | 1206 | 3.2 | 373.2 |
| HumanEval/60 | ✅ | ✅ | 420 | 1.1 | 376.2 |
| HumanEval/61 | ✅ | ✅ | 566 | 1.4 | 383.4 |
| HumanEval/62 | ✅ | ✅ | 663 | 1.8 | 357.7 |
| HumanEval/63 | ✅ | ✅ | 1051 | 2.5 | 412.6 |
| HumanEval/64 | ✅ | ✅ | 668 | 1.8 | 366.9 |
| HumanEval/65 | ✅ | ✅ | 1561 | 4.6 | 336.9 |
| HumanEval/66 | ✅ | ✅ | 658 | 1.7 | 382.8 |
| HumanEval/67 | ✅ | ✅ | 802 | 2.2 | 353.7 |
| HumanEval/68 | ✅ | ✅ | 1064 | 2.8 | 378.3 |
| HumanEval/69 | ✅ | ✅ | 1107 | 2.8 | 383.1 |
| HumanEval/70 | ✅ | ✅ | 939 | 2.7 | 339.5 |
| HumanEval/71 | ✅ | ✅ | 1141 | 3.1 | 365.7 |
| HumanEval/72 | ✅ | ✅ | 373 | 0.9 | 398.7 |
| HumanEval/73 | ✅ | ✅ | 994 | 2.7 | 359.8 |
| HumanEval/74 | ✅ | ✅ | 698 | 1.8 | 372.0 |
| HumanEval/75 | ✅ | ✅ | 821 | 2.2 | 364.7 |
| HumanEval/76 | ✅ | ✅ | 2197 | 6.3 | 344.2 |
| HumanEval/77 | ✅ | ✅ | 1364 | 4.1 | 326.0 |
| HumanEval/78 | ✅ | ✅ | 690 | 1.6 | 419.1 |
| HumanEval/79 | ✅ | ✅ | 710 | 2.0 | 342.2 |
| HumanEval/80 | ✅ | ✅ | 920 | 2.6 | 352.0 |
| HumanEval/81 | ✅ | ✅ | 989 | 2.3 | 418.9 |
| HumanEval/82 | ✅ | ✅ | 579 | 1.4 | 418.9 |
| HumanEval/83 | ✅ | ✅ | 1561 | 4.1 | 375.4 |
| HumanEval/84 | ✅ | ✅ | 912 | 2.3 | 388.9 |
| HumanEval/85 | ✅ | ✅ | 480 | 1.2 | 382.4 |
| HumanEval/86 | ✅ | ✅ | 1284 | 4.0 | 321.0 |
| HumanEval/87 | ✅ | ✅ | 1044 | 2.9 | 354.4 |
| HumanEval/88 | ✅ | ✅ | 870 | 2.3 | 378.4 |
| HumanEval/89 | ✅ | ✅ | 1315 | 3.5 | 371.1 |
| HumanEval/90 | ✅ | ✅ | 901 | 2.4 | 371.0 |
| HumanEval/91 | ✅ | ❌ | 859 | 2.7 | 314.6 |
| HumanEval/92 | ✅ | ✅ | 764 | 2.2 | 339.0 |
| HumanEval/93 | ✅ | ✅ | 2068 | 5.9 | 344.9 |
| HumanEval/94 | ✅ | ✅ | 1235 | 2.8 | 439.1 |
| HumanEval/95 | ❌ | ❌ | 635 | 1.7 | 357.9 |
| HumanEval/96 | ✅ | ✅ | 879 | 2.1 | 410.0 |
| HumanEval/97 | ✅ | ✅ | 690 | 1.6 | 413.4 |
| HumanEval/98 | ✅ | ✅ | 760 | 1.9 | 397.0 |
| HumanEval/99 | ✅ | ✅ | 1538 | 4.1 | 373.0 |
| HumanEval/100 | ✅ | ✅ | 717 | 1.9 | 366.6 |
| HumanEval/101 | ✅ | ✅ | 603 | 1.9 | 308.5 |
| HumanEval/102 | ✅ | ✅ | 1437 | 4.3 | 332.4 |
| HumanEval/103 | ✅ | ✅ | 1009 | 2.5 | 398.7 |
| HumanEval/104 | ✅ | ✅ | 941 | 2.3 | 395.7 |
| HumanEval/105 | ✅ | ✅ | 1045 | 2.4 | 422.5 |
| HumanEval/106 | ✅ | ✅ | 943 | 2.2 | 417.2 |
| HumanEval/107 | ✅ | ✅ | 767 | 1.9 | 398.0 |
| HumanEval/108 | ✅ | ✅ | 1314 | 3.6 | 362.3 |
| HumanEval/109 | ✅ | ✅ | 1355 | 3.8 | 348.2 |
| HumanEval/110 | ✅ | ✅ | 1248 | 3.7 | 329.8 |
| HumanEval/111 | ✅ | ✅ | 855 | 2.1 | 405.6 |
| HumanEval/112 | ✅ | ✅ | 670 | 1.7 | 391.6 |
| HumanEval/113 | ✅ | ✅ | 1082 | 2.7 | 396.9 |
| HumanEval/114 | ✅ | ✅ | 812 | 2.4 | 330.9 |
| HumanEval/115 | ✅ | ✅ | 1338 | 3.7 | 352.3 |
| HumanEval/116 | ✅ | ✅ | 1801 | 4.9 | 361.2 |
| HumanEval/117 | ✅ | ✅ | 805 | 2.0 | 396.8 |
| HumanEval/118 | ✅ | ✅ | 1578 | 4.4 | 354.8 |
| HumanEval/119 | ✅ | ✅ | 1025 | 3.0 | 338.7 |
| HumanEval/120 | ✅ | ✅ | 1079 | 2.8 | 379.1 |
| HumanEval/121 | ✅ | ✅ | 673 | 1.7 | 394.5 |
| HumanEval/122 | ✅ | ✅ | 1024 | 2.8 | 363.7 |
| HumanEval/123 | ✅ | ✅ | 1041 | 2.9 | 356.4 |
| HumanEval/124 | ✅ | ❌ | 1956 | 5.4 | 359.9 |
| HumanEval/125 | ✅ | ✅ | 1059 | 3.3 | 317.0 |
| HumanEval/126 | ✅ | ✅ | 930 | 2.6 | 345.6 |
| HumanEval/127 | ✅ | ✅ | 1618 | 4.3 | 375.1 |
| HumanEval/128 | ✅ | ✅ | 967 | 2.3 | 415.3 |
| HumanEval/129 | ✅ | ✅ | 2133 | 6.9 | 309.3 |
| HumanEval/130 | ✅ | ✅ | 1997 | 5.3 | 374.8 |
| HumanEval/131 | ✅ | ✅ | 761 | 2.1 | 365.5 |
| HumanEval/132 | ✅ | ❌ | 1830 | 5.9 | 308.8 |
| HumanEval/133 | ✅ | ✅ | 909 | 2.3 | 386.9 |
| HumanEval/134 | ✅ | ✅ | 1583 | 5.0 | 311.6 |
| HumanEval/135 | ✅ | ✅ | 799 | 2.2 | 351.2 |
| HumanEval/136 | ✅ | ✅ | 685 | 1.8 | 378.2 |
| HumanEval/137 | ✅ | ✅ | 741 | 2.1 | 350.8 |
| HumanEval/138 | ✅ | ✅ | 822 | 2.4 | 342.7 |
| HumanEval/139 | ✅ | ✅ | 655 | 1.9 | 345.8 |
| HumanEval/140 | ✅ | ✅ | 786 | 2.3 | 330.8 |
| HumanEval/141 | ✅ | ❌ | 958 | 2.5 | 377.8 |
| HumanEval/142 | ✅ | ✅ | 1127 | 2.9 | 380.7 |
| HumanEval/143 | ✅ | ✅ | 814 | 1.9 | 408.2 |
| HumanEval/144 | ✅ | ✅ | 952 | 2.3 | 403.7 |
| HumanEval/145 | ❌ | ❌ | 5326 | 16.4 | 324.0 |
| HumanEval/146 | ✅ | ✅ | 1289 | 3.1 | 410.6 |
| HumanEval/147 | ✅ | ✅ | 3216 | 8.6 | 374.3 |
| HumanEval/148 | ✅ | ✅ | 1002 | 2.7 | 359.3 |
| HumanEval/149 | ✅ | ✅ | 948 | 2.5 | 373.9 |
| HumanEval/150 | ✅ | ✅ | 698 | 1.7 | 399.8 |
| HumanEval/151 | ✅ | ✅ | 1469 | 4.4 | 331.1 |
| HumanEval/152 | ✅ | ✅ | 655 | 1.6 | 391.9 |
| HumanEval/153 | ✅ | ✅ | 1378 | 3.5 | 391.3 |
| HumanEval/154 | ✅ | ❌ | 1001 | 2.9 | 339.2 |
| HumanEval/155 | ✅ | ✅ | 742 | 2.0 | 371.2 |
| HumanEval/156 | ✅ | ✅ | 1156 | 3.1 | 368.5 |
| HumanEval/157 | ✅ | ✅ | 865 | 2.5 | 337.2 |
| HumanEval/158 | ✅ | ✅ | 987 | 2.5 | 387.6 |
| HumanEval/159 | ✅ | ✅ | 853 | 2.2 | 374.9 |
| HumanEval/160 | ✅ | ✅ | 911 | 2.8 | 318.4 |
| HumanEval/161 | ✅ | ✅ | 559 | 1.4 | 376.9 |
| HumanEval/162 | ✅ | ✅ | 345 | 0.9 | 361.7 |
| HumanEval/163 | ✅ | ✅ | 879 | 2.4 | 364.5 |

## 说明

- evalplus 0.3.1 的输出不含逐题时间戳, 生成时间/token 数在生成时直接从 llama-server OpenAI 响应的 `usage` + `timings` 捕获。
- **生成 tok/s** = `timings.predicted_per_token` (decode 阶段吞吐, 含思考 token); 缺失时用 输出tokens/墙钟时间 估算。
- **pass@1 (base)**: 仅基础测试用例通过; **pass@1 (base+plus)**: 基础+增强测试全部通过。
- 生成路径走 llama-swap (8080) OpenAI 端点, 用 profile 的 `openai_model` 触发按需加载/切换。