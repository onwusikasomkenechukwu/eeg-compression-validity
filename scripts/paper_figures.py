"""Figures for the MLHC draft (paper/mlhc/figures), from the committed job summaries only.

  fig_design.pdf        study design schematic
  fig_frontier.pdf      the primary endpoint on one real patient-seed: FP32, INT8 and sim4 frontiers
  fig_forest.pdf        pooled excess latency per detector and precision, against the seed band and +/-2 s
  fig_threshold.pdf     excess latency with each model's own threshold vs FP32's threshold reused
  fig_fpdefs.pdf        the same FP32 models' false alarms per hour under three definitions

Usage: python scripts/paper_figures.py
"""
import math
import os
import sys

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

from frontier import band_95, excess_latency, latency_at_fa, operating_point, pooled_excess, seed_band  # noqa: E402
from posthoc_mlhc import boot, excess_by, frontiers, load, pct  # noqa: E402

OUT = os.path.join(ROOT, "paper", "mlhc", "figures")
RUNS = [("EpiDeNet", "runs/stage0"), ("Ahlawat (confirmatory)", "runs/stage1_ahlawat_ws"),
        ("EEGformer", "runs/stage4_eegformer"), ("Siena (Ahlawat)", "runs/stage2_siena"),
        ("SeizeIT2 EEGformer (confirmatory)", "runs/stage5_seizeit2_eegformer"),
        ("SeizeIT2 EpiDeNet (confirmatory)", "runs/stage5_seizeit2_epidenet")]
SHORT = {"EpiDeNet": "EpiDeNet", "Ahlawat (confirmatory)": "Ahlawat", "EEGformer": "EEGformer", "Siena (Ahlawat)": "Siena",
         "SeizeIT2 EEGformer (confirmatory)": "SZ2 EEGformer", "SeizeIT2 EpiDeNet (confirmatory)": "SZ2 EpiDeNet"}
NO_SIENA = [r for r in RUNS if not r[0].startswith("Siena")]
COL = {"fp32": "#222222", "int8": "#1f77b4", "sim6": "#ff7f0e", "sim4": "#d62728", "qat8": "#2ca02c"}
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})


def design():
    fig, ax = plt.subplots(figsize=(10.0, 2.6))
    ax.set_xlim(0, 100), ax.set_ylim(0, 30), ax.axis("off")
    boxes = [(1, "Data", "CHB-MIT: 24 patients\nSiena: 14 patients\nSeizeIT2: 53, wearable 2 ch\npatient-specific folds"),
             (21, "Detectors", "EpiDeNet (CNN)\nAhlawat (CNN, 18 ch)\nEEGformer (transformer)\n3-5 seeds each"),
             (41, "Same weights", "FP32 (reference)\nINT8 post-training\nsim 8/6/4-bit, QAT-8\nW4A8, FP16"),
             (61, "Event scoring", "threshold per model\n(validation spec. 0.995)\nsmoothing 4-120 s\nSzCORE events"),
             (81, "Endpoint", "excess latency at\nFP32's false-alarm rate\nvs FP32 seed band\n+ equivalence, cost")]
    for x, head, body in boxes:
        ax.add_patch(FancyBboxPatch((x, 2), 17.5, 24, boxstyle="round,pad=0.4,rounding_size=1.5", fc="#f3f6fa", ec="#5b7083", lw=0.8))
        ax.text(x + 8.75, 23.2, head, ha="center", va="center", fontweight="bold", fontsize=8)
        ax.text(x + 8.75, 12.5, body, ha="center", va="center", fontsize=6.8, linespacing=1.5)
    for x in (19.3, 39.3, 59.3, 79.3):
        ax.annotate("", xy=(x + 1.6, 14), xytext=(x - 0.2, 14), arrowprops=dict(arrowstyle="-|>", color="#5b7083", lw=1))
    ax.text(50, 28.8, "Pre-registered on OSF before each run, with every update and failed fidelity check reported", ha="center", fontsize=7, style="italic")
    fig.savefig(os.path.join(OUT, "fig_design.pdf"), bbox_inches="tight")
    plt.close(fig)


