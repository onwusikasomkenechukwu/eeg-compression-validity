#!/usr/bin/env bash
# SeizeIT2 (update 9) and the post-hoc check C diagnosis on the GPU workstation, in one script.
#
#   bash scripts/run_seizeit2_ws.sh diagnose                         any time (post hoc, exploratory)
#   bash scripts/run_seizeit2_ws.sh preflight                        before update 9 is submitted
#   SEEDS="0 1 2" bash scripts/run_seizeit2_ws.sh run --registered   only after update 9 is submitted,
#                                                                    with the seeds it registers
#   bash scripts/run_seizeit2_ws.sh status
#
# diagnose (about 30 min): EEGformer's check C again with plain (unweighted) cross-entropy in both
#   phases -> runs/eegformer_check_unweighted, its check C report, and the threshold sweep of
#   scripts/eegformer_check_diagnosis.py on both the registered and the unweighted check C.
# preflight (a few hours): environment, SeizeIT2 present (125 subjects), unit tests, EEGformer's
#   two-channel parameter count, signal cache for every SeizeIT2 recording (bte2, about 45 GB),
#   a 2-epoch smoke run of both models on one subject, and the repeatability check (one full job of
#   each model run at the same time on GPU 0 and GPU 1, compared array by array, then deleted).
#   Writes runs/stage5_seizeit2_eegformer/PREFLIGHT.md with times and a run-length estimate per
#   number of seeds, for update 9's brackets.
# run --registered (backgrounds itself; resumable: rerun the same command after a crash):
#   1. EEGformer: pre-training per subject and seed, then the plan's folds  -> runs/stage5_seizeit2_eegformer
#   2. EpiDeNet: the plan's folds                                            -> runs/stage5_seizeit2_epidenet
#   3. W4A8 and FP16 from the saved FP32 weights, both models (exploratory)  -> <run>_bitwidths
#   4. analyses: frontier summary with fidelity check B, statistics, caps, for both models
# One runner per GPU, GPU_WORKERS jobs each (default 2); training on the GPU (cuDNN deterministic),
# quantization and scoring on the CPU at 4 threads per job.
#
# Settings: PY (~/venvs/eegcv/bin/python), GPU_WORKERS (2), RESCORE_WORKERS (8), CACHE (~/eegcv_cache).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
PY="${PY:-$HOME/venvs/eegcv/bin/python}"
P="$PY -W ignore"
GPU_WORKERS="${GPU_WORKERS:-2}"
RESCORE_WORKERS="${RESCORE_WORKERS:-8}"
CACHE="${CACHE:-$HOME/eegcv_cache}"
DATA=data/seizeit2
EF=runs/stage5_seizeit2_eegformer
ED=runs/stage5_seizeit2_epidenet
CHECK=runs/eegformer_check
CHECK_U=runs/eegformer_check_unweighted
mkdir -p "$EF" "$ED"

say() { echo "[$(date -u +%Y-%m-%dT%H:%M:%SZ)] $*"; }
die() { say "STOP: $*"; exit 1; }

count_done() {
  local pre fold
  pre=$(find "$1/_pretrain" -maxdepth 1 -name '*.json' 2>/dev/null | wc -l || true)
  fold=$(find "$1" -mindepth 2 -maxdepth 2 -name 'fold*_seed*.json' -not -path '*/_pretrain/*' 2>/dev/null | wc -l || true)
  echo "$pre $fold"
}

design() {  # "<subjects> <folds> <test hours> <subject of the smoke run> <its fold-0 hours>": the plan's fold design on SeizeIT2
  $P - "$DATA" <<'EOF'
import sys
sys.path.insert(0, "src"); sys.path.insert(0, "scripts")
import seizeit2
from run_patient import build_folds
root = sys.argv[1]
subs, folds, hours, first = 0, 0, 0.0, None
for pat in seizeit2.list_patients(root):
    try:
        f, _ = build_folds(seizeit2, root, "patient", pat, "bte2")
    except ValueError:
        continue
    subs += 1
    folds += len(f)
    h = [sum(seizeit2._header(p)[1] for p in fold) / 3600 for fold in f]
    hours += sum(h)
    if first is None:
        first = (pat, h[0])
print(subs, folds, round(hours), first[0], round(first[1], 2))
EOF
}

