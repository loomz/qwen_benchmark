# EvalPlus HumanEval+ 基准测试报告

- **profile**: `qwen4-35b-a3b`  (display: qwen4-35b-a3b)
- **openai_model (llama-swap)**: `local-llm`
- **端点 base_url**: `http://localhost:8080/v1`
- **数据集**: humaneval (HumanEval+ 增强测试用例)
- **解码**: greedy (temp=0)
- **max_tokens**: 8192
- **题目数**: 164
- **模型加载耗时 (warmup)**: 0.1s
- **时间**: 2026-12-10 01:24:19

## 0. 当前模型服务配置 (qwen4-35b-a3b, profile=qwen4-35b-a3b, 原样记录)

**进程** (PID 104278, port None):

```bash
python3
  -m serve.server
  --engine-bin /home/loomz/.llama.cpp/basalt/basalt-v0.7.2-linux-x64/bin/basalt
  --model /home/loomz/.llama.cpp/basalt/models/Qwen4-35B-A3B-Basalt/Qwen4-35B-A3B-NVFP4.basalt
  --max-context 262144
  --kv int8
  --ple-io direct
  --spec 8
  --max-running 1
  --prefill-cpu-share 0.0
  --alias local-llm
```

## 汇总

| 指标 | 值 |
|------|-----|
| pass@1 (base) | 0.963  (158/164) |
| pass@1 (base+plus) | 0.909  (149/164) |
| 总生成时间 (Σ decode) | 225.5s |
| 总输出 tokens | 171736 |
| 整体生成速度 (Σtok/Σt) | 761.6 tok/s |
| 生成速度 tok/s (mean/median/min/max) | 743.6 / 741.8 / 541.8 / 959.0 |
| 平均每题输出 tokens | 1047.2 |
| 平均每题 prompt tokens | 186.0 |

## 每题明细

| task_id | base | plus | 输出tok | 生成时间(s) | 生成tok/s |
|---|---|---|---|---|---|
| HumanEval/0 | ✅ | ✅ | 455 | 0.5 | 764.3 |
| HumanEval/1 | ✅ | ✅ | 302 | 0.3 | 781.5 |
| HumanEval/2 | ✅ | ✅ | 222 | 0.2 | 688.9 |
| HumanEval/3 | ✅ | ✅ | 266 | 0.3 | 771.1 |
| HumanEval/4 | ✅ | ✅ | 430 | 0.5 | 770.2 |
| HumanEval/5 | ✅ | ✅ | 589 | 0.7 | 770.5 |
| HumanEval/6 | ✅ | ✅ | 575 | 0.7 | 729.0 |
| HumanEval/7 | ✅ | ✅ | 272 | 0.3 | 719.1 |
| HumanEval/8 | ✅ | ✅ | 321 | 0.3 | 775.5 |
| HumanEval/9 | ✅ | ✅ | 606 | 0.6 | 847.2 |
| HumanEval/10 | ✅ | ✅ | 1609 | 2.4 | 661.5 |
| HumanEval/11 | ✅ | ✅ | 371 | 0.4 | 711.6 |
| HumanEval/12 | ✅ | ✅ | 573 | 0.8 | 640.4 |
| HumanEval/13 | ✅ | ✅ | 823 | 1.0 | 756.9 |
| HumanEval/14 | ✅ | ✅ | 338 | 0.4 | 710.5 |
| HumanEval/15 | ✅ | ✅ | 401 | 0.5 | 708.8 |
| HumanEval/16 | ✅ | ✅ | 351 | 0.5 | 639.8 |
| HumanEval/17 | ✅ | ✅ | 554 | 0.6 | 777.7 |
| HumanEval/18 | ✅ | ✅ | 524 | 0.7 | 697.8 |
| HumanEval/19 | ✅ | ✅ | 667 | 0.9 | 699.7 |
| HumanEval/20 | ✅ | ✅ | 1010 | 1.2 | 818.2 |
| HumanEval/21 | ✅ | ✅ | 736 | 0.9 | 726.9 |
| HumanEval/22 | ✅ | ❌ | 548 | 0.8 | 648.1 |
| HumanEval/23 | ✅ | ✅ | 252 | 0.4 | 564.8 |
| HumanEval/24 | ✅ | ✅ | 1086 | 1.6 | 668.3 |
| HumanEval/25 | ✅ | ✅ | 888 | 1.1 | 749.6 |
| HumanEval/26 | ✅ | ✅ | 366 | 0.5 | 697.4 |
| HumanEval/27 | ✅ | ✅ | 526 | 0.8 | 592.2 |
| HumanEval/28 | ✅ | ✅ | 416 | 0.6 | 623.8 |
| HumanEval/29 | ✅ | ✅ | 263 | 0.3 | 685.0 |
| HumanEval/30 | ✅ | ✅ | 259 | 0.3 | 779.2 |
| HumanEval/31 | ✅ | ✅ | 623 | 0.8 | 706.6 |
| HumanEval/32 | ❌ | ❌ | 7128 | 10.5 | 669.1 |
| HumanEval/33 | ✅ | ✅ | 601 | 0.7 | 793.2 |
| HumanEval/34 | ✅ | ✅ | 606 | 0.8 | 703.6 |
| HumanEval/35 | ✅ | ✅ | 513 | 0.7 | 686.5 |
| HumanEval/36 | ✅ | ✅ | 6690 | 9.5 | 699.7 |
| HumanEval/37 | ✅ | ✅ | 500 | 0.6 | 756.0 |
| HumanEval/38 | ✅ | ✅ | 1299 | 1.7 | 722.2 |
| HumanEval/39 | ✅ | ✅ | 1803 | 2.1 | 815.6 |
| HumanEval/40 | ✅ | ✅ | 1033 | 1.4 | 714.3 |
| HumanEval/41 | ✅ | ✅ | 943 | 1.4 | 646.0 |
| HumanEval/42 | ✅ | ✅ | 218 | 0.2 | 802.8 |
| HumanEval/43 | ✅ | ✅ | 530 | 0.6 | 779.1 |
| HumanEval/44 | ✅ | ✅ | 547 | 0.6 | 840.4 |
| HumanEval/45 | ✅ | ✅ | 209 | 0.3 | 607.3 |
| HumanEval/46 | ✅ | ✅ | 1172 | 1.3 | 854.6 |
| HumanEval/47 | ✅ | ✅ | 4143 | 5.5 | 742.2 |
| HumanEval/48 | ✅ | ✅ | 455 | 0.6 | 669.6 |
| HumanEval/49 | ✅ | ✅ | 960 | 1.3 | 693.7 |
| HumanEval/50 | ✅ | ✅ | 676 | 0.9 | 659.3 |
| HumanEval/51 | ✅ | ✅ | 309 | 0.4 | 646.4 |
| HumanEval/52 | ✅ | ✅ | 451 | 0.6 | 651.4 |
| HumanEval/53 | ✅ | ✅ | 254 | 0.4 | 541.8 |
| HumanEval/54 | ✅ | ✅ | 671 | 0.9 | 672.1 |
| HumanEval/55 | ✅ | ❌ | 1380 | 1.7 | 758.5 |
| HumanEval/56 | ✅ | ✅ | 396 | 0.5 | 710.8 |
| HumanEval/57 | ✅ | ✅ | 547 | 0.7 | 713.8 |
| HumanEval/58 | ✅ | ✅ | 595 | 0.8 | 688.3 |
| HumanEval/59 | ✅ | ✅ | 625 | 0.8 | 707.1 |
| HumanEval/60 | ✅ | ✅ | 365 | 0.5 | 631.6 |
| HumanEval/61 | ✅ | ✅ | 860 | 1.2 | 666.1 |
| HumanEval/62 | ✅ | ✅ | 584 | 0.8 | 675.0 |
| HumanEval/63 | ✅ | ✅ | 1286 | 1.5 | 836.4 |
| HumanEval/64 | ✅ | ✅ | 1837 | 2.3 | 760.1 |
| HumanEval/65 | ✅ | ✅ | 678 | 0.8 | 751.2 |
| HumanEval/66 | ✅ | ✅ | 411 | 0.4 | 861.1 |
| HumanEval/67 | ✅ | ✅ | 597 | 0.7 | 785.6 |
| HumanEval/68 | ✅ | ✅ | 727 | 0.8 | 829.4 |
| HumanEval/69 | ✅ | ✅ | 719 | 0.8 | 816.4 |
| HumanEval/70 | ✅ | ✅ | 964 | 1.2 | 779.2 |
| HumanEval/71 | ✅ | ✅ | 659 | 0.8 | 734.7 |
| HumanEval/72 | ✅ | ✅ | 535 | 0.5 | 869.0 |
| HumanEval/73 | ✅ | ✅ | 648 | 0.7 | 879.8 |
| HumanEval/74 | ✅ | ✅ | 629 | 0.7 | 843.0 |
| HumanEval/75 | ✅ | ✅ | 727 | 0.8 | 806.4 |
| HumanEval/76 | ✅ | ❌ | 1214 | 1.5 | 755.8 |
| HumanEval/77 | ✅ | ✅ | 959 | 1.3 | 704.8 |
| HumanEval/78 | ✅ | ✅ | 440 | 0.4 | 881.3 |
| HumanEval/79 | ✅ | ✅ | 686 | 0.8 | 820.4 |
| HumanEval/80 | ✅ | ✅ | 6718 | 7.0 | 940.5 |
| HumanEval/81 | ✅ | ✅ | 1715 | 2.0 | 798.1 |
| HumanEval/82 | ✅ | ✅ | 1943 | 2.1 | 879.4 |
| HumanEval/83 | ✅ | ✅ | 1238 | 1.4 | 820.6 |
| HumanEval/84 | ✅ | ✅ | 1299 | 1.7 | 747.8 |
| HumanEval/85 | ✅ | ✅ | 362 | 0.4 | 741.4 |
| HumanEval/86 | ✅ | ✅ | 833 | 1.2 | 675.5 |
| HumanEval/87 | ✅ | ✅ | 819 | 0.9 | 861.5 |
| HumanEval/88 | ✅ | ✅ | 672 | 0.7 | 841.2 |
| HumanEval/89 | ✅ | ✅ | 799 | 1.1 | 702.1 |
| HumanEval/90 | ✅ | ✅ | 481 | 0.5 | 791.6 |
| HumanEval/91 | ✅ | ❌ | 654 | 0.9 | 667.7 |
| HumanEval/92 | ✅ | ✅ | 1022 | 1.5 | 665.9 |
| HumanEval/93 | ❌ | ❌ | 597 | 0.8 | 662.3 |
| HumanEval/94 | ✅ | ✅ | 2290 | 2.3 | 959.0 |
| HumanEval/95 | ✅ | ✅ | 948 | 1.1 | 794.7 |
| HumanEval/96 | ✅ | ✅ | 1683 | 1.9 | 848.7 |
| HumanEval/97 | ✅ | ✅ | 492 | 0.5 | 806.5 |
| HumanEval/98 | ✅ | ✅ | 496 | 0.6 | 696.9 |
| HumanEval/99 | ✅ | ❌ | 1242 | 1.7 | 678.8 |
| HumanEval/100 | ✅ | ✅ | 862 | 1.1 | 752.7 |
| HumanEval/101 | ✅ | ✅ | 562 | 0.7 | 728.0 |
| HumanEval/102 | ✅ | ✅ | 660 | 0.8 | 736.8 |
| HumanEval/103 | ❌ | ❌ | 1040 | 1.3 | 754.8 |
| HumanEval/104 | ✅ | ✅ | 549 | 0.7 | 744.8 |
| HumanEval/105 | ✅ | ✅ | 628 | 0.6 | 857.5 |
| HumanEval/106 | ✅ | ✅ | 815 | 0.9 | 858.3 |
| HumanEval/107 | ✅ | ✅ | 445 | 0.4 | 888.9 |
| HumanEval/108 | ✅ | ✅ | 568 | 0.6 | 802.0 |
| HumanEval/109 | ✅ | ✅ | 1390 | 1.7 | 763.2 |
| HumanEval/110 | ✅ | ✅ | 782 | 1.0 | 711.7 |
| HumanEval/111 | ✅ | ✅ | 623 | 0.8 | 706.0 |
| HumanEval/112 | ✅ | ✅ | 453 | 0.5 | 717.7 |
| HumanEval/113 | ✅ | ✅ | 422 | 0.4 | 798.5 |
| HumanEval/114 | ✅ | ✅ | 905 | 1.2 | 685.0 |
| HumanEval/115 | ✅ | ✅ | 1200 | 1.4 | 786.2 |
| HumanEval/116 | ❌ | ✅ | 7550 | 12.9 | 578.6 |
| HumanEval/117 | ✅ | ✅ | 1052 | 1.4 | 681.5 |
| HumanEval/118 | ✅ | ✅ | 894 | 1.2 | 704.4 |
| HumanEval/119 | ✅ | ✅ | 760 | 1.0 | 687.2 |
| HumanEval/120 | ✅ | ✅ | 670 | 0.7 | 816.1 |
| HumanEval/121 | ✅ | ✅ | 485 | 0.5 | 780.3 |
| HumanEval/122 | ✅ | ✅ | 920 | 1.2 | 697.1 |
| HumanEval/123 | ✅ | ✅ | 971 | 1.2 | 775.6 |
| HumanEval/124 | ✅ | ❌ | 2025 | 2.7 | 718.6 |
| HumanEval/125 | ✅ | ✅ | 703 | 0.8 | 757.6 |
| HumanEval/126 | ✅ | ✅ | 908 | 0.9 | 892.2 |
| HumanEval/127 | ✅ | ✅ | 1172 | 1.4 | 788.4 |
| HumanEval/128 | ✅ | ✅ | 608 | 0.7 | 785.1 |
| HumanEval/129 | ✅ | ✅ | 3542 | 5.4 | 649.1 |
| HumanEval/130 | ✅ | ✅ | 1741 | 2.1 | 788.4 |
| HumanEval/131 | ✅ | ✅ | 789 | 1.1 | 694.1 |
| HumanEval/132 | ✅ | ❌ | 6891 | 12.3 | 556.3 |
| HumanEval/133 | ✅ | ✅ | 546 | 0.5 | 847.9 |
| HumanEval/134 | ✅ | ✅ | 1368 | 2.0 | 664.9 |
| HumanEval/135 | ✅ | ✅ | 621 | 0.8 | 733.1 |
| HumanEval/136 | ✅ | ✅ | 700 | 0.8 | 837.9 |
| HumanEval/137 | ✅ | ✅ | 825 | 1.1 | 675.7 |
| HumanEval/138 | ✅ | ✅ | 751 | 0.8 | 826.4 |
| HumanEval/139 | ✅ | ✅ | 516 | 0.6 | 738.3 |
| HumanEval/140 | ✅ | ✅ | 832 | 1.1 | 697.1 |
| HumanEval/141 | ✅ | ❌ | 1031 | 1.2 | 790.4 |
| HumanEval/142 | ✅ | ✅ | 658 | 0.7 | 837.2 |
| HumanEval/143 | ✅ | ✅ | 495 | 0.6 | 781.5 |
| HumanEval/144 | ✅ | ✅ | 642 | 0.8 | 751.1 |
| HumanEval/145 | ❌ | ❌ | 7177 | 11.3 | 627.8 |
| HumanEval/146 | ✅ | ✅ | 922 | 1.1 | 738.9 |
| HumanEval/147 | ✅ | ✅ | 1446 | 1.8 | 779.4 |
| HumanEval/148 | ✅ | ✅ | 1011 | 1.2 | 788.1 |
| HumanEval/149 | ✅ | ✅ | 641 | 0.8 | 744.9 |
| HumanEval/150 | ✅ | ✅ | 669 | 0.7 | 878.0 |
| HumanEval/151 | ✅ | ❌ | 1257 | 2.0 | 619.8 |
| HumanEval/152 | ✅ | ✅ | 394 | 0.4 | 889.1 |
| HumanEval/153 | ✅ | ✅ | 790 | 1.0 | 731.2 |
| HumanEval/154 | ✅ | ✅ | 585 | 0.7 | 748.9 |
| HumanEval/155 | ✅ | ✅ | 512 | 0.7 | 696.8 |
| HumanEval/156 | ✅ | ✅ | 633 | 0.6 | 897.1 |
| HumanEval/157 | ✅ | ✅ | 965 | 1.4 | 658.6 |
| HumanEval/158 | ✅ | ✅ | 558 | 0.8 | 668.5 |
| HumanEval/159 | ✅ | ✅ | 1117 | 1.2 | 880.4 |
| HumanEval/160 | ❌ | ❌ | 3333 | 4.8 | 681.7 |
| HumanEval/161 | ✅ | ✅ | 550 | 0.7 | 684.4 |
| HumanEval/162 | ✅ | ✅ | 1225 | 2.1 | 573.4 |
| HumanEval/163 | ✅ | ❌ | 1077 | 1.4 | 745.9 |

## 说明

- evalplus 0.3.1 的输出不含逐题时间戳, 生成时间/token 数在生成时直接从 llama-server OpenAI 响应的 `usage` + `timings` 捕获。
- **生成 tok/s** = `timings.predicted_per_token` (decode 阶段吞吐, 含思考 token); 缺失时用 输出tokens/墙钟时间 估算。
- **pass@1 (base)**: 仅基础测试用例通过; **pass@1 (base+plus)**: 基础+增强测试全部通过。
- 生成路径走 llama-swap (8080) OpenAI 端点, 用 profile 的 `openai_model` 触发按需加载/切换。