def frontier_example():
    fr = frontiers(load("runs/stage1_ahlawat_ws"))
    # the patient-seed whose sim4 excess is closest to the pooled sim4 value, so the example is typical
    ex = excess_by(fr, "sim4")
    pooled_val = pooled_excess(ex)[0]
    cand = [(abs(v - pooled_val), p, s) for p, ss in ex.items() for s, v in ss.items() if math.isfinite(v)]
    _, p, s = min(cand)
    F = fr[p][s]
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    for v in ("fp32", "int8", "sim4"):
        pts = [q for q in F[(v, "own")] if math.isfinite(q["median_latency_s"])]
        ax.plot([q["fa_per_24h"] for q in pts], [q["median_latency_s"] for q in pts], "-o", ms=2.5, lw=1, color=COL[v],
                label={"fp32": "FP32", "int8": "INT8", "sim4": "simulated 4-bit"}[v])
    op = operating_point(F[("fp32", "own")])
    fa0, l0 = op["fa_per_24h"], op["median_latency_s"]
    l4, _ = latency_at_fa(F[("sim4", "own")], fa0)
    ax.axvline(fa0, color="#888", lw=0.6, ls=":")
    ax.plot([fa0], [l0], "s", color="k", ms=5)
    if math.isfinite(l4):
        ax.annotate("", xy=(fa0, l4), xytext=(fa0, l0), arrowprops=dict(arrowstyle="<->", color=COL["sim4"], lw=1))
        ax.text(fa0 * 1.08, (l0 + l4) / 2, f"excess latency\n{l4 - l0:+.1f} s", color=COL["sim4"], fontsize=7, va="center")
    ax.set_xscale("log")
    ax.set_xlabel("false alarms per 24 h (smoothing width varies along each curve)")
    ax.set_ylabel("median detection latency (s)")
    ax.set_title(f"{p}, seed {s} (Ahlawat's detector)", fontsize=8)
    ax.legend(fontsize=7, frameon=False)
    fig.savefig(os.path.join(OUT, "fig_frontier.pdf"), bbox_inches="tight")
    plt.close(fig)
    return p, s


def forest():
    rows = []
    for name, path in RUNS:
        fr = frontiers(load(path))
        null = [x for ss in fr.values() for x in seed_band({s: F[("fp32", "own")] for s, F in ss.items()})]
        band = band_95(null)
        for m in ("int8", "qat8", "sim6", "sim4"):
            pooled_val, per = pooled_excess(excess_by(fr, m))
            lo, hi = pct(boot(list(per.values())), 2.5, 97.5)
            rows.append((name, m, pooled_val, lo, hi, band))
    fig, ax = plt.subplots(figsize=(6.2, 5.2))
    y = 0
    ticks, labels = [], []
    cap = 30
    for name, _ in RUNS:
        sub = [r for r in rows if r[0] == name]
        band = sub[0][5]
        y0 = y
        for _, m, v, lo, hi, _ in sub:
            vv, lo2, hi2 = (min(v, cap) if math.isfinite(v) else cap), max(lo, -cap), (min(hi, cap) if math.isfinite(hi) else cap)
            ax.plot([lo2, hi2], [y, y], color=COL[m], lw=1.4)
            ax.plot([vv], [y], "o" if math.isfinite(v) else ">", color=COL[m], ms=4)
            ticks.append(y)
            labels.append(f"{name}: {m.upper() if m != 'qat8' else 'QAT-8'}" + ("" if math.isfinite(v) else " (censored)"))
            y -= 1
        ax.fill_betweenx([y + 0.5, y0 + 0.5], max(band[0], -cap), min(band[1], cap), color="#cccccc", alpha=0.35, lw=0)
        y -= 0.6
    ax.axvspan(-2, 2, color="#2ca02c", alpha=0.10, lw=0)
    ax.axvline(0, color="k", lw=0.5)
    ax.set_yticks(ticks), ax.set_yticklabels(labels, fontsize=6.5)
    ax.set_xlim(-cap, cap + 1)
    ax.set_xlabel("pooled excess latency (s): median of patient medians, 95% patient-bootstrap CI")
    ax.text(0, ticks[0] + 0.9, "+/-2 s equivalence margin (green); FP32 seed-noise band (grey)", ha="center", fontsize=6.5)
    fig.savefig(os.path.join(OUT, "fig_forest.pdf"), bbox_inches="tight")
    plt.close(fig)
    return rows