warm_cache() {
  say "signal cache (bte2, every SeizeIT2 recording; fast when already built)"
  $P - "$CACHE" "$DATA" <<'EOF'
import sys
sys.path.insert(0, "src")
import seizeit2
cache, root = sys.argv[1:3]
n = 0
for pat in seizeit2.list_patients(root):
    for p, _ in seizeit2.usable_records(root, pat, "bte2"):
        seizeit2.load_record(p, cache, "bte2")
        n += 1
print(f"{n} recordings cached")
EOF
}

two_runners() {  # model, output folder, then run_patient.py arguments; one runner per GPU
  local model="$1" out="$2"; shift 2
  TAG="$(date -u +%Y%m%dT%H%M%SZ)"
  for g in 0 1; do
    CUDA_VISIBLE_DEVICES=$g $P scripts/run_patient.py --model "$model" "$@" --workers 0 \
      --gpu-workers "$GPU_WORKERS" --gpu-device cuda --threads 4 --cache "$CACHE" --out "$out" \
      > "$out/runner_gpu${g}_$TAG.log" 2>&1 &
  done
  wait
}

report_runners() {
  local out="$1" expect="$2"
  local logs=("$out"/runner_gpu*_"$TAG".log) ok failed mem pre fold
  ok=$(cat "${logs[@]}" | grep -c ': ok in' || true)
  failed=$(cat "${logs[@]}" | grep -c ': FAILED' || true)
  mem=$(cat "${logs[@]}" | grep -ciE 'out of memory|CUDACachingAllocator|cudaMalloc retries' || true)
  read -r pre fold <<< "$(count_done "$out")"
  say "$out: this attempt $ok ok, $failed FAILED, $mem GPU memory warning line(s); $(( pre + fold )) of $expect jobs done"
  [ "$failed" = 0 ] || die "$out has failed jobs (see ${logs[*]}); fix, then rerun this command (finished jobs are skipped)"
  [ "$(( pre + fold ))" = "$expect" ] || die "$out: $(( pre + fold )) of $expect jobs done; rerun this command"
  [ "$mem" = 0 ] || say "WARNING: GPU memory warnings in $out (rerun check as in update 7 before analysis)"
}

compare_dirs() {
  $P - "$1" "$2" <<'EOF'
import glob, os, sys
import numpy as np
a, b = sys.argv[1:3]
files = sorted(os.path.relpath(p, a) for p in glob.glob(os.path.join(a, "**", "*.npz"), recursive=True))
if not files:
    sys.exit("no saved arrays to compare")
bad = []
for f in files:
    x, y = np.load(os.path.join(a, f)), np.load(os.path.join(b, f))
    if sorted(x.files) != sorted(y.files):
        bad.append(f"{f}: different array names"); continue
    bad += [f"{f}:{k}" for k in x.files if not np.array_equal(x[k], y[k])]
print(f"compared {len(files)} files: " + ("identical" if not bad else "DIFFER: " + ", ".join(bad[:20])))
sys.exit(1 if bad else 0)
EOF
}

job_seconds() { $P -c "import json,sys; print(round(json.load(open(sys.argv[1]))['timing']['total_s']))" "$1"; }

diagnose() {
  mkdir -p "$CHECK_U"
  [ -f "$CHECK/fidelity_check_c.md" ] || die "the registered check C ($CHECK) is not here"
  say "post-hoc diagnosis 1/2: check C with unweighted cross-entropy (both phases), seeds 0-2"
  two_runners eegformer "$CHECK_U" --protocol eegformer --loss unweighted --patients all --seeds 0 1 2
  report_runners "$CHECK_U" 144
  $P scripts/eegformer_gate.py --runs "$CHECK_U" > /dev/null
  say "post-hoc diagnosis 2/2: threshold sweeps"
  $P scripts/eegformer_check_diagnosis.py --runs "$CHECK" --cache "$CACHE" > /dev/null
  $P scripts/eegformer_check_diagnosis.py --runs "$CHECK_U" --cache "$CACHE" > /dev/null
  say "done: $CHECK_U/fidelity_check_c.md, $CHECK/diagnosis.md, $CHECK_U/diagnosis.md"
  cat "$CHECK_U/fidelity_check_c.md" "$CHECK_U/diagnosis.md"
}

