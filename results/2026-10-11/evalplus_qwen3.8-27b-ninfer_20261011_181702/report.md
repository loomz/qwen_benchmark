# EvalPlus HumanEval+ 基准测试报告

- **profile**: `qwen3.8-27b-ninfer`  (display: qwen3.8-27b)
- **openai_model (llama-swap)**: `local-llm`
- **端点 base_url**: `http://localhost:8080/v1`
- **数据集**: humaneval (HumanEval+ 增强测试用例)
- **解码**: greedy (temp=0)
- **max_tokens**: 8192
- **题目数**: 164
- **模型加载耗时 (warmup)**: 0.0s
- **时间**: 2026-10-11 18:24:19

## 0. 当前模型服务配置 (qwen3.8-27b, profile=qwen3.8-27b-ninfer, 原样记录)

> ⚠️ 配置读取: cmdline OK, /props failed: 404 Client Error: Not Found for url: http://127.0.0.1:5805/props

**进程** (PID 2071, port 5805):

```bash
/home/loomz/.llama.cpp/ninfer/ninfer_fork/build/apps/ninfer-serve
  /home/loomz/.llama.cpp/ninfer/models/qwen3.8-27b-lynn-nf4.ninfer
  --prefill-chunk 4096
  --max-context 204096
  --kv-capacity 204096
  --max-concurrency 1
  --device-state-slots 1
  --kv-dtype nvfp4
  --spec dflash2
  --draft-tokens 8
  --lm-head-draft
  --chat-template /home/loomz/.llama.cpp/llama-swap/qwen3.8-tolerant-sys.jinja
  --temperature 1
  --top-k 20
  --top-p 0.95
  --default-thinking-budget 8192
  --port 5805
  --model-id local-llm
```

## 汇总

| 指标 | 值 |
|------|-----|
| pass@1 (base) | 0.982  (161/164) |
| pass@1 (base+plus) | 0.933  (153/164) |
| 总生成时间 (Σ decode) | 424.0s |
| 总输出 tokens | 160915 |
| 整体生成速度 (Σtok/Σt) | 379.5 tok/s |
| 生成速度 tok/s (mean/median/min/max) | 377.4 / 379.6 / 295.1 / 456.6 |
| 平均每题输出 tokens | 981.2 |
| 平均每题 prompt tokens | 175.0 |

## 每题明细

