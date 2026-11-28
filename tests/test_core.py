"""Correctness tests for the pipeline's building blocks. Run: python -m pytest tests -q"""
import math
import os
import sys

import numpy as np
import pytest
import torch

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from chbmit import FS, make_folds, seizure_fraction, window_starts  # noqa: E402
from epidenet import EpiDeNet  # noqa: E402
from frontier import censored_median, excess_latency, pooled_excess, seed_band  # noqa: E402
from pipeline import EPIDENET, alarm_raw, load_fp32, smooth_seconds, smooth_votes, to_events  # noqa: E402
from quantize import QAT, FakeQuant, OnnxInt8, fold_bn  # noqa: E402
from stats import bootstrap_ci, concentration, dwell, error_autocorr, mixed_model  # noqa: E402

WIN = EPIDENET.win
from scoring import score_record  # noqa: E402


# --- scoring (SzCORE rules and the plan's latency) -------------------------------------------

REF = [(2996.0, 3036.0)]


@pytest.mark.parametrize("hyp, tp, fp, lat", [
    ([(3004.0, 3041.0)], 1, 0, 8.0),                      # detected 8 s late
    ([(2986.0, 3036.0)], 1, 0, -10.0),                    # inside the 30 s pre-ictal tolerance
    ([(600.0, 610.0)], 0, 1, None),                       # missed + one false alarm
    ([(3004.0, 3036.0), (300.0, 304.0), (364.0, 368.0)], 1, 1, 8.0),   # 60 s gap: merged
    ([(3004.0, 3036.0), (300.0, 304.0), (424.0, 428.0)], 1, 2, 8.0),   # 120 s gap: separate
    ([(300.0, 304.0), (3004.0, 3036.0)][::-1], 1, 1, 8.0),            # unsorted input is sorted
])
def test_szcore_scoring(hyp, tp, fp, lat):
    s, lats = score_record(REF, hyp, 3600.0)
    assert (s.tp, s.fp, lats[0]) == (tp, fp, lat)


def test_false_alarm_before_seizure_is_not_an_early_detection():
    # SzCORE merges an alarm 70 s before onset with the real detection (gap < 90 s), so the
    # merged event starts at -70 s; latency must still come from the real alarm at +8 s.
    s, lats = score_record(REF, [(2926.0, 2930.0), (3004.0, 3036.0)], 3600.0)
    assert s.tp == 1 and lats == [8.0]


def test_long_seizure_gets_one_latency_from_its_true_onset():
    # SzCORE splits a 600 s seizure into 300 s pieces; latency is per annotated seizure.
    s, lats = score_record([(1000.0, 1600.0)], [(1010.0, 1600.0)], 3600.0)
    assert s.refTrue == 2 and s.tp == 2
    assert lats == [10.0]


# --- smoothing and alarm timing ----------------------------------------------------------------

def test_vote_and_seconds_smoothing():
    p = np.array([0, 1, 0, 0, 1, 1, 0, 1, 0, 0], bool)
    assert smooth_votes(p).astype(int).tolist() == [0, 0, 0, 0, 0, 1, 1, 1, 0, 0]
    # W = 3 s at a 1 s hop: alarm when more than half of the last 3 decisions are positive.
    assert smooth_seconds(p, 3).astype(int).tolist() == [0, 0, 0, 0, 0, 1, 1, 1, 0, 0]
    assert smooth_seconds(np.ones(5, bool), 12).all()      # partial history at the start


def test_threshold_keeps_specificity_with_tied_scores():
    # A collapsed quantized model: 90% of seizure-free windows share its top score, so the
    # 99.5% quantile lands on the tie (as for 4-bit Ahlawat on chb01).
    rng = np.random.default_rng(0)
    neg = np.concatenate([np.full(9000, 0.9), rng.uniform(0, 0.5, 1000)])
    thr = float(np.quantile(neg, 0.995))
    assert np.mean(~alarm_raw(neg, thr)) >= 0.995           # target met despite the ties
    assert np.mean(neg < thr) < 0.5                         # what '>=' would have given


def test_alarm_is_timed_at_window_end():
    alarm = np.zeros(100, bool)
    alarm[10:13] = True                                     # windows starting at 10, 11, 12 s
    ev = to_events(alarm, duration=104.0)
    assert ev == [(14.0, 17.0)]                             # first decision at 10 + 4 s
    s, lats = score_record([(12.0, 40.0)], ev, 104.0)
    assert lats == [2.0]


# --- windows, labels, folds ----------------------------------------------------------------------

def test_seizure_fraction_and_folds():
    starts = window_starts(20 * FS, WIN, WIN)
    assert seizure_fraction(starts, WIN, [(6.0, 10.0)], 20 * FS).tolist() == [0, 0.5, 0.5, 0, 0]
    recs = [(f"r{i}", i in (2, 5, 9)) for i in range(12)]
    folds = make_folds(recs)
    assert len(folds) == 3
    flat = [p for f in folds for p in f]
    assert sorted(flat) == sorted(p for p, _ in recs)       # every record exactly once
    assert all(sum(dict(recs)[p] for p in f) == 1 for f in folds)  # one seizure record per fold


# --- quantization --------------------------------------------------------------------------------

def _synthetic(n, gen):
    """Noise windows; class 1 adds an 8 Hz rhythm of random amplitude (a seizure stand-in)."""
    y = torch.randint(0, 2, (n,), generator=gen)
    t = torch.arange(1024) / FS
    amp = (0.3 + torch.rand(n, 1, 1, 1, generator=gen)) * y[:, None, None, None]
    x = torch.randn(n, 1, 4, 1024, generator=gen) + amp * torch.sin(2 * math.pi * 8 * t)
    return x, y


@pytest.fixture(scope="module")
def trained_like_model():
    """A briefly trained model: an untrained one outputs a near-constant score, so any
    quantization noise swamps it and agreement tests mean nothing."""
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(0)
    m = EpiDeNet()
    opt = torch.optim.Adam(m.parameters(), lr=3e-3)
    for _ in range(60):
        x, y = _synthetic(64, gen)
        opt.zero_grad()
        torch.nn.functional.cross_entropy(m(x), y).backward()
        opt.step()
    x, _ = _synthetic(256, gen)
    return m.eval(), x


def test_fold_bn_is_exact(trained_like_model):
    m, x = trained_like_model
    with torch.no_grad():
        assert torch.allclose(m(x), fold_bn(m)(x), atol=1e-4)


def test_fake_quant_error_grows_as_bits_fall(trained_like_model):
    m, x = trained_like_model
    with torch.no_grad():
        ref = m(x)
        err = {b: (FakeQuant(m, b).calibrate(x)(x) - ref).abs().mean().item() for b in (16, 8, 6, 4)}
    assert err[16] < 1e-3
    assert err[16] < err[8] < err[6] < err[4]


def test_onnx_int8_matches_export_and_simulation(trained_like_model):
    m, x = trained_like_model
    q = OnnxInt8(m, x, n_calib=256)
    with torch.no_grad():
        ref = m(x)
        assert (ref - q(x, fp32=True)).abs().max().item() < 1e-3   # FP32 export is faithful
        int8, sim8 = q(x), FakeQuant(m, 8).calibrate(x)(x)
    # Real INT8 kernels and the 8-bit simulation both track FP32's decision score closely.
    d = lambda a: (a[:, 1] - a[:, 0]).numpy()  # noqa: E731
    assert d(ref).std() > 1.0                                # the model really discriminates
    assert np.corrcoef(d(int8), d(ref))[0, 1] > 0.99
    assert np.corrcoef(d(sim8), d(ref))[0, 1] > 0.99
    assert np.corrcoef(d(int8), d(sim8))[0, 1] > 0.98


def test_qat_starts_as_sim8_trains_and_stays_on_the_grid(trained_like_model):
    m, x = trained_like_model
    qat = QAT(m, 8).calibrate(x).eval()
    with torch.no_grad():
        # Before any fine-tuning, QAT inference is exactly the simulated 8-bit model.
        assert torch.allclose(qat(x), FakeQuant(m, 8).calibrate(x)(x), atol=1e-5)

    # Gradients reach the underlying weights through the straight-through estimator.
    gen = torch.Generator().manual_seed(1)
    qat.train()
    opt = torch.optim.Adam(qat.parameters(), lr=1e-3)
    conv = qat.net.features[1][0]
    before = conv.parametrizations.weight.original.detach().clone()
    losses = []
    for _ in range(20):
        xb, yb = _synthetic(64, gen)
        opt.zero_grad()
        loss = torch.nn.functional.cross_entropy(qat(xb), yb)
        loss.backward()
        opt.step()
        losses.append(loss.item())
    assert not torch.equal(before, conv.parametrizations.weight.original)
    assert np.mean(losses[-5:]) < 0.5

    # The weights the model computes with sit on a per-channel 8-bit grid.
    qat.eval()
    w = conv.weight.detach().reshape(conv.weight.shape[0], -1)
    for row in w:
        assert len(torch.unique(row)) <= 255
        step = row.abs().max() / 127
        assert torch.allclose(row / step, torch.round(row / step), atol=1e-3)


def test_saved_fp32_weights_rebuild_the_model(trained_like_model, tmp_path):
    m, x = trained_like_model
    mean, std = np.zeros((4, 1), np.float32), np.ones((4, 1), np.float32)
    np.savez(tmp_path / "job.npz", norm_mean=mean, norm_std=std,
             **{f"w_fp32__{n}": v.numpy() for n, v in m.state_dict().items()})
    m2, mean2, std2 = load_fp32(np.load(tmp_path / "job.npz"))
    with torch.no_grad():
        assert torch.equal(m(x), m2(x))
    assert np.array_equal(mean, mean2) and np.array_equal(std, std2)


# --- frontier and the primary endpoint ---------------------------------------------------------

def _front(points):
    return [{"smooth_s": w, "fp": fp, "hours": 10.0, "fa_per_24h": fp / 10 * 24, "median_latency_s": lat,
             "detected": 1, "seizures": 1} for w, fp, lat in points]


def test_censored_median():
    assert censored_median([3.0, 5.0, None]) == 5.0
    assert censored_median([3.0, None, None]) == math.inf
    assert censored_median([2.0, 4.0]) == 3.0


def test_excess_latency_interpolates_along_frontier():
    fp32 = _front([(12, 4, 10.0), (16, 2, 13.0), (20, 1, 16.0)])       # FA0 = 9.6/24h at 10 s
    worse = _front([(12, 6, 10.0), (16, 4, 14.0), (20, 2, 18.0)])
    ex, w, dfa = excess_latency(fp32, worse)
    assert (ex, w) == (4.0, 16)                              # reaches 9.6/24h exactly at 14 s
    assert dfa == pytest.approx(4.8)                         # at 10 s it raises 14.4 vs 9.6 per 24 h
    between = _front([(12, 8, 10.0), (16, 2, 14.0)])         # 19.2 -> 4.8 per 24 h
    ex, w, _ = excess_latency(fp32, between)
    assert ex == pytest.approx(8 / 3) and w == pytest.approx(16 - 4 / 3)  # 2/3 of the way along
    never = _front([(12, 9, 10.0), (16, 8, 14.0), (20, 7, 18.0)])
    assert excess_latency(fp32, never)[0] == math.inf       # censored
    below = _front([(4, 1, 6.0), (12, 0, 9.0)])              # under FA0 even at least smoothing
    assert excess_latency(fp32, below)[0] == -4.0            # upper bound: its 4 s point
    assert excess_latency(fp32, fp32)[0] == 0.0
    assert sorted(seed_band({0: fp32, 1: worse})) == [0.0, 4.0]
    blind = _front([(12, 4, math.inf), (16, 2, math.inf)])   # reference misses half its seizures
    assert math.isnan(excess_latency(blind, worse)[0])       # undefined, not censored


def test_pooled_excess_is_median_of_patient_medians():
    pooled, per = pooled_excess({"a": {0: 1.0, 1: 2.0, 2: 9.0}, "b": {0: 0.0, 1: 0.5, 2: math.nan},
                                 "c": {0: math.inf, 1: math.inf, 2: 3.0}})
    assert per == {"a": 2.0, "b": 0.25, "c": math.inf}
    assert pooled == 2.0


def test_make_folds_needs_three_seizure_records():
    with pytest.raises(ValueError):
        make_folds([("a", True), ("b", True), ("c", False)])


# --- statistics (Stage 1) -------------------------------------------------------------------------

def test_dwell_concentration_bootstrap():
    assert dwell(np.array([0.5, 0.5, 0.99, 0.01]), 0.5, delta=0.5) == 0.5
    assert concentration([10.0, 0.0, 0.0, 0.0, 0.0]) == 1.0          # worst 20% (1 of 5) carries it all
    assert concentration([1.0] * 10) == pytest.approx(0.2)            # evenly spread
    assert concentration([math.inf, 1.0, 0.0]) == 1.0                 # a censored patient dominates
    ci1, ci2 = bootstrap_ci([1.0, 2.0, 3.0, 4.0]), bootstrap_ci([1.0, 2.0, 3.0, 4.0])
    assert ci1 == ci2 and ci1[0] <= 2.5 <= ci1[1]                     # deterministic, covers the median


def test_error_autocorr_white_vs_persistent():
    rng = np.random.default_rng(0)
    p = rng.uniform(0.05, 0.95, 20000)
    white = 1 / (1 + np.exp(-(np.log(p / (1 - p)) + rng.normal(0, 0.1, p.size))))
    assert abs(error_autocorr(p, white, [p.size])[1]) < 0.05
    slow = np.repeat(rng.normal(0, 0.1, p.size // 10), 10)            # error constant for 10 steps
    persistent = 1 / (1 + np.exp(-(np.log(p / (1 - p)) + slow)))
    assert error_autocorr(p, persistent, [p.size])[1] > 0.8


def test_mixed_model_recovers_mean():
    rng = np.random.default_rng(1)
    vals = [(f"p{i}", s, 2.0 + off + rng.normal(0, 0.3)) for i, off in enumerate(rng.normal(0, 1, 12)) for s in range(3)]
    mm = mixed_model(vals)
    assert mm["ci"][0] < 2.0 < mm["ci"][1] and mm["n_patients"] == 12


# --- datasets (skipped when the data is not on this machine) -------------------------------------

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


@pytest.mark.skipif(not os.path.isdir(os.path.join(DATA, "siena")), reason="Siena not downloaded")
def test_siena_annotations_parse_to_physionet_total():
    import siena
    counts = siena.audit_annotations(os.path.join(DATA, "siena"))
    assert all(isinstance(v, int) for v in counts.values()), counts
    assert sum(counts.values()) == siena.EXPECTED_SEIZURES


@pytest.mark.skipif(not os.path.isdir(os.path.join(DATA, "chbmit")), reason="CHB-MIT not downloaded")
def test_chbmit_counts_and_groups():
    import chbmit
    root = os.path.join(DATA, "chbmit")
    groups = chbmit.patient_groups(root)
    assert ("chb01", "chb21") in groups and len(groups) == 23
    recs = [r for p in chbmit.list_patients(root) for r in chbmit.usable_records(root, p)]
    assert len(recs) == 683 and sum(h for _, h in recs) == 138
    assert sum(len(chbmit.seizures(r)) for r, _ in recs) == 185


# --- reimplementation check (EpiDeNet's protocol) and recall at a false-alarm cap -----------------

def test_loocv_seizure_folds_skip_seizure_free_records():
    from records import loocv_seizure_folds
    recs = [(f"r{i}", i in (2, 5, 9)) for i in range(12)]
    assert loocv_seizure_folds(recs) == [["r2"], ["r5"], ["r9"]]
    with pytest.raises(ValueError):
        loocv_seizure_folds([("a", True), ("b", False)])


def test_stratified_holdout_takes_a_quarter_of_each_class():
    from pipeline import stratified_holdout
    y = np.array([1] * 40 + [0] * 400)
    held = stratified_holdout(y, 0.25, np.random.default_rng(0))
    assert (held & (y == 1)).sum() == 10 and (held & (y == 0)).sum() == 100
    assert (held == stratified_holdout(y, 0.25, np.random.default_rng(0))).all()   # the seed fixes it


class _TinyDataset:
    """Three 10 min seizure records and one seizure-free record: noise, plus a strong 8 Hz rhythm
    during each 60 s seizure."""
    NAME = "chbmit"
    RECS = {"s0": [(200.0, 260.0)], "s1": [(300.0, 360.0)], "s2": [(100.0, 160.0)], "free": []}

    @classmethod
    def load_record(cls, p, cache_root, channels):
        rng = np.random.default_rng(sorted(cls.RECS).index(p))
        n = 600 * FS
        x = rng.normal(0, 10, (4, n))
        t = np.arange(n) / FS
        for on, off in cls.RECS[p]:
            sl = slice(int(on * FS), int(off * FS))
            x[:, sl] += 60 * np.sin(2 * math.pi * 8 * t[sl])
        return x.astype(np.float16), cls.RECS[p], 600.0


def test_reimplementation_check_runs_epidenet_protocol():
    from pipeline import run_reimplementation_check
    from records import loocv_seizure_folds
    folds = loocv_seizure_folds([(p, bool(ev)) for p, ev in _TinyDataset.RECS.items()])
    summary, arrays = run_reimplementation_check(folds, 1, None, _TinyDataset, seed=0, threads=1, log=lambda m: None)
    assert summary["protocol"] == "epidenet" and summary["test_records"] == ["s1"]
    assert summary["train_records"] == 2                       # the other seizure records, not "free"
    assert summary["thresholds"] == {"fp32": 0.5}               # default decision, no tuning
    assert summary["es_seizure_windows"] == round(0.25 * (summary["es_seizure_windows"]
                                                          + summary["train_seizure_windows"]))
    e = summary["window"]["fp32"]["epidenet"]                  # the layout sanity_gate.py reads
    assert e["seizures"] == 1 and e["hours"] == pytest.approx(600 / 3600)
    assert {"seizures_detected", "fp_per_h_vote"} <= set(e)
    assert len(arrays["test_fp32"]) == arrays["test_lengths"].sum() == len(arrays["test_labels"])


def test_sensitivity_at_cap_picks_best_width_under_the_cap():
    from frontier import sensitivity_at_cap
    front = [{"smooth_s": w, "fa_per_24h": fa, "detected": d, "seizures": 10}
             for w, fa, d in [(4, 9.0, 10), (12, 2.0, 8), (16, 1.0, 8), (20, 0.5, 6), (30, 0.0, 3)]]
    assert sensitivity_at_cap(front, 2.0) == (8, 10, 12)       # tie on detections: smaller width
    assert sensitivity_at_cap(front, 0.5) == (6, 10, 20)       # at the cap counts
    assert sensitivity_at_cap(front, 0.4) == (3, 10, 30)
    assert sensitivity_at_cap(front[:2], 1.0) is None          # never gets under the cap


def test_unweighted_loss_rerun_trains_with_plain_cross_entropy():
    from pipeline import fit, run_reimplementation_check
    from records import loocv_seizure_folds
    folds = loocv_seizure_folds([(p, bool(ev)) for p, ev in _TinyDataset.RECS.items()])
    summary, _ = run_reimplementation_check(folds, 1, None, _TinyDataset, seed=0, threads=1, log=lambda m: None,
                                            loss="unweighted")
    assert summary["loss"] == "unweighted" and summary["thresholds"] == {"fp32": 0.5}
    with pytest.raises(ValueError):
        fit(EpiDeNet(), None, None, None, None, None, None, 0, "cpu", print, 1e-3, 1, 1, class_weight="focal")


def test_w4a8_uses_4_bit_weights_and_8_bit_activations(trained_like_model):
    m, x = trained_like_model
    with torch.no_grad():
        ref = m(x)
        w4a8 = FakeQuant(m, 4, act_bits=8).calibrate(x)
        w = w4a8.layers[1].weight.reshape(w4a8.layers[1].weight.shape[0], -1)
        assert max(len(torch.unique(row)) for row in w) <= 15          # 4-bit symmetric: 15 levels
        err = {name: (q(x) - ref).abs().mean().item() for name, q in
               {"w4a8": w4a8, "sim4": FakeQuant(m, 4).calibrate(x), "sim8": FakeQuant(m, 8).calibrate(x)}.items()}
    assert err["sim8"] < err["w4a8"] < err["sim4"]


def test_float16_sim_is_close_to_fp32_and_rounds(trained_like_model):
    from quantize import Float16Sim
    m, x = trained_like_model
    with torch.no_grad():
        ref, h = m(x), Float16Sim(m)
        out = h(x)
        w = h.net.features[0][0].weight
    assert torch.equal(w, w.half().float())                              # weights on the FP16 grid
    assert 0 < (out - ref).abs().max().item() < 1e-2


@pytest.mark.parametrize("model", ["epidenet", "ahlawat"])
def test_rescore_fold_rebuilds_a_finished_job_exactly(tmp_path, model):
    from pipeline import rescore_fold, run_fold
    from records import make_folds
    folds = make_folds([(p, bool(ev)) for p, ev in _TinyDataset.RECS.items()])
    summary, saved = run_fold(folds, 0, None, _TinyDataset, model=model, seed=1, threads=1, log=lambda m: None)
    np.savez_compressed(tmp_path / "job.npz", **saved)                  # through the saved file, as in a run
    arrays = np.load(tmp_path / "job.npz")
    res, out = rescore_fold(folds, 0, None, _TinyDataset, arrays, model=model, seed=1, threads=1,
                            log=lambda m: None)
    assert res["checks"]["norm_mean_max_abs_diff"] == 0
    assert res["checks"]["test_fp32_max_abs_diff"] < 1e-5
    assert {r["variant"] for r in res["frontier"]} == {"w4a8", "fp16"}
    assert {r["thr_mode"] for r in res["frontier"]} == {"own", "fp32"}
    assert res["thresholds"]["fp32"] == pytest.approx(summary["thresholds"]["fp32"], abs=1e-6)
    assert len(out["test_w4a8"]) == len(arrays["test_fp32"])


# --- signal cache ----------------------------------------------------------------------------

def test_cache_concurrent_writers_never_expose_a_partial_file(tmp_path):
    """Runners sharing a cache may compute the same record at once (the first workstation launch
    crashed on this): every reader must get the complete array, and no temporary file may remain."""
    from concurrent.futures import ThreadPoolExecutor
    from records import cached
    x = np.arange(256 * 600 * 4, dtype=np.float32).reshape(4, -1) % 1000
    load = lambda _: np.asarray(cached(str(tmp_path), "ds", "p01", "tag", "rec", lambda: x))
    with ThreadPoolExecutor(8) as ex:
        out = list(ex.map(load, range(16)))
    for y in out:
        assert np.array_equal(y, x.astype(np.float16))
    left = os.listdir(tmp_path / "ds" / "p01" / "tag")
    assert left == ["rec.npy"], left


def test_siena_bipolar18_matches_ahlawat_montage():
    """Siena's 18 derived channels are CHB-MIT's BIPOLAR18 in Siena's old 10-20 names, and
    labels match whatever their case (the files spell EEG FP2 and EEG Fp2)."""
    import siena
    from chbmit import BIPOLAR18
    new = {"T3": "T7", "T5": "P7", "T4": "T8", "T6": "P8"}
    got = ["-".join(new.get(c[4:], c[4:]).upper() for c in pair) for pair in siena.CHANNEL_SETS["bipolar18"]]
    assert got == BIPOLAR18
    labels = ["EEG Fp1", "EEG FP2", "EEG CZ", "EEG Cz2"]
    assert siena._find(labels, "EEG Fp2") == 1 and siena._find(labels, "EEG Cz") == 2
    with pytest.raises(KeyError):
        siena._find(labels, "EEG O1")


# --- EEGformer (update 8) --------------------------------------------------------------------

def test_eegformer_matches_table_i():
    from eegformer import EEGformer
    m = EEGformer()
    assert m.S == 81                                                   # 2048 -> 409 -> 81
    assert sum(p.numel() for p in m.parameters()) == 50594             # the paper: 50.6 K
    assert m.conv0(torch.zeros(1, 4, 2048)).shape == (1, 32, 409)
    assert m(torch.zeros(3, 4, 2048)).shape == (3, 2)


@pytest.fixture(scope="module")
def trained_eegformer():
    from eegformer import EEGformer
    torch.manual_seed(0)
    gen = torch.Generator().manual_seed(0)
    m = EEGformer()
    opt = torch.optim.Adam(m.parameters(), lr=3e-3)

    def batch(n):
        x, y = _synthetic(n, gen)
        return torch.cat([x, x], dim=-1)[:, 0], y                      # (n, 4, 2048)
    for _ in range(80):
        x, y = batch(32)
        opt.zero_grad()
        torch.nn.functional.cross_entropy(m(x), y).backward()
        opt.step()
    return m.eval(), batch(128)[0]


def test_eegformer_quantization_reaches_the_attention_matmuls(trained_eegformer):
    from quantize import Float16Sim, MatMul
    m, x = trained_eegformer
    with torch.no_grad():
        ref = m(x)
        d = lambda a: (a[:, 1] - a[:, 0]).numpy()  # noqa: E731
        assert d(ref).std() > 1.0
        fq = {b: FakeQuant(m, b).calibrate(x) for b in (16, 8, 4)}
        assert {i for (mod, i) in fq[8].ranges if isinstance(mod, MatMul)} == {0, 1}   # both operands
        err = {b: (q(x) - ref).abs().mean().item() for b, q in fq.items()}
        assert err[16] < 1e-2 and err[16] < err[8] < err[4]
        assert 0 < (Float16Sim(m)(x) - ref).abs().max().item() < 5e-2
        qat = QAT(m, 8).calibrate(x).eval()
        assert torch.allclose(qat(x), fq[8](x), atol=1e-4)              # QAT starts as sim8
        q = OnnxInt8(m, x, n_calib=128)
        assert (ref - q(x, fp32=True)).abs().max().item() < 1e-3
        assert np.corrcoef(d(q(x)), d(ref))[0, 1] > 0.98
    assert q.quantized_ops["MatMul"]["int8_input"] >= 2                 # the attention products run in INT8
    assert q.quantized_ops["Conv"]["int8_input"] == 2


def _fast_eegformer(monkeypatch):
    import dataclasses
    import models
    spec = dataclasses.replace(models.SPECS["eegformer"], max_epochs=3, pretrain_epochs=3, patience=2,
                               pretrain_patience=2)
    monkeypatch.setitem(models.SPECS, "eegformer", spec)


def test_eegformer_pretrains_then_fine_tunes_and_rescores(monkeypatch, tmp_path):
    import pipeline
    from records import make_folds
    _fast_eegformer(monkeypatch)
    monkeypatch.setattr(pipeline, "QAT_MAX_EPOCHS", 2)
    quiet = dict(threads=1, log=lambda m: None)
    s_pre, a_pre = pipeline.pretrain(["s0", "s2"], None, _TinyDataset, seed=0, **quiet)
    assert s_pre["pool_records"] == 2 and s_pre["training"]["epochs"] <= 3
    np.savez_compressed(tmp_path / "pre.npz", **a_pre)
    pre = dict(np.load(tmp_path / "pre.npz"))
    folds = make_folds([(p, bool(ev)) for p, ev in _TinyDataset.RECS.items()])
    with pytest.raises(ValueError):
        pipeline.run_fold(folds, 0, None, _TinyDataset, model="eegformer", seed=0, **quiet)
    summary, saved = pipeline.run_fold(folds, 0, None, _TinyDataset, model="eegformer", seed=0, pretrained=pre, **quiet)
    assert summary["model"] == "eegformer" and summary["pretrained"]["pool_records"] == 2
    assert summary["onnx_fp32_max_abs_logit_diff"] < 1e-3
    assert set(summary["thresholds"]) == set(pipeline.VARIANTS)
    w = saved["w_fp32__qkv.weight"]
    _, saved2 = pipeline.run_fold(folds, 0, None, _TinyDataset, model="eegformer", seed=0, pretrained=pre, **quiet)
    assert np.array_equal(w, saved2["w_fp32__qkv.weight"])              # repeatable
    np.savez_compressed(tmp_path / "job.npz", **saved)
    res, out = pipeline.rescore_fold(folds, 0, None, _TinyDataset, np.load(tmp_path / "job.npz"), model="eegformer",
                                     seed=0, **quiet)
    assert res["checks"]["norm_mean_max_abs_diff"] == 0 and res["checks"]["test_fp32_max_abs_diff"] < 1e-5


def test_eegformer_check_protocol_and_event_metrics(monkeypatch):
    import pipeline
    from records import loocv_seizure_folds
    _fast_eegformer(monkeypatch)
    g = pipeline.Geometry(pipeline.SPECS["eegformer"])
    # Event metrics on a known prediction: 600 s record, seizure 200-260 s, windows every 2 s.
    x = np.zeros((4, 600 * FS), np.float16)
    starts = window_starts(x.shape[1], g.win, 2 * FS)
    ends = (starts + g.win) / FS
    pred = np.zeros(len(starts), bool)
    sz = seizure_fraction(starts, g.win, [(200.0, 260.0)], x.shape[1]) >= 0.5
    first = np.flatnonzero(sz)[0]
    pred[first + 3:first + 8] = True                                    # detected after 3 seizure windows
    pred[(ends > 270) & (ends < 290)] = True                            # within 15 min after the end: ignored
    pred[(ends > 570) & (ends < 580)] = True                            # 310-320 s after the end: ignored
    m = pipeline.eegformer_event_metrics((x, [(200.0, 260.0)], 600.0), pred, g)
    assert m["detected"] == 1 and m["latencies_s"] == [(3 + 1) * 2 + 2]  # 2-of-3 vote adds one window
    assert m["fp_events"] == 0
    x2 = np.zeros((4, 1500 * FS), np.float16)
    s2 = window_starts(x2.shape[1], g.win, 2 * FS)
    e2 = (s2 + g.win) / FS
    p2 = ((e2 > 1200) & (e2 < 1220)) | ((e2 > 1300) & (e2 < 1310))     # two events after the 15 min
    m2 = pipeline.eegformer_event_metrics((x2, [(200.0, 260.0)], 1500.0), p2, g)
    assert m2["fp_events"] == 2 and m2["detected"] == 0
    # The protocol runs end to end on the tiny dataset.
    folds = loocv_seizure_folds([(p, bool(ev)) for p, ev in _TinyDataset.RECS.items()])
    _, pre = pipeline.pretrain(["s0"], None, _TinyDataset, seed=0, threads=1, log=lambda m: None)
    s, a = pipeline.run_eegformer_check(folds, 1, None, _TinyDataset, pre, seed=0, threads=1, log=lambda m: None)
    assert s["protocol"] == "eegformer" and s["test_records"] == ["s1"] and s["train_records"] == 2
    assert s["check"][0]["seizures"] == 1 and len(a["test_fp32"]) == len(window_starts(600 * FS, g.win, 2 * FS))
    assert s["loss"] == "weighted"
    # The exploratory unweighted-loss diagnosis trains both phases with plain cross-entropy.
    sp, pre_u = pipeline.pretrain(["s0"], None, _TinyDataset, seed=0, threads=1, log=lambda m: None, loss="unweighted")
    su, au = pipeline.run_eegformer_check(folds, 1, None, _TinyDataset, pre_u, seed=0, threads=1, log=lambda m: None,
                                          loss="unweighted")
    assert sp["loss"] == su["loss"] == "unweighted"
    assert not np.array_equal(au["test_fp32"], a["test_fp32"])


def test_pretrain_pool_keeps_the_test_subjects_channel_pair():
    """SeizeIT2: pre-training pools only subjects recorded with the test subject's channel pair."""
    import types
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
    from run_patient import pretrain_pool
    pairs = {"a": ("L", "C"), "b": ("L", "C"), "c": ("R", "C"), "d": ("L", "C")}
    ds = types.SimpleNamespace(
        patient_groups=lambda root: [(p,) for p in pairs],
        montage=lambda root, p: pairs[p],
        usable_records=lambda root, p, ch: [(f"{p}1", True), (f"{p}2", False)])
    assert pretrain_pool(ds, "x", "a", "bte2", "plan") == ["b1", "d1"]
    del ds.montage  # datasets without per-subject pairs keep every other person
    assert pretrain_pool(ds, "x", "a", "bte2", "plan") == ["b1", "c1", "d1"]