preflight() {
  local rep="$EF/PREFLIGHT.md" tmp subs folds hours pat h0
  tmp="$(mktemp -d /tmp/seizeit2_preflight.XXXX)"
  say "preflight; scratch folder $tmp"
  [ "$(find "$DATA" -maxdepth 1 -name 'sub-*' -type d | wc -l)" = 125 ] || \
    die "SeizeIT2 is not complete in $DATA (125 subjects expected): $PY scripts/download_data.py seizeit2"
  {
    echo "# SeizeIT2 preflight (update 9), $(date -u +%Y-%m-%dT%H:%M:%SZ)"
    echo
    echo "No result was produced or inspected: the repeatability runs are compared array by array and deleted."
    echo
    echo "## Environment"
    echo
    echo "- commit: $(git rev-parse HEAD)$( [ -z "$(git status --porcelain --untracked-files=no)" ] || echo ' (tracked files modified!)')"
    echo "- $(lsb_release -ds 2>/dev/null || uname -sr)"
    echo "- NVIDIA driver $(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1); GPUs: $(nvidia-smi --query-gpu=name,memory.total --format=csv,noheader | paste -sd ';')"
    echo "- CPU: $(lscpu | sed -n 's/^Model name: *//p' | head -1), $(nproc) threads; RAM $(free -g | awk '/Mem:/ {print $2}') GB; free disk for the cache $(df -h "$HOME" | awk 'NR==2 {print $4}')"
    $P -c "import platform, torch, onnxruntime as o; print(f'- Python {platform.python_version()}, torch {torch.__version__} (CUDA {torch.version.cuda}, cuDNN {torch.backends.cudnn.version()}), onnxruntime {o.__version__}')"
  } > "$rep"

  say "unit tests"
  if $P -m pytest -q tests > "$tmp/pytest.log" 2>&1; then t="PASS ($(tail -1 "$tmp/pytest.log"))"; else t="FAIL"; fi
  printf '\n## Checks\n\n- unit tests: %s\n' "$t" >> "$rep"
  [ "$t" != FAIL ] || { tail -40 "$tmp/pytest.log"; die "unit tests failed"; }
  $P -c "
import sys; sys.path.insert(0, 'src')
from eegformer import EEGformer
from epidenet import EpiDeNet
n2 = sum(p.numel() for p in EEGformer(n_channels=2).parameters()); n4 = sum(p.numel() for p in EEGformer(n_channels=4).parameters())
e2 = sum(p.numel() for p in EpiDeNet(n_channels=2).parameters())
print(f'- two-channel models: EEGformer {n2:,} parameters ({n4:,} with 4 channels; only the first convolution changes); EpiDeNet {e2:,}')" >> "$rep"

  warm_cache
  read -r subs folds hours pat h0 <<< "$(design)"
  echo "- design: $subs subjects with at least 3 seizure recordings, $folds folds, $hours test hours per seed" >> "$rep"

  say "smoke run (2 epochs, real data): both models, $pat fold 0"
  CUDA_VISIBLE_DEVICES=0 $P scripts/run_patient.py --dataset seizeit2 --model eegformer --patients "$pat" --folds 0 --seeds 0 \
    --workers 0 --gpu-workers 1 --gpu-device cuda --threads 4 --cache "$CACHE" --smoke --out "$tmp/smoke_ef" > "$tmp/smoke_ef.log" 2>&1
  CUDA_VISIBLE_DEVICES=1 $P scripts/run_patient.py --dataset seizeit2 --model epidenet --patients "$pat" --folds 0 --seeds 0 \
    --workers 0 --gpu-workers 1 --gpu-device cuda --threads 4 --cache "$CACHE" --smoke --out "$tmp/smoke_ed" > "$tmp/smoke_ed.log" 2>&1
  grep -q FAILED "$tmp/smoke_ef.log" "$tmp/smoke_ed.log" && { cat "$tmp/smoke_ef.log" "$tmp/smoke_ed.log"; die "smoke run failed"; }
  [ "$(grep -c ': ok in' "$tmp/smoke_ef.log")" = 2 ] && [ "$(grep -c ': ok in' "$tmp/smoke_ed.log")" = 1 ] || \
    { cat "$tmp/smoke_ef.log" "$tmp/smoke_ed.log"; die "smoke run did not finish"; }
  echo "- smoke run, 2 epochs on real data ($pat fold 0, EEGformer both phases and EpiDeNet): PASS" >> "$rep"

  local r same
  for model in eegformer epidenet; do
    say "repeatability: $model, $pat fold 0 seed 0, full epochs, on GPU 0 and GPU 1 at once"
    for g in 0 1; do
      CUDA_VISIBLE_DEVICES=$g $P scripts/run_patient.py --dataset seizeit2 --model $model --patients "$pat" --folds 0 --seeds 0 \
        --workers 0 --gpu-workers 1 --gpu-device cuda --threads 4 --cache "$CACHE" --out "$tmp/repeat_${model}_gpu$g" > "$tmp/repeat_${model}_gpu$g.log" 2>&1 &
    done
    wait
    grep -q FAILED "$tmp/repeat_${model}_gpu0.log" "$tmp/repeat_${model}_gpu1.log" && { cat "$tmp/repeat_${model}_gpu"*.log; die "repeatability run ($model) failed"; }
    if same=$(compare_dirs "$tmp/repeat_${model}_gpu0" "$tmp/repeat_${model}_gpu1"); then r=PASS; else r=FAIL; fi
    echo "- repeatability ($model, $pat pre-training if any + fold 0 seed 0, GPU 0 vs GPU 1, all saved arrays): $r ($same)" >> "$rep"
    [ "$r" = PASS ] || die "repeatability check failed for $model: see $rep; the run must not start"
  done

  local pre fef fed
  pre=$(job_seconds "$tmp/repeat_eegformer_gpu0/_pretrain/${pat}_seed0.json")
  fef=$(job_seconds "$tmp/repeat_eegformer_gpu0/$pat/fold0_seed0.json")
  fed=$(job_seconds "$tmp/repeat_epidenet_gpu0/$pat/fold0_seed0.json")
  pool=$($P -c "import json,sys; s=json.load(open(sys.argv[1])); print(s['pool_records'], s['pool_windows'])" "$tmp/repeat_eegformer_gpu0/_pretrain/${pat}_seed0.json")
  {
    echo
    echo "## Time per job (one job per GPU; the run uses $GPU_WORKERS per GPU)"
    echo
    echo "- EEGformer pre-training ($pat's pool: $pool records/windows): $pre s; EEGformer fold job ($pat fold 0, $h0 h tested): $fef s; EpiDeNet fold job: $fed s"
    $PY -c "
subs, folds, hours, h0 = int('$subs'), int('$folds'), float('$hours'), float('$h0')
pre, fef, fed = float('$pre'), float('$fef'), float('$fed')
slots = 2 * int('$GPU_WORKERS')
scale = hours / folds / h0   # fold jobs scaled by test hours: a rough estimate
for n in (3, 5):
    ef = (subs * n * pre + folds * n * fef * scale) / slots / 3600
    ed = folds * n * fed * scale / slots / 3600
    print(f'- rough estimate with {n} seeds, ignoring slowdown from sharing a GPU: EEGformer {ef:.0f} h, EpiDeNet {ed:.0f} h, '
          f'total {ef + ed:.0f} h ({(ef + ed) / 24:.1f} days) before the rescore')"
  } >> "$rep"
  rm -rf "$tmp"
  say "preflight passed: $rep"
  cat "$rep"
}