def threshold():
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    names = [SHORT[n] for n, _ in NO_SIENA]
    own, reuse, cens = [], [], []
    cap = 60
    for _, path in NO_SIENA:
        fr = frontiers(load(path))
        own.append(min(pooled_excess(excess_by(fr, "int8"))[0], cap))
        tr = excess_by(fr, "int8", "fp32")
        reuse.append(min(pooled_excess(tr)[0], cap))
        vals = [x for ss in tr.values() for x in ss.values()]
        cens.append(f"{sum(v == math.inf for v in vals)}/{len(vals)}")
    x = np.arange(len(names))
    ax.bar(x - 0.18, own, 0.36, color=COL["int8"], label="INT8, own threshold")
    ax.bar(x + 0.18, reuse, 0.36, color="#9ecae1", label="INT8, FP32's threshold reused")
    for i, c in enumerate(cens):
        ax.text(x[i] + 0.18, reuse[i] * 1.15 + 0.3, f"cens.\n{c}", ha="center", fontsize=5.5)
    ax.set_xticks(x), ax.set_xticklabels([n.replace(" ", "\n") for n in names], fontsize=6.5)
    ax.set_yscale("symlog", linthresh=2)
    ax.set_ylim(-1, cap * 3)
    ax.axhline(0, color="k", lw=0.5)
    ax.set_ylabel(f"pooled excess latency (s; censored at {cap})")
    ax.legend(fontsize=6, frameon=False, loc="upper left")
    fig.savefig(os.path.join(OUT, "fig_threshold.pdf"), bbox_inches="tight")
    plt.close(fig)


def fpdefs():
    from collections import defaultdict
    from frontier import DEFAULT_SMOOTH
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    names, vals = [], []
    for name, path in RUNS:
        jobs = load(path)
        by = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])
        for p, ss in jobs.items():
            for s, js in ss.items():
                for j in js:
                    e = j["window"]["fp32"]["epidenet"]
                    a = by[s]
                    a[0] += e["fp_per_h_raw"] * e["hours"]
                    a[1] += e["fp_per_h_vote"] * e["hours"]
                    a[2] += next(r["fp"] for r in j["frontier"] if r["variant"] == "fp32" and r["thr_mode"] == "own" and r["smooth_s"] == DEFAULT_SMOOTH)
                    a[3] += e["hours"]
        names.append(SHORT[name])
        vals.append([float(np.mean([a[i] / a[3] for a in by.values()])) for i in range(3)])
    vals = np.array(vals)
    x = np.arange(len(names))
    for i, (lab, c) in enumerate([("per window", "#08519c"), ("per voted window", "#4292c6"), ("SzCORE event", "#c6dbef")]):
        ax.bar(x + (i - 1) * 0.26, vals[:, i], 0.26, color=c, label=lab)
    ax.set_yscale("log")
    ax.set_xticks(x), ax.set_xticklabels([n.replace(" ", "\n") for n in names], fontsize=6.5)
    ax.set_ylabel("FP32 false positives per hour")
    ax.legend(fontsize=6.5, frameon=False)
    fig.savefig(os.path.join(OUT, "fig_fpdefs.pdf"), bbox_inches="tight")
    plt.close(fig)
    return names, vals


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    design()
    print("frontier example:", frontier_example())
    for r in forest():
        print("forest:", r[0], r[1], round(r[2], 2), round(r[3], 2), round(r[4], 2), [round(b, 2) for b in r[5]])
    threshold()
    print("fp definitions:", fpdefs())