| task_id | base | plus | 输出tok | 生成时间(s) | 生成tok/s |
|---|---|---|---|---|---|
| HumanEval/0 | ✅ | ✅ | 716 | 1.9 | 356.6 |
| HumanEval/1 | ✅ | ✅ | 949 | 2.5 | 369.5 |
| HumanEval/2 | ✅ | ✅ | 561 | 1.8 | 304.5 |
| HumanEval/3 | ✅ | ✅ | 344 | 0.9 | 364.1 |
| HumanEval/4 | ✅ | ✅ | 657 | 1.6 | 402.4 |
| HumanEval/5 | ✅ | ✅ | 503 | 1.2 | 404.1 |
| HumanEval/6 | ✅ | ✅ | 1108 | 2.5 | 429.4 |
| HumanEval/7 | ✅ | ✅ | 394 | 1.0 | 372.0 |
| HumanEval/8 | ✅ | ✅ | 435 | 1.2 | 356.8 |
| HumanEval/9 | ✅ | ✅ | 730 | 1.8 | 393.2 |
| HumanEval/10 | ✅ | ✅ | 1278 | 3.6 | 351.7 |
| HumanEval/11 | ✅ | ✅ | 778 | 2.4 | 317.1 |
| HumanEval/12 | ✅ | ✅ | 479 | 1.2 | 367.9 |
| HumanEval/13 | ✅ | ✅ | 561 | 1.5 | 374.8 |
| HumanEval/14 | ✅ | ✅ | 395 | 1.1 | 354.0 |
| HumanEval/15 | ✅ | ✅ | 426 | 1.1 | 385.5 |
| HumanEval/16 | ✅ | ✅ | 480 | 1.2 | 373.2 |
| HumanEval/17 | ✅ | ✅ | 714 | 1.7 | 404.6 |
| HumanEval/18 | ✅ | ✅ | 809 | 2.1 | 371.4 |
| HumanEval/19 | ✅ | ✅ | 741 | 2.0 | 365.8 |
| HumanEval/20 | ✅ | ✅ | 1110 | 2.8 | 383.7 |
| HumanEval/21 | ✅ | ✅ | 629 | 1.5 | 401.4 |
| HumanEval/22 | ✅ | ✅ | 906 | 3.0 | 298.4 |
| HumanEval/23 | ✅ | ✅ | 168 | 0.5 | 304.1 |
| HumanEval/24 | ✅ | ✅ | 1072 | 2.9 | 366.9 |
| HumanEval/25 | ✅ | ✅ | 930 | 2.2 | 419.0 |
| HumanEval/26 | ✅ | ✅ | 541 | 1.4 | 381.3 |
| HumanEval/27 | ✅ | ✅ | 496 | 1.5 | 326.5 |
| HumanEval/28 | ✅ | ✅ | 163 | 0.4 | 352.0 |
| HumanEval/29 | ✅ | ✅ | 387 | 1.0 | 366.6 |
| HumanEval/30 | ✅ | ✅ | 310 | 0.7 | 408.7 |
| HumanEval/31 | ✅ | ✅ | 549 | 1.3 | 415.9 |
| HumanEval/32 | ❌ | ❌ | 3507 | 10.5 | 332.1 |
| HumanEval/33 | ✅ | ✅ | 1056 | 2.7 | 389.2 |
| HumanEval/34 | ✅ | ✅ | 390 | 0.9 | 410.0 |
| HumanEval/35 | ✅ | ✅ | 421 | 1.2 | 346.7 |
| HumanEval/36 | ✅ | ✅ | 1247 | 3.1 | 401.5 |
| HumanEval/37 | ✅ | ✅ | 841 | 2.0 | 416.2 |
| HumanEval/38 | ✅ | ✅ | 1140 | 3.3 | 343.0 |
| HumanEval/39 | ✅ | ❌ | 943 | 2.3 | 407.7 |
| HumanEval/40 | ✅ | ✅ | 1004 | 2.4 | 408.4 |
| HumanEval/41 | ✅ | ✅ | 637 | 1.9 | 324.4 |
| HumanEval/42 | ✅ | ✅ | 350 | 0.8 | 412.1 |
| HumanEval/43 | ✅ | ✅ | 1024 | 2.8 | 357.1 |
| HumanEval/44 | ✅ | ✅ | 932 | 2.5 | 371.3 |
| HumanEval/45 | ✅ | ✅ | 170 | 0.5 | 324.4 |
| HumanEval/46 | ✅ | ✅ | 1270 | 2.9 | 431.9 |
| HumanEval/47 | ✅ | ✅ | 1489 | 4.1 | 357.6 |
| HumanEval/48 | ✅ | ✅ | 305 | 0.8 | 367.4 |
| HumanEval/49 | ✅ | ✅ | 623 | 1.8 | 334.2 |
| HumanEval/50 | ✅ | ✅ | 517 | 1.4 | 350.1 |
| HumanEval/51 | ✅ | ✅ | 391 | 1.0 | 375.2 |
| HumanEval/52 | ✅ | ✅ | 452 | 1.1 | 395.9 |
| HumanEval/53 | ✅ | ✅ | 245 | 0.8 | 305.3 |
| HumanEval/54 | ✅ | ✅ | 544 | 1.3 | 389.4 |
| HumanEval/55 | ✅ | ✅ | 407 | 1.0 | 387.0 |
| HumanEval/56 | ✅ | ✅ | 511 | 1.5 | 331.2 |
| HumanEval/57 | ✅ | ✅ | 649 | 1.8 | 358.2 |
| HumanEval/58 | ✅ | ✅ | 584 | 1.4 | 413.7 |
| HumanEval/59 | ✅ | ✅ | 1178 | 3.0 | 387.3 |
| HumanEval/60 | ✅ | ✅ | 448 | 1.1 | 382.8 |
| HumanEval/61 | ✅ | ✅ | 604 | 1.6 | 368.2 |
| HumanEval/62 | ✅ | ✅ | 812 | 2.2 | 359.7 |
| HumanEval/63 | ✅ | ✅ | 852 | 1.9 | 427.9 |
| HumanEval/64 | ✅ | ✅ | 737 | 2.1 | 345.2 |
| HumanEval/65 | ✅ | ✅ | 1403 | 3.8 | 363.4 |
| HumanEval/66 | ✅ | ✅ | 560 | 1.4 | 392.5 |
| HumanEval/67 | ✅ | ✅ | 622 | 1.7 | 353.6 |
| HumanEval/68 | ✅ | ✅ | 1138 | 2.9 | 381.7 |
| HumanEval/69 | ✅ | ✅ | 1075 | 2.8 | 381.7 |
| HumanEval/70 | ✅ | ✅ | 926 | 2.3 | 395.6 |
| HumanEval/71 | ✅ | ✅ | 820 | 1.9 | 416.0 |
| HumanEval/72 | ✅ | ✅ | 643 | 1.5 | 412.6 |
| HumanEval/73 | ✅ | ✅ | 1091 | 2.7 | 400.6 |
| HumanEval/74 | ✅ | ✅ | 799 | 1.9 | 403.7 |
| HumanEval/75 | ✅ | ✅ | 1152 | 2.8 | 408.8 |
| HumanEval/76 | ✅ | ❌ | 1780 | 5.1 | 346.1 |
| HumanEval/77 | ✅ | ✅ | 1392 | 4.3 | 320.1 |
| HumanEval/78 | ✅ | ✅ | 702 | 1.5 | 439.5 |
| HumanEval/79 | ✅ | ✅ | 767 | 2.0 | 366.2 |
| HumanEval/80 | ✅ | ✅ | 936 | 2.4 | 387.2 |
| HumanEval/81 | ✅ | ✅ | 1117 | 2.5 | 438.0 |
| HumanEval/82 | ✅ | ✅ | 588 | 1.4 | 393.5 |
| HumanEval/83 | ✅ | ✅ | 1538 | 3.8 | 397.0 |
| HumanEval/84 | ✅ | ✅ | 806 | 2.0 | 393.4 |
| HumanEval/85 | ✅ | ✅ | 570 | 1.6 | 353.1 |
| HumanEval/86 | ✅ | ✅ | 1162 | 3.3 | 344.8 |
| HumanEval/87 | ✅ | ✅ | 1120 | 2.8 | 386.6 |
| HumanEval/88 | ✅ | ✅ | 958 | 2.1 | 434.4 |
| HumanEval/89 | ✅ | ✅ | 1314 | 3.2 | 402.1 |
| HumanEval/90 | ✅ | ✅ | 753 | 1.8 | 400.3 |
| HumanEval/91 | ✅ | ❌ | 1203 | 3.7 | 317.1 |
| HumanEval/92 | ✅ | ✅ | 1174 | 3.4 | 340.6 |
| HumanEval/93 | ✅ | ✅ | 1407 | 3.6 | 384.9 |
| HumanEval/94 | ✅ | ✅ | 1228 | 2.7 | 438.5 |
| HumanEval/95 | ❌ | ❌ | 923 | 2.3 | 391.6 |
| HumanEval/96 | ✅ | ✅ | 902 | 1.9 | 456.6 |
| HumanEval/97 | ✅ | ❌ | 907 | 2.3 | 379.4 |
| HumanEval/98 | ✅ | ✅ | 762 | 1.9 | 387.9 |
| HumanEval/99 | ✅ | ✅ | 1555 | 4.4 | 348.0 |
| HumanEval/100 | ✅ | ✅ | 860 | 2.3 | 363.3 |
| HumanEval/101 | ✅ | ✅ | 507 | 1.7 | 295.1 |
| HumanEval/102 | ✅ | ✅ | 885 | 2.3 | 375.7 |
| HumanEval/103 | ✅ | ✅ | 1036 | 2.5 | 399.8 |
| HumanEval/104 | ✅ | ✅ | 930 | 2.5 | 367.5 |
| HumanEval/105 | ✅ | ✅ | 1129 | 2.6 | 425.5 |
| HumanEval/106 | ✅ | ✅ | 823 | 1.9 | 423.0 |
| HumanEval/107 | ✅ | ✅ | 907 | 2.0 | 436.1 |
| HumanEval/108 | ✅ | ✅ | 1519 | 4.2 | 359.2 |
| HumanEval/109 | ✅ | ✅ | 1384 | 3.6 | 376.6 |
| HumanEval/110 | ✅ | ✅ | 1099 | 3.0 | 354.5 |
| HumanEval/111 | ✅ | ✅ | 858 | 2.1 | 394.0 |
| HumanEval/112 | ✅ | ✅ | 713 | 1.7 | 410.0 |
| HumanEval/113 | ✅ | ✅ | 1961 | 5.5 | 355.0 |
| HumanEval/114 | ✅ | ✅ | 1214 | 3.8 | 311.9 |
| HumanEval/115 | ✅ | ✅ | 1317 | 3.2 | 401.3 |
| HumanEval/116 | ✅ | ✅ | 2606 | 7.8 | 330.8 |
| HumanEval/117 | ✅ | ✅ | 777 | 1.8 | 412.9 |
| HumanEval/118 | ✅ | ✅ | 1652 | 4.7 | 344.9 |
| HumanEval/119 | ✅ | ✅ | 1058 | 3.0 | 342.0 |
| HumanEval/120 | ✅ | ✅ | 1057 | 2.5 | 415.4 |
| HumanEval/121 | ✅ | ✅ | 736 | 1.8 | 404.1 |
| HumanEval/122 | ✅ | ✅ | 833 | 2.2 | 365.4 |
| HumanEval/123 | ✅ | ✅ | 1193 | 3.0 | 393.3 |
| HumanEval/124 | ✅ | ❌ | 2135 | 6.5 | 326.5 |
| HumanEval/125 | ✅ | ✅ | 1022 | 2.9 | 340.6 |
| HumanEval/126 | ✅ | ✅ | 1145 | 3.0 | 368.9 |
| HumanEval/127 | ✅ | ✅ | 1215 | 2.9 | 409.2 |
| HumanEval/128 | ✅ | ✅ | 927 | 2.1 | 431.9 |
| HumanEval/129 | ✅ | ✅ | 2194 | 6.1 | 359.1 |
| HumanEval/130 | ✅ | ✅ | 1763 | 4.2 | 415.6 |
| HumanEval/131 | ✅ | ✅ | 747 | 1.8 | 403.5 |
| HumanEval/132 | ✅ | ❌ | 2418 | 7.4 | 325.1 |
| HumanEval/133 | ✅ | ✅ | 910 | 2.1 | 416.6 |
| HumanEval/134 | ✅ | ✅ | 1328 | 4.3 | 306.6 |
| HumanEval/135 | ✅ | ✅ | 780 | 2.1 | 364.7 |
| HumanEval/136 | ✅ | ✅ | 755 | 1.8 | 416.9 |
| HumanEval/137 | ✅ | ✅ | 897 | 2.4 | 361.7 |
| HumanEval/138 | ✅ | ✅ | 956 | 2.4 | 394.4 |
| HumanEval/139 | ✅ | ✅ | 761 | 2.0 | 367.4 |
| HumanEval/140 | ✅ | ✅ | 811 | 2.2 | 365.2 |
| HumanEval/141 | ✅ | ❌ | 909 | 2.3 | 379.7 |
| HumanEval/142 | ✅ | ✅ | 1045 | 2.6 | 395.1 |
| HumanEval/143 | ✅ | ✅ | 965 | 2.4 | 392.7 |
| HumanEval/144 | ✅ | ✅ | 909 | 2.2 | 412.6 |
| HumanEval/145 | ❌ | ❌ | 6723 | 18.4 | 364.2 |
| HumanEval/146 | ✅ | ✅ | 1055 | 2.7 | 385.1 |
| HumanEval/147 | ✅ | ✅ | 5432 | 14.5 | 374.0 |
| HumanEval/148 | ✅ | ✅ | 812 | 2.1 | 377.7 |
| HumanEval/149 | ✅ | ✅ | 973 | 2.4 | 393.1 |
| HumanEval/150 | ✅ | ✅ | 689 | 1.6 | 412.5 |
| HumanEval/151 | ✅ | ✅ | 1522 | 4.5 | 336.1 |
| HumanEval/152 | ✅ | ✅ | 706 | 1.8 | 379.5 |
| HumanEval/153 | ✅ | ✅ | 965 | 2.5 | 383.0 |
| HumanEval/154 | ✅ | ❌ | 873 | 2.3 | 374.4 |
| HumanEval/155 | ✅ | ✅ | 749 | 1.9 | 381.7 |
| HumanEval/156 | ✅ | ✅ | 955 | 2.5 | 372.0 |
| HumanEval/157 | ✅ | ✅ | 572 | 1.3 | 409.2 |
| HumanEval/158 | ✅ | ✅ | 898 | 2.2 | 401.7 |
| HumanEval/159 | ✅ | ✅ | 760 | 1.9 | 389.8 |
| HumanEval/160 | ✅ | ✅ | 1135 | 3.3 | 340.1 |
| HumanEval/161 | ✅ | ✅ | 571 | 1.5 | 360.0 |
| HumanEval/162 | ✅ | ✅ | 406 | 1.0 | 382.6 |
| HumanEval/163 | ✅ | ✅ | 1081 | 3.1 | 346.3 |

## 说明

- evalplus 0.3.1 的输出不含逐题时间戳, 生成时间/token 数在生成时直接从 llama-server OpenAI 响应的 `usage` + `timings` 捕获。
- **生成 tok/s** = `timings.predicted_per_token` (decode 阶段吞吐, 含思考 token); 缺失时用 输出tokens/墙钟时间 估算。
- **pass@1 (base)**: 仅基础测试用例通过; **pass@1 (base+plus)**: 基础+增强测试全部通过。
- 生成路径走 llama-swap (8080) OpenAI 端点, 用 profile 的 `openai_model` 触发按需加载/切换。