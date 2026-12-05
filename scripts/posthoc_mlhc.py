"""Post-hoc analyses for the MLHC paper (not pre-registered; every number here is exploratory and
was computed after the registered results had been read). Runs from the job summaries alone
(no score arrays), for any set of finished run folders.

  1. Equivalence and the smallest detectable shift: two one-sided tests (TOST) of the pooled INT8
     excess latency against a +/-2 s margin (the registered 2 s floor), from the 90% patient-bootstrap
     interval and the mixed model's 90% interval; the shift the registered rule could detect at all
     (above the FP32 seed band and >= 2 s) and the shift the patient bootstrap detects with 80% power.
  2. Window metrics against the frontier: the change in window AUROC, AUPRC, specificity and voted
     window sensitivity against FP32, next to the excess latency, per patient-seed.
  3. False-alarm definitions: the same FP32 models' false alarms per hour counted per window, per
     voted window and per SzCORE event, and each reimplementation's check against its paper.
  4. Cost-weighted operating point: for a cost lam (sensitivity given up per false alarm per 24 h),
     each model picks the smoothing width that maximizes sensitivity - lam * false alarms per 24 h;
     the paired change in that best utility, and in the sensitivity it reaches, against FP32.
  5. Threshold transfer: test specificity against the 0.995 target the validation threshold aimed
     for, per precision, and the excess latency when a quantized model reuses FP32's threshold.
  6. Which patients move: per-patient INT8 excess latency against patient characteristics, and
     whether the same patients move in different detectors.

Usage: python scripts/posthoc_mlhc.py --out paper/posthoc \
         --runs EpiDeNet=runs/stage0 Ahlawat=runs/stage1_ahlawat_ws EEGformer=runs/stage4_eegformer \
                Siena=runs/stage2_siena SeizeIT2-EEGformer=runs/stage5_seizeit2_eegformer \
                SeizeIT2-EpiDeNet=runs/stage5_seizeit2_epidenet
"""
import argparse
import glob
import json
import math
import os
import re
import sys
from collections import defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
from frontier import (DEFAULT_SMOOTH, band_95, excess_latency, operating_point, patient_frontier,  # noqa: E402
                      pooled_excess, seed_band)
from stats import mixed_model, spearman  # noqa: E402

MODELS = ["int8", "sim8", "sim6", "sim4", "qat8"]
MARGIN = 2.0          # s: the registered floor, used as the equivalence margin
TARGET_SPEC = 0.995
LAMBDAS = [0.003, 0.01, 0.03, 0.1, 0.3]
N_BOOT = 2000
CHB_DETECTORS = ("EpiDeNet", "Ahlawat", "EEGformer")
DATASETS = (CHB_DETECTORS, ("SeizeIT2-EEGformer", "SeizeIT2-EpiDeNet"))  # groups compared patient by patient
COLORS = {"int8": "#1f77b4", "sim8": "#17becf", "sim6": "#ff7f0e", "sim4": "#d62728", "qat8": "#2ca02c"}


def f(x, nd=2):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    if isinstance(x, float) and math.isinf(x):
        return "inf" if x > 0 else "-inf"
    return f"{x:.{nd}f}"


def med(v):
    """Median keeping +inf (censored), dropping nan (undefined)."""
    v = sorted(x for x in v if not math.isnan(x))
    if not v:
        return math.nan
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def boot(per_patient, stat=med, n=N_BOOT, seed=0):
    vals = [v for v in per_patient if not math.isnan(v)]
    rng = np.random.default_rng(seed)
    return np.array([stat(list(rng.choice(vals, size=len(vals), replace=True))) for _ in range(n)])


def pct(b, lo, hi):
    """Percentiles of a bootstrap sample that may hold +inf (np.percentile would return nan)."""
    b = np.sort(b)
    idx = lambda q: b[min(len(b) - 1, max(0, int(math.ceil(q / 100 * len(b))) - 1))]
    return float(idx(lo)), float(idx(hi))