status() {
  for d in "$CHECK_U" "$EF" "$ED" "${EF}_bitwidths" "${ED}_bitwidths"; do
    [ -d "$d" ] || continue
    local pre fold
    read -r pre fold <<< "$(count_done "$d")"
    echo "$d: $pre pre-training, $fold fold jobs done; FAILED lines (all attempts): $(cat "$d"/runner*.log "$d"/rescore.log 2>/dev/null | grep -c FAILED || true)"
  done
  [ -f "$EF/RUN_SETTINGS" ] && cat "$EF/RUN_SETTINGS"
  tail -3 "$EF/pipeline.log" 2>/dev/null || true
  nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader 2>/dev/null || true
}

run() {
  [ "${1:-}" = "--registered" ] || die "start the run only after update 9 is submitted on OSF: SEEDS=\"...\" bash $0 run --registered"
  [ -n "${SEEDS:-}" ] || die "set SEEDS to the seeds update 9 registers, e.g. SEEDS=\"0 1 2\""
  [ -z "$(git status --porcelain --untracked-files=no)" ] || die "tracked files are modified; the run must use a clean, registered commit"
  [ -f "$EF/PREFLIGHT.md" ] && ! grep -q "repeatability.*FAIL" "$EF/PREFLIGHT.md" && [ "$(grep -c 'repeatability.*PASS' "$EF/PREFLIGHT.md")" = 2 ] \
    || die "run the preflight first (and pass it)"
  if [ -z "${SZ2_BACKGROUND:-}" ]; then
    SZ2_BACKGROUND=1 SEEDS="$SEEDS" nohup bash "$0" run --registered >> "$EF/pipeline.log" 2>&1 &
    echo "started in the background (pid $!). Follow:  tail -f $EF/pipeline.log   Progress:  bash $0 status"
    exit 0
  fi
  local subs folds hours pat h0 n
  read -r subs folds hours pat h0 <<< "$(design)"
  n=$(echo $SEEDS | wc -w)
  say "run at commit $(git rev-parse HEAD), seeds $SEEDS"
  git rev-parse HEAD > "$EF/RUN_COMMIT"
  echo "commit $(git rev-parse HEAD); seeds $SEEDS; $subs subjects, $folds folds" > "$EF/RUN_SETTINGS"
  cp "$EF/RUN_SETTINGS" "$ED/RUN_SETTINGS"
  warm_cache

  say "1/4 EEGformer: $subs subjects, seeds $SEEDS"
  two_runners eegformer "$EF" --dataset seizeit2 --patients all --seeds $SEEDS
  report_runners "$EF" $(( subs * n + folds * n ))

  say "2/4 EpiDeNet: $subs subjects, seeds $SEEDS"
  two_runners epidenet "$ED" --dataset seizeit2 --patients all --seeds $SEEDS
  report_runners "$ED" $(( folds * n ))

  say "3/4 W4A8 and FP16 from the saved weights"
  for d in "$EF" "$ED"; do
    mkdir -p "${d}_bitwidths"
    $P scripts/rescore_bitwidths.py --runs "$d" --out "${d}_bitwidths" --data-root "$DATA" --workers "$RESCORE_WORKERS" \
      --threads 4 --cache "$CACHE" >> "${d}_bitwidths/rescore.log" 2>&1
    grep -q FAILED "${d}_bitwidths/rescore.log" && die "rescore had failures (see ${d}_bitwidths/rescore.log); rerun this command"
  done

  say "4/4 analyses"
  for d in "$EF" "$ED"; do
    $P scripts/analyze_frontier.py --runs "$d" > "$d/frontier.txt" 2>&1
    $P scripts/analyze_stats.py --runs "$d" > "$d/stats.txt" 2>&1
    $P scripts/analyze_stats.py --runs "$d" --caps 0.5 1 2 > "$d/caps.txt" 2>&1
    $P scripts/analyze_stats.py --runs "${d}_bitwidths" --models int8 sim6 sim4 w4a8 fp16 --excess-only > "${d}_bitwidths/excess.txt" 2>&1
    $P scripts/analyze_stats.py --runs "${d}_bitwidths" --models int8 sim6 sim4 w4a8 fp16 --excess-only --caps 0.5 1 2 > "${d}_bitwidths/caps.txt" 2>&1
  done
  date -u +%Y-%m-%dT%H:%M:%SZ > "$EF/DONE"
  say "done. Reports: $EF/summary.md, $EF/stats.md, $EF/caps.md, $ED/summary.md, $ED/stats.md, $ED/caps.md, and the _bitwidths folders"
}

case "${1:-}" in
  diagnose) diagnose ;;
  preflight) preflight ;;
  run) shift; run "$@" ;;
  status) status ;;
  *) sed -n 2,28p "$0"; exit 2 ;;
esac
