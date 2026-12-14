#!/usr/bin/env python3
"""Analyse simulation results: click, report and judgement rates per scenario, plus pre/post scores.

Note: an 'unsure' judgement is counted as not correct.

Input CSV columns (header required):
  participant_id, scenario, opened, clicked, reported, judgement, confidence
    opened/clicked/reported : yes or no
    judgement               : phish, legit or unsure  (what the participant decided)
    confidence              : 1 to 5 (optional)
Optional second file (--scores): participant_id, pre_score, post_score   (0 to 10)

Outputs in --outdir: summary.md, rates_by_scenario.png, (scores_pre_post.png if --scores given).

Usage:
  python3 scripts/analyze_results.py results/normalized.csv --scores results/scores.csv --outdir results
"""
import argparse
import csv
import json
import os
from collections import defaultdict
from statistics import mean

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
SCEN = os.path.join(HERE, "..", "config", "scenarios.json")


def yn(v):
    return str(v).strip().lower() in ("yes", "y", "true", "1")


def pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else "n/a"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results")
    ap.add_argument("--scores")
    ap.add_argument("--outdir", default="results")
    a = ap.parse_args()

    meta = {s["id"]: s for s in json.load(open(SCEN, encoding="utf-8"))["scenarios"]}
    by = defaultdict(list)
    with open(a.results, newline="", encoding="utf-8-sig") as fh:
        for r in csv.DictReader(fh):
            by[r["scenario"].strip()].append(r)
    if not by:
        raise SystemExit("No rows found.")
    os.makedirs(a.outdir, exist_ok=True)

    lines = ["# Simulation results summary", "",
             "Counts are shown next to percentages because the sample is small. "
             "Differences between scenarios are indicative, not statistically significant.", "",
             "| Scenario | Participants | Opened | Clicked | Reported | Correct judgement |",
             "|---|---|---|---|---|---|"]
    chart = {"ids": [], "click": [], "report": [], "correct": []}
    total_n = clicks = reports = 0
    for sid in sorted(by):
        rs = by[sid]
        n = len(rs)
        opened = sum(yn(r["opened"]) for r in rs)
        clicked = sum(yn(r["clicked"]) for r in rs)
        reported = sum(yn(r["reported"]) for r in rs)
        is_phish = meta.get(sid, {}).get("is_phish", True)
        judged = [r for r in rs if r.get("judgement", "").strip()]
        correct = sum(1 for r in judged if (r["judgement"].strip().lower() == "phish") == is_phish)
        name = meta.get(sid, {}).get("name", sid)
        label = f"{sid} {name}" + ("" if is_phish or "control" in name.lower() else " (legit control)")
        lines.append(f"| {label} | {n} | {pct(opened, n)} | {pct(clicked, n)} | {pct(reported, n)} | {pct(correct, len(judged))} |")
        chart["ids"].append(sid)
        chart["click"].append(100 * clicked / n)
        chart["report"].append(100 * reported / n)
        chart["correct"].append(100 * correct / len(judged) if judged else 0)
        if is_phish:
            total_n += n; clicks += clicked; reports += reported

    lines += ["", f"**Across the phishing scenarios:** clicked {pct(clicks, total_n)}, reported {pct(reports, total_n)}."]

    ctrl = [s for s in by if not meta.get(s, {}).get("is_phish", True)]
    for sid in ctrl:
        rs = by[sid]
        fp = sum(1 for r in rs if r.get("judgement", "").strip().lower() == "phish" or yn(r["reported"]))
        lines.append(f"**False positives on the legitimate control ({sid}):** {pct(fp, len(rs))} judged or reported it as phishing.")

    conf = defaultdict(list)
    for sid, rs in by.items():
        for r in rs:
            try:
                c = int(r.get("confidence") or 0)
                if c:
                    ok = (r.get("judgement", "").strip().lower() == "phish") == meta.get(sid, {}).get("is_phish", True)
                    conf["right" if ok else "wrong"].append(c)
            except ValueError:
                pass
    if conf["right"] and conf["wrong"]:
        lines.append(f"**Average confidence:** {mean(conf['right']):.1f} when correct, {mean(conf['wrong']):.1f} when wrong.")

    # chart
    x = range(len(chart["ids"]))
    w = 0.27
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.bar([i - w for i in x], chart["click"], w, label="Clicked %", color="#c0392b")
    ax.bar(list(x), chart["report"], w, label="Reported %", color="#2f855a")
    ax.bar([i + w for i in x], chart["correct"], w, label="Correct judgement %", color="#2b6cb0")
    ax.set_xticks(list(x)); ax.set_xticklabels(chart["ids"]); ax.set_ylim(0, 105)
    ax.set_ylabel("% of participants"); ax.set_title("Results by scenario")
    ax.legend(frameon=False); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(a.outdir, "rates_by_scenario.png"), dpi=170)

    if a.scores:
        pre, post = [], []
        with open(a.scores, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                if r.get("pre_score") and r.get("post_score"):
                    pre.append(float(r["pre_score"])); post.append(float(r["post_score"]))
        if pre:
            lines += ["", f"**Awareness quiz (0 to 10), n={len(pre)}:** mean before {mean(pre):.1f}, after the awareness guide {mean(post):.1f} "
                          f"(change {mean(post) - mean(pre):+.1f}). {sum(b > a for a, b in zip(pre, post))} improved, "
                          f"{sum(b == a for a, b in zip(pre, post))} unchanged, {sum(b < a for a, b in zip(pre, post))} declined."]
            fig, ax = plt.subplots(figsize=(4.6, 4))
            ax.bar(["Before", "After"], [mean(pre), mean(post)], color=["#7b8794", "#2f855a"])
            ax.set_ylim(0, 10); ax.set_ylabel("Mean quiz score"); ax.set_title("Awareness quiz")
            ax.spines[["top", "right"]].set_visible(False)
            fig.tight_layout(); fig.savefig(os.path.join(a.outdir, "scores_pre_post.png"), dpi=170)

    with open(os.path.join(a.outdir, "summary.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