def load(runs):
    jobs = defaultdict(lambda: defaultdict(list))
    for p in sorted(glob.glob(os.path.join(ROOT, runs, "*", "fold*_seed*.json"))):
        s = json.load(open(p))
        jobs[s["patient"]][s["seed"]].append(s)
    if not jobs:
        raise SystemExit(f"no job summaries in {runs}")
    return jobs


def frontiers(jobs):
    """patient -> seed -> {(variant, thr_mode): frontier}"""
    return {p: {s: patient_frontier([r for j in js for r in j["frontier"]]) for s, js in seeds.items()}
            for p, seeds in jobs.items()}


def excess_by(fr, model, mode="own"):
    out = defaultdict(dict)
    for p, seeds in fr.items():
        for s, F in seeds.items():
            if (model, mode) in F:
                out[p][s] = excess_latency(F[("fp32", "own")], F[(model, mode)])[0]
    return out


# ---------- 1 ----------
def equivalence(name, fr, md):
    md += [f"### {name}", ""]
    null = [x for seeds in fr.values() for x in seed_band({s: F[("fp32", "own")] for s, F in seeds.items()})]
    band = band_95(null)
    md += [f"FP32 seed band {f(band[0])} to {f(band[1])} s. The registered rule (above the band and >= {MARGIN:g} s) "
           f"could declare a pooled shift only from {f(max(band[1], MARGIN))} s.", "",
           "| model | pooled | 90% bootstrap CI | equivalent within +/-2 s (bootstrap) | mixed-model mean [90% CI] | "
           "equivalent (mixed model) | bootstrap SE | shift detected with 80% power | patients with a defined value | "
           "patients whose median is censored |", "|---|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        ex = excess_by(fr, m)
        if not ex:
            continue
        pooled, per_patient = pooled_excess(ex)
        b = boot(list(per_patient.values()))
        lo, hi = pct(b, 5, 95)
        eq_b = -MARGIN < lo and hi < MARGIN
        mm = mixed_model([(p, s, x) for p, seeds in ex.items() for s, x in seeds.items()])
        if mm:
            se = (mm["ci"][1] - mm["ci"][0]) / (2 * 1.959964)
            mlo, mhi = mm["mean"] - 1.644854 * se, mm["mean"] + 1.644854 * se
            mtxt, eq_m = f"{f(mm['mean'])} [{f(mlo)}, {f(mhi)}]", -MARGIN < mlo and mhi < MARGIN
        else:
            mtxt, eq_m = "n/a", False
        fin = b[np.isfinite(b)]
        se_b = float(np.std(fin)) if len(fin) == len(b) else math.inf
        mde = (1.959964 + 0.841621) * se_b
        md.append(f"| {m} | {f(pooled)} | [{f(lo)}, {f(hi)}] | {'yes' if eq_b else 'no'} | {mtxt} | "
                  f"{'yes' if eq_m else 'no'} | {f(se_b)} | {f(mde)} | "
                  f"{sum(not math.isnan(v) for v in per_patient.values())}/{len(fr)} | "
                  f"{sum(v == math.inf for v in per_patient.values())} |")
    md.append("")


# ---------- 2 ----------
def window_vs_frontier(name, jobs, fr, md, points):
    ex = {m: excess_by(fr, m) for m in MODELS}
    md += [f"### {name}", "",
           "Median over patient-seeds of the change against FP32 (fold-weighted by test hours). Discordant: "
           "|change in AUROC| < 0.005 while the excess latency is >= 2 s or censored.", "",
           "| model | d AUROC | d AUPRC | d specificity | d voted window sensitivity | pooled excess (s) | censored | "
           "discordant | Spearman(d AUROC, excess) |", "|---|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        rows = []
        for p, seeds in jobs.items():
            for s, js in seeds.items():
                if m not in js[0]["window"]:
                    continue
                h = np.array([j["window"]["fp32"]["epidenet"]["hours"] for j in js])
                d = {}
                for k in ("auroc", "auprc", "specificity"):
                    d[k] = float(np.sum(h * [j["window"][m][k] - j["window"]["fp32"][k] for j in js]) / h.sum())
                d["sens"] = float(np.sum(h * [j["window"][m]["epidenet"]["sens_vote"] - j["window"]["fp32"]["epidenet"]["sens_vote"]
                                              for j in js]) / h.sum())
                rows.append((p, s, d, ex[m].get(p, {}).get(s, math.nan)))
        if not rows:
            continue
        x = [r[3] for r in rows]
        disc = sum(abs(r[2]["auroc"]) < 0.005 and (r[3] >= MARGIN) for r in rows if not math.isnan(r[3]))
        rho = spearman([r[2]["auroc"] for r in rows], [min(v, 1e6) for v in x])
        md.append(f"| {m} | {med([r[2]['auroc'] for r in rows]):+.4f} | {med([r[2]['auprc'] for r in rows]):+.4f} | "
                  f"{med([r[2]['specificity'] for r in rows]):+.4f} | {med([r[2]['sens'] for r in rows]):+.3f} | "
                  f"{f(pooled_excess(ex[m])[0])} | {sum(v == math.inf for v in x)}/{len(x)} | {disc}/{len(x)} | {f(rho)} |")
        points[name][m] = [(r[2]["auroc"], r[3]) for r in rows]
    md.append("")


def plot_window(points, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    names = list(points)
    cols = min(3, len(names))
    rows = -(-len(names) // cols)
    fig, axes = plt.subplots(rows, cols, figsize=(4.2 * cols, 3.6 * rows), sharey=True, squeeze=False)
    for ax in axes.flat[len(names):]:
        ax.axis("off")
    axes = axes.flat[:len(names)]
    colors = COLORS
    top = 60.0
    for ax, n in zip(axes, names):
        for m, pts in points[n].items():
            xs = [a for a, e in pts if not math.isnan(e)]
            ys = [min(e, top) for a, e in pts if not math.isnan(e)]
            ax.scatter(xs, ys, s=10, alpha=0.6, label=m, color=colors[m])
        ax.axhline(top, color="grey", lw=0.6, ls=":")
        ax.axhspan(-MARGIN, MARGIN, color="grey", alpha=0.12)
        ax.set_title(n)
        ax.set_xlabel("change in window AUROC vs FP32")
    for i, ax in enumerate(axes):
        if i % cols == 0:
            ax.set_ylabel(f"excess latency (s; censored drawn at {top:g})")
    axes[-1].legend(fontsize=7, loc="center right")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------- 3 ----------
def fp_definitions(name, jobs, fr, md):
    by_seed = defaultdict(lambda: [0.0, 0.0, 0.0, 0.0])  # seed -> raw fp, voted fp, event fp, hours
    for p, seeds in jobs.items():
        for s, js in seeds.items():
            for j in js:
                e = j["window"]["fp32"]["epidenet"]
                a = by_seed[s]
                a[0] += e["fp_per_h_raw"] * e["hours"]
                a[1] += e["fp_per_h_vote"] * e["hours"]
                a[2] += next(r["fp"] for r in j["frontier"] if r["variant"] == "fp32" and r["thr_mode"] == "own"
                             and r["smooth_s"] == DEFAULT_SMOOTH)
                a[3] += e["hours"]
    raw, vote, ev = (float(np.mean([a[i] / a[3] for a in by_seed.values()])) for i in range(3))
    md.append(f"| {name} | {f(raw)} | {f(vote)} | {f(ev, 3)} | {f(raw / ev, 1)}x | {f(vote / ev, 1)}x |")


def check_c_definitions(path, md):
    rows = defaultdict(lambda: [0, 0, 0.0])
    for p in glob.glob(os.path.join(ROOT, path, "chb*", "fold*_seed*.json")):
        s = json.load(open(p))
        for c in s["check"]:
            a = rows[s["seed"]]
            a[0] += c["fp_windows"]
            a[1] += c["fp_events"]
            a[2] += c["hours"]
    if rows:
        w = float(np.mean([a[0] / a[2] for a in rows.values()]))
        e = float(np.mean([a[1] / a[2] for a in rows.values()]))
        md += ["", f"EEGformer's check C (its own protocol, 8 s windows every 2 s, voted): {f(w)} false-positive windows per "
                   f"hour against {f(e)} false-positive events per hour (consecutive windows merged), a factor of {f(w / e, 1)}; "
                   "the paper reports the event count (0.15 per hour)."]


# ---------- 4 ----------
def cost_curve(name, fr, md, curves):
    md += [f"### {name}", "",
           "Utility = sensitivity - lam x false alarms per 24 h, each model at its best smoothing width (own threshold). "
           "Median over seeds, then patients, of the paired change against FP32; 95% patient-bootstrap interval.", "",
           "| model | " + " | ".join(f"lam {l:g}: d utility [95% CI]; d sensitivity" for l in LAMBDAS) + " |",
           "|---|" + "---|" * len(LAMBDAS)]
    for m in MODELS:
        cells, cur = [], []
        for lam in LAMBDAS:
            du, ds = defaultdict(dict), defaultdict(dict)
            for p, seeds in fr.items():
                for s, F in seeds.items():
                    if (m, "own") not in F:
                        continue
                    best = {}
                    for v in ("fp32", m):
                        pts = F[(v, "own")]
                        u = [(q["detected"] / q["seizures"] - lam * q["fa_per_24h"], q["detected"] / q["seizures"]) for q in pts]
                        best[v] = max(u)
                    du[p][s] = best[m][0] - best["fp32"][0]
                    ds[p][s] = best[m][1] - best["fp32"][1]
            if not du:
                break
            pu, per_u = pooled_excess(du)
            psens, _ = pooled_excess(ds)
            lo, hi = pct(boot(list(per_u.values())), 2.5, 97.5)
            cells.append(f"{f(pu, 3)} [{f(lo, 3)}, {f(hi, 3)}]; {f(psens, 3)}")
            cur.append((lam, pu, lo, hi))
        if cells:
            md.append(f"| {m} | " + " | ".join(cells) + " |")
            curves[name][m] = cur
    md.append("")


def plot_cost(curves, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    names = list(curves)
    cols = min(3, len(names))
    rows = -(-len(names) // cols)
    fig, axes = plt.subplots(rows, cols, figsize=(4.2 * cols, 3.4 * rows), squeeze=False)
    for ax in axes.flat[len(names):]:
        ax.axis("off")
    axes = axes.flat[:len(names)]
    for ax, n in zip(axes, names):
        for m, cur in curves[n].items():
            if m not in ("int8", "sim6", "sim4", "qat8"):
                continue
            lam, pu, lo, hi = zip(*cur)
            ax.plot(lam, pu, marker="o", ms=3, label=m, color=COLORS[m])
            ax.fill_between(lam, lo, hi, alpha=0.15, color=COLORS[m])
        ax.axhline(0, color="grey", lw=0.6)
        ax.set_xscale("log")
        ax.set_title(n)
        ax.set_xlabel("lam: sensitivity given up per false alarm per 24 h")
        ax.set_ylabel("change in best utility vs FP32")
    axes[-1].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------- 5 ----------
def threshold_transfer(name, jobs, fr, md):
    md += [f"### {name}", "",
           "Test window specificity pooled over each patient-seed's held-out hours, at the threshold chosen on "
           "validation data for 0.995. Excess latency with FP32's threshold reused (no recalibration) against the "
           "registered own-threshold value.", "",
           "| model | median test specificity | in 0.995 +/- 0.005 | median d specificity vs FP32 | pooled excess, own threshold | "
           "pooled excess, FP32's threshold | censored with FP32's threshold |", "|---|---|---|---|---|---|---|"]
    for m in ["fp32"] + MODELS:
        spec, dspec = [], []
        for p, seeds in jobs.items():
            for s, js in seeds.items():
                if m not in js[0]["window"]:
                    continue
                h = np.array([j["window"]["fp32"]["epidenet"]["hours"] for j in js])
                sp = float(np.sum(h * [j["window"][m]["specificity"] for j in js]) / h.sum())
                sp0 = float(np.sum(h * [j["window"]["fp32"]["specificity"] for j in js]) / h.sum())
                spec.append(sp)
                dspec.append(sp - sp0)
        if not spec:
            continue
        inband = sum(abs(x - TARGET_SPEC) <= 0.005 for x in spec)
        if m == "fp32":
            md.append(f"| fp32 | {med(spec):.4f} | {inband}/{len(spec)} | n/a | n/a | n/a | n/a |")
            continue
        own = pooled_excess(excess_by(fr, m))[0]
        tr = excess_by(fr, m, "fp32")
        trv = [x for seeds in tr.values() for x in seeds.values()]
        md.append(f"| {m} | {med(spec):.4f} | {inband}/{len(spec)} | {med(dspec):+.4f} | {f(own)} | "
                  f"{f(pooled_excess(tr)[0]) if tr else 'n/a'} | {sum(x == math.inf for x in trv)}/{len(trv)} |")
    md.append("")


# ---------- 6 ----------
def patient_features(jobs, fr, runs):
    dw = {}
    try:
        txt = open(os.path.join(ROOT, runs, "stats.md"), encoding="utf-8").read()
        line = re.search(r"Per-patient dwell \(delta = 0\.5\): (.*)", txt).group(1)
        dw = {k: float(v) for k, v in re.findall(r"(\S+) ([0-9.]+)", line)}
    except (OSError, AttributeError):
        pass
    feats = {}
    for p, seeds in fr.items():
        ops = [operating_point(F[("fp32", "own")]) for F in seeds.values()]
        js = next(iter(jobs[p].values()))
        feats[p] = {"seizures": ops[0]["seizures"], "hours": ops[0]["hours"],
                    "FP32 FA/24h": med([o["fa_per_24h"] for o in ops]),
                    "FP32 latency": med([o["median_latency_s"] for o in ops]),
                    "train seizure windows": float(np.mean([j["train_seizure_windows"] for j in js])),
                    "dwell": dw.get(p, math.nan)}
    return feats


def which_patients(per_det, md):
    md += ["| detector | worst 5 patients (median INT8 excess, s) | " + " | ".join(
        f"rho with {k}" for k in ("seizures", "hours", "FP32 FA/24h", "FP32 latency", "train seizure windows", "dwell")) + " |",
        "|---|---|" + "---|" * 6]
    for name, (per_patient, feats) in per_det.items():
        worst = sorted(per_patient.items(), key=lambda kv: -kv[1] if not math.isnan(kv[1]) else math.inf)[:5]
        cells = []
        for k in ("seizures", "hours", "FP32 FA/24h", "FP32 latency", "train seizure windows", "dwell"):
            ps = [p for p in per_patient if p in feats and not math.isnan(per_patient[p]) and not math.isnan(feats[p][k])]
            cells.append(f(spearman([feats[p][k] for p in ps], [min(per_patient[p], 1e6) for p in ps])))
        md.append(f"| {name} | " + ", ".join(f"{p} {f(v, 1)}" for p, v in worst) + " | " + " | ".join(cells) + " |")
    md += ["", "Do the same patients move? Spearman correlation of per-patient median INT8 excess latency between "
           "detectors on the same dataset:", ""]
    for group in DATASETS:
        names = [n for n in group if n in per_det]
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                ps = sorted(p for p in set(per_det[a][0]) & set(per_det[b][0]) if not (math.isnan(per_det[a][0][p]) or math.isnan(per_det[b][0][p])))
                md.append(f"- {a} vs {b}: rho {f(spearman([min(per_det[a][0][p], 1e6) for p in ps], [min(per_det[b][0][p], 1e6) for p in ps]))} "
                          f"over {len(ps)} patients")
    md.append("")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="Name=run_folder")
    ap.add_argument("--check-c", default="runs/eegformer_check")
    ap.add_argument("--out", default=os.path.join(ROOT, "paper", "posthoc"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    dets = []
    for spec in args.runs:
        name, path = spec.split("=", 1)
        jobs = load(path)
        dets.append((name, path, jobs, frontiers(jobs)))

    md = ["# Post-hoc analyses for the MLHC paper (exploratory)", "",
          "Not pre-registered: computed after the registered results were read, from the job summaries "
          "(`scripts/posthoc_mlhc.py`). Run folders: " + ", ".join(f"{n} `{p}`" for n, p, _, _ in dets) + ".", "",
          "## 1. Equivalence (TOST, margin +/-2 s) and the smallest detectable shift", "",
          "Equivalent: the 90% interval lies inside (-2, 2) s, i.e. both one-sided tests reject at 5%. Shift detected "
          "with 80% power: (1.96 + 0.84) x the bootstrap standard error of the pooled value (inf if censored values "
          "enter the bootstrap).", ""]
    for name, path, jobs, fr in dets:
        equivalence(name, fr, md)

    md += ["## 2. Window metrics against the false-alarm/latency frontier", ""]
    points = defaultdict(dict)
    for name, path, jobs, fr in dets:
        window_vs_frontier(name, jobs, fr, md, points)
    plot_window(points, os.path.join(args.out, "window_vs_frontier.png"))
    md += ["![window vs frontier](window_vs_frontier.png)", ""]

    md += ["## 3. What \"false alarms per hour\" counts", "",
           "Same FP32 models, pooled over all held-out hours, mean over seeds: false positives per hour counted per "
           "window, per window after the 3-window vote, and as SzCORE events (12 s smoothing, detections within 90 s merged).", "",
           "| detector | window FP/h | voted window FP/h | SzCORE false alarms/h | window / event | voted / event |",
           "|---|---|---|---|---|---|"]
    for name, path, jobs, fr in dets:
        fp_definitions(name, jobs, fr, md)
    check_c_definitions(args.check_c, md)
    md += ["", "Each reimplementation against its paper (from the registered check reports):", "",
           "| check | detection | false positives | published | result |", "|---|---|---|---|---|",
           "| EpiDeNet, registered gate (this study's protocol) | 0.926 | 5.83 voted window FP/h | 0.912; 2.24 voted window FP/h | fail |",
           "| EpiDeNet, protocol-matched (update 1) | 0.951 | 15.56 voted window FP/h | 0.912; 2.24 | fail |",
           "| EpiDeNet, protocol-matched, unweighted loss (exploratory) | 0.926 | 12.18 voted window FP/h | 0.912; 2.24 | fail |",
           "| Ahlawat, operating point (check B) | n/a | 87/120 patient-seeds at specificity 0.995 +/- 0.005 | (target) | pass |",
           "| Siena patient-specific, operating point | n/a | 12/40 in band | (target) | fail |",
           "| Siena cross-patient, operating point | n/a | 34/70 in band | (target) | fail |",
           "| EEGformer, operating point (check B) | n/a | 106/120 in band | (target) | pass |",
           "| EEGformer, protocol-matched (check C) | 1.000 | 22.65 event FP/h | 0.727; 0.15 event FP/h | fail |",
           "| SeizeIT2 EEGformer, operating point (check B) | n/a | 209/265 in band | (target) | pass |",
           "| SeizeIT2 EpiDeNet, operating point (check B) | n/a | 193/265 in band | (target) | pass |", ""]

    md += ["## 4. Cost-weighted operating point", ""]
    curves = defaultdict(dict)
    for name, path, jobs, fr in dets:
        cost_curve(name, fr, md, curves)
    plot_cost(curves, os.path.join(args.out, "cost_curve.png"))
    md += ["![cost curve](cost_curve.png)", ""]

    md += ["## 5. Threshold transfer", ""]
    for name, path, jobs, fr in dets:
        threshold_transfer(name, jobs, fr, md)

    md += ["## 6. Which patients move (CHB-MIT and SeizeIT2 detectors)", "",
           "Spearman correlation across patients between the patient's median INT8 excess latency (censored as "
           "largest) and each characteristic; dwell is the registered H3 predictor (share of FP32 test windows within "
           "0.5 logits of the threshold).", ""]
    per_det = {}
    for name, path, jobs, fr in dets:
        if any(name in g for g in DATASETS):
            per_det[name] = (pooled_excess(excess_by(fr, "int8"))[1], patient_features(jobs, fr, path))
    which_patients(per_det, md)

    out = os.path.join(args.out, "POSTHOC.md")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
