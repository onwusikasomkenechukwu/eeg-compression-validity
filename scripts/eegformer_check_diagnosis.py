"""Post-hoc diagnosis of EEGformer's failed check C (exploratory; not pre-registered).

From the saved FP32 scores of check C (runs/eegformer_check/chb*/fold*_seed*.npz), re-scores every
test record with the paper's protocol (scripts/eegformer_gate.py) at decision thresholds above the
registered 0.5, to see whether the published operating point (32/44 seizures, 0.15 false-positive
events per hour) lies on this model's curve. At 0.5 it must reproduce the registered report
exactly. Also: how the false positives spread over patients and records.

With --runs pointing at a retrained variant (for example runs/eegformer_check_unweighted), the same
sweep runs on that variant.

Usage: python scripts/eegformer_check_diagnosis.py --cache ~/eegcv_cache
         -> <runs>/diagnosis.md
"""
import argparse
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import chbmit  # noqa: E402
from models import SPECS  # noqa: E402
from pipeline import CHECK_HOP_S, Geometry, alarm_raw, eegformer_event_metrics, load_records  # noqa: E402
from run_patient import build_folds  # noqa: E402

THRESHOLDS = [0.5, 0.7, 0.9, 0.95, 0.98, 0.99, 0.995, 0.998, 0.999, 0.9995, 0.9999]
PUBLISHED = (32 / 44, 0.15)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs/eegformer_check")
    ap.add_argument("--data", default="data/chbmit")
    ap.add_argument("--cache", default=os.path.expanduser("~/eegcv_cache"))
    args = ap.parse_args()
    g = Geometry(SPECS["eegformer"])
    channels = SPECS["eegformer"].channels["chbmit"]
    folds_by_patient, recs = {}, {}
    res = defaultdict(lambda: defaultdict(list))   # thr -> seed -> [metrics]
    per_record = defaultdict(list)                 # (patient, record) -> [(fp_events, hours)] at 0.5
    registered = defaultdict(list)
    for p in sorted(glob.glob(os.path.join(ROOT, args.runs, "chb*", "fold*_seed*.json"))):
        s = json.load(open(p))
        pat, k, seed = s["patient"], int(s["fold"]), s["seed"]
        if pat not in folds_by_patient:
            folds_by_patient[pat] = build_folds(chbmit, os.path.join(ROOT, args.data), "patient", pat, channels, "eegformer")[0]
        test = folds_by_patient[pat][k]
        for path in test:
            if path not in recs:
                recs[path] = load_records([path], args.cache, chbmit, channels, g)[0][1]
        scores = np.load(p[:-5] + ".npz")["test_fp32"]
        registered[seed] += s["check"]
        i = 0
        for path in test:
            r = recs[path]
            n = len(range(0, r[0].shape[1] - g.win + 1, CHECK_HOP_S * g.fs))
            sc = scores[i:i + n]
            i += n
            for thr in THRESHOLDS:
                m = eegformer_event_metrics(r, alarm_raw(sc, thr), g)
                res[thr][seed].append(m)
                if thr == 0.5:
                    per_record[(pat, os.path.basename(path))].append((m["fp_events"], m["hours"]))
        if i != len(scores):
            raise SystemExit(f"{p}: {len(scores)} scores, {i} windows rebuilt")

    def pooled(ms):
        det = sum(m["detected"] for m in ms) / sum(m["seizures"] for m in ms)
        fph = sum(m["fp_events"] for m in ms) / sum(m["hours"] for m in ms)
        lat = [x for m in ms for x in m["latencies_s"]]
        seg = sum(m["seizure_windows_detected"] for m in ms) / max(sum(m["seizure_windows"] for m in ms), 1)
        return det, fph, seg, float(np.mean(lat)) if lat else float("nan")

    same = all(pooled(res[0.5][s])[:2] == pooled(registered[s])[:2] for s in registered)
    md = ["# EEGformer check C: post-hoc diagnosis (exploratory)", "",
          f"Saved FP32 scores of `{args.runs}` re-scored with the paper's protocol at decision thresholds above the "
          f"registered 0.5. Reproduces the registered report at 0.5: **{'yes' if same else 'NO'}**.", "",
          "| threshold | seizures detected (mean over seeds) | event FP/h | segment sensitivity | mean latency (s) |",
          "|---|---|---|---|---|"]
    for thr in THRESHOLDS:
        rows = [pooled(res[thr][s]) for s in sorted(res[thr])]
        det, fph, seg, lat = (float(np.mean([r[i] for r in rows])) for i in range(4))
        md.append(f"| {thr:g} | {det:.3f} | {fph:.3f} | {seg:.3f} | {lat:.1f} |")
    md += ["", f"Published (Table IV): {PUBLISHED[0]:.3f} detected, {PUBLISHED[1]} FP/h, segment sensitivity 0.655, "
               "latency 15.2 s. Registered pass rule: detection >= 0.455, FP/h 0.075-0.30.", "",
           "## Where the false positives are (threshold 0.5, mean over seeds)", "",
           "| patient | records | hours | event FP/h | share of all FP events |", "|---|---|---|---|---|"]
    tot = sum(fp for v in per_record.values() for fp, _ in v)
    by_pat = defaultdict(lambda: [0, 0.0, 0])
    for (pat, rec), v in per_record.items():
        a = by_pat[pat]
        a[0] += sum(fp for fp, _ in v)
        a[1] += float(np.mean([h for _, h in v]))
        a[2] += 1
    nseeds = len(registered)
    for pat, (fp, h, n) in sorted(by_pat.items()):
        md.append(f"| {pat} | {n} | {h:.0f} | {fp / nseeds / h:.2f} | {fp / tot:.2f} |")
    recs_fph = sorted(((sum(fp for fp, _ in v) / len(v)) / v[0][1] for v in per_record.values()))
    md += ["", f"Per record (mean over seeds): median {np.median(recs_fph):.2f} FP/h, "
               f"{sum(x == 0 for x in recs_fph)}/{len(recs_fph)} records with none, max {max(recs_fph):.2f}."]
    out = os.path.join(ROOT, args.runs, "diagnosis.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
