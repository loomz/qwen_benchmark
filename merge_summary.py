#!/usr/bin/env python3
"""合并同一天的 benchmark + evalplus 结果为一份汇总报告。

用法:
  python merge_summary.py                       # 默认 results/<今天>/ 下最新的 benchmark + evalplus
  python merge_summary.py --date 2026-12-26     # 指定日期
  python merge_summary.py --mb <md路径> --ep <report.md路径>   # 手动指定

汇总内容:
  - model_bench: 任务×运行明细表、均值、通过率、effort 分布 (如含)
  - evalplus: pass@1 (base / base+plus)、生成速度、每题明细 (base/plus 失败题单独列出)
"""

import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent


def latest(dirpath: Path, pattern: str) -> Path | None:
    cands = sorted(dirpath.glob(pattern), key=lambda p: p.stat().st_mtime)
    return cands[-1] if cands else None


def parse_mb_json(path: Path) -> dict:
    """从 model_bench JSON 提取汇总数据。"""
    data = json.loads(path.read_text())
    if not isinstance(data, list):
        raise SystemExit(f"{path}: 预期 list, 实际 {type(data)}")
    runs = data
    tasks = {}
    for r in runs:
        tasks.setdefault(r["task"], []).append(r)

    def stat(rows, key):
        vals = [r[key] for r in rows if r.get(key) is not None]
        return sum(vals) / len(vals) if vals else None

    # check 字段: 'strict' = 代码自带测试必须全过 (看退出码); 'smoke' = stderr 无 Traceback 即过
    strict = [r for r in runs if r.get("check") == "strict"]
    smoke = [r for r in runs if r.get("check") == "smoke"]
    strict_ok = sum(1 for r in strict if r.get("code_pass"))
    smoke_ok = sum(1 for r in smoke if r.get("code_pass") and not r.get("env_issue"))
    env_excluded = sum(1 for r in runs if r.get("env_issue"))
    case_total = sum(r.get("tests_ran") or 0 for r in strict)
    case_fail = sum(r.get("tests_failed") or 0 for r in strict)

    return {
        "profile": runs[0].get("profile", ""),
        "model": runs[0].get("model", ""),
        "n_runs": len(runs),
        "tasks": {t: rows for t, rows in tasks.items()},
        "avg_total_s": stat(runs, "total_s"),
        "avg_ttft_reasoning_s": stat(runs, "ttft_reasoning_s"),
        "avg_ttft_content_s": stat(runs, "ttft_content_s"),
        "avg_predict_tps": stat(runs, "predict_tps"),
        "avg_prompt_tps": stat(runs, "prompt_tps"),
        "avg_reasoning_tokens": stat(runs, "reasoning_tokens"),
        "avg_content_tokens": stat(runs, "content_tokens"),
        "strict": (strict_ok, len(strict)),
        "smoke": (smoke_ok, len(smoke)),
        "case_pass": (case_total - case_fail, case_total),
        "env_excluded": env_excluded,
        "efforts": sorted({r.get("effort") for r in runs if r.get("effort")}),
    }


def parse_ep_json(path: Path) -> dict:
    data = json.loads(path.read_text())
    return data


def fmt_pct(a, b):
    return f"{a}/{b} ({100.0 * a / b:.0f}%)" if b else "-"


def main():
    ap = argparse.ArgumentParser(description="合并 benchmark + evalplus 结果为汇总")
    ap.add_argument("--date", default=datetime.now().strftime("%Y-%m-%d"))
    ap.add_argument("--mb", help="model_bench 结果 JSON 路径 (默认取当天最新)")
    ap.add_argument("--ep", help="evalplus report.json 路径 (默认取当天最新)")
    args = ap.parse_args()

    day_dir = HERE / "results" / args.date
    if not day_dir.is_dir():
        sys.exit(f"结果目录不存在: {day_dir}")

    mb_path = Path(args.mb) if args.mb else latest(day_dir, "benchmark_*.json")
    ep_path = Path(args.ep) if args.ep else latest(day_dir, "evalplus_*/report.json")
    if mb_path is None:
        sys.exit(f"{day_dir} 下未找到 benchmark_*.json")
    if ep_path is None:
        sys.exit(f"{day_dir} 下未找到 evalplus_*/report.json")

    mb = parse_mb_json(mb_path)
    ep = parse_ep_json(ep_path)
    s = ep["summary"]

    L = []
    L.append(f"# {args.date} 基准测试汇总 ({mb['model']}, profile={mb['profile']})")
    L.append("")
    L.append(f"- 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    L.append(f"- model_bench: `{mb_path.name}`  |  evalplus: `{ep_path.parent.name}/report.json`")
    L.append(f"- 硬件: RTX 5090D 24G  |  服务端: llama-swap @ 8080 -> ninfer-serve :5802")
    L.append("")

    # ── model_bench ──
    L.append("## 1. model_bench (编码能力 & 效率)")
    L.append("")
    L.append(f"- 运行: {mb['n_runs']} 次 (5 任务 × 3), effort={','.join(mb['efforts'])}")
    L.append(f"- 均值: 总耗时 {mb['avg_total_s']:.2f}s, TTFT推理 {mb['avg_ttft_reasoning_s']:.2f}s, "
             f"TTFT代码 {mb['avg_ttft_content_s']:.2f}s")
    L.append(f"- 速度: 生成 {mb['avg_predict_tps']:.1f} tok/s, Prompt {mb['avg_prompt_tps']:.1f} tok/s")
    L.append(f"- 通过率: 严格 {fmt_pct(*mb['strict'])}, 冒烟 {fmt_pct(*mb['smoke'])}, "
             f"用例级 {fmt_pct(*mb['case_pass'])}, 缺依赖剔除 {mb['env_excluded']} 次")
    L.append("")
    L.append("| 任务 | 运行 | 总耗时(s) | 生成tok/s | 通过 |")
    L.append("|------|------|-----------|-----------|------|")
    for t, rows in mb["tasks"].items():
        for r in rows:
            tag = "Y" if r.get("code_pass") else ("ENV" if r.get("env_issue") else "N")
            detail = ""
            if r.get("check") and r.get("tests_ran"):
                detail = f" {r.get('tests_ran') - (r.get('tests_failed') or 0)}/{r.get('tests_ran')}"
            L.append(f"| {t} | #{r['run'] + 1} | {r.get('total_s') or '-'} | "
                     f"{r.get('predict_tps') or '-'} | {tag}{detail} |")
    L.append("")

    # ── evalplus ──
    L.append("## 2. evalplus (HumanEval+)")
    L.append("")
    decode_desc = "greedy (temp=0)" if s.get("greedy") else f"temp={s['temperature']}"
    L.append(f"- 数据集: {s['dataset']}  |  题目数: {s['n_problems']}  |  解码: "
             f"{decode_desc}  |  max_tokens: {s['max_tokens']}")
    L.append(f"- **pass@1 (base)**: {s['pass_at_1_base']:.3f} ({s['base_pass']}/{s['n_problems']})")
    L.append(f"- **pass@1 (base+plus)**: {s['pass_at_1_plus']:.3f} ({s['plus_pass']}/{s['n_problems']})")
    L.append(f"- 生成: 总时间 {s['total_gen_s']:.1f}s, 总输出 {s['total_output_tokens']} tok, "
             f"整体 {s['overall_gen_tps']:.1f} tok/s")
    g = s["gen_tps"]
    L.append(f"- 每题生成速度: mean {g['mean']:.1f} / median {g['median']:.1f} / "
             f"min {g['min']:.1f} / max {g['max']:.1f} tok/s")
    L.append(f"- 平均每题输出 {s['mean_output_tokens']:.0f} tok, prompt {s['mean_prompt_tokens']:.0f} tok")
    L.append("")

    fails = [r for r in ep["rows"] if not (r.get("base_pass") and r.get("plus_pass"))]
    if fails:
        L.append("### 未全过的题目")
        L.append("")
        L.append("| task_id | base | plus | 输出tok | 生成(s) |")
        L.append("|---------|------|------|---------|---------|")
        for r in fails:
            b = "✅" if r.get("base_pass") else "❌"
            p = "✅" if r.get("plus_pass") else "❌"
            L.append(f"| {r['task_id']} | {b} | {p} | {r.get('output_tokens') or '-'} | "
                     f"{r.get('gen_s') or '-'} |")
        L.append("")
    else:
        L.append("### 未全过的题目")
        L.append("")
        L.append("无 — 164 题 base/plus 全过。")
        L.append("")

    # ── 对比 ──
    L.append("## 3. 汇总对比")
    L.append("")
    L.append("| 指标 | model_bench | evalplus |")
    L.append("|------|-------------|----------|")
    L.append(f"| 通过率 | 严格 {fmt_pct(*mb['strict'])} / 冒烟 {fmt_pct(*mb['smoke'])} | "
             f"base {s['pass_at_1_base']:.3f} / plus {s['pass_at_1_plus']:.3f} |")
    L.append(f"| 生成速度 | {mb['avg_predict_tps']:.1f} tok/s | {s['overall_gen_tps']:.1f} tok/s (整体) |")
    L.append(f"| 首字/延迟 | TTFT推理 {mb['avg_ttft_reasoning_s']:.2f}s | - |")
    L.append(f"| 平均耗时/输出 | {mb['avg_total_s']:.2f}s | {s['total_gen_s'] / s['n_problems']:.1f}s/题 |")
    L.append("")

    out = day_dir / f"summary_{args.date}.md"
    out.write_text("\n".join(L), encoding="utf-8")
    print(f"已写入: {out}")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()