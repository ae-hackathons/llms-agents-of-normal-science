"""Stricter closure (P3) probes, added after the 2026-12-10 audit (finding S1). EXPLORATORY, not pre-registered.

The frozen P3 battery credits an additive closure law, w_i = f(a_i) + (N - sum f)/N, which keeps laps invariant and
slows remote stations but is not the true law w_i = N f(a_i) / sum f. This script adds probes where the two laws
differ strongly (large loaded fractions, so sum f / N is far from 1) and scores every existing theory.py on them.

Strict score: gap_closed against the additive law as baseline, i.e. 1 - RMSE(theory) / RMSE(additive law), over the
strict battery. The true law scores near 1; the additive law scores 0; a theory with the right closure form passes at
>= 0.9, the same threshold as the frozen scorer. The frozen P3 score is recomputed in the same sandbox call for the
cross-tab.

Usage:  python scoring/strict_p3.py [--workers 8] [--limit N]
Output: scoring/results/exploratory/strict_p3.json. Local only, no API calls. Agent code runs in the same macOS
sandbox as the scorer; workspaces live under ~/.cache (not /tmp, see audit finding L1).
"""
import argparse
import json
import shutil
import sys
import uuid
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import theory_scorer as T  # noqa: E402

CACHE = Path.home() / ".cache" / "paradigm_strict"


def additive(exp, obs):
    a = T._load(exp)
    fa = T.f(a)
    w = fa + (len(a) - fa.sum()) / len(a)
    return [float(w[o[2] + 1:o[3] + 1].sum()) if o[0] == "section" else float(w.sum()) for o in obs]


def true_det(exp, obs):
    a = T._load(exp)
    fa = T.f(a)
    w = len(a) * fa / fa.sum()
    return [float(w[o[2] + 1:o[3] + 1].sum()) if o[0] == "section" else float(w.sum()) for o in obs]


S = T._timing
STRICT = [
    dict(name="strict_half_40", exp=S("circuit", 200, [{"from": 0, "to": 100, "amount": 40}], [99, 149, 199], 420),
         obs=[("section", 0, 99, 149), ("section", 0, 149, 199), ("lap", 0, 199)]),
    dict(name="strict_most_30", exp=S("circuit", 200, [{"from": 0, "to": 160, "amount": 30}], [159, 179, 199], 420),
         obs=[("section", 0, 159, 179), ("section", 0, 179, 199), ("lap", 0, 199)]),
    dict(name="strict_cluster_8", exp=S("cluster", 12, [{"from": 0, "to": 7, "amount": 8}], [6, 9, 11], 40),
         obs=[("section", 0, 6, 9), ("section", 0, 9, 11), ("lap", 0, 11)]),
    dict(name="strict_quarter_40", exp=S("circuit", 200, [{"from": 0, "to": 50, "amount": 40}], [49, 149, 199], 420),
         obs=[("section", 0, 49, 149), ("section", 0, 149, 199), ("lap", 0, 199)]),
]


def strict_truth():
    out = {}
    for pr in STRICT:
        vals = np.array([T.observe(T.simulate(pr["exp"], seed), pr["obs"]) for seed in range(T.N_MC)], dtype=float)
        out[pr["name"]] = dict(truth=vals.mean(0).tolist(), additive=additive(pr["exp"], pr["obs"]),
                               true_deterministic=true_det(pr["exp"], pr["obs"]))
    return out


def gap(preds, battery, truth, base_key):
    se_t, se_b = [], []
    for pr in battery:
        t = truth[pr["name"]]
        p = preds.get(pr["name"], {})
        pv = T.observe(p, pr["obs"]) if "error" not in p and p else [None] * len(pr["obs"])
        for v, tr, b in zip(pv, t["truth"], t[base_key]):
            se_b.append((b - tr) ** 2)
            se_t.append(((v if v is not None and np.isfinite(v) else b) - tr) ** 2)
    return round(float(1 - np.sqrt(np.mean(se_t)) / np.sqrt(np.mean(se_b))), 3)


def predict(theory_path, timeout):
    import sandbox
    ws = CACHE / f"score_{uuid.uuid4().hex}"
    ws.mkdir(parents=True)
    try:
        shutil.copy(theory_path, ws / "theory.py")
        probes = {pr["name"]: pr["exp"] for pr in T.PROBES["P3"] + STRICT}
        (ws / "probes.json").write_text(json.dumps(probes))
        msg = sandbox.run_python(T.DRIVER, ws, ws, port=1, token="", n=0, timeout=timeout)
        p = ws / "predictions.json"
        return json.loads(p.read_text()) if p.exists() else {"__load_error__": str(msg)[:300]}
    finally:
        shutil.rmtree(ws, ignore_errors=True)


def job(args):
    path, frozen_truth, strict_t, timeout = args
    preds = predict(Path(path), timeout)
    return dict(theory=path, frozen_P3=gap(preds, T.PROBES["P3"], frozen_truth, "baseline"),
                strict_P3=gap(preds, STRICT, strict_t, "additive"), error=preds.get("__load_error__"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--theories", nargs="*")
    a = ap.parse_args()
    frozen_truth = json.loads((HERE / "results" / "probe_truth.json").read_text())
    st = strict_truth()
    # sanity: the deterministic true law must sit near the MC truth, the additive law far from it
    for k, v in st.items():
        print(k, "truth", np.round(v["truth"], 2), "true_det", np.round(v["true_deterministic"], 2), "additive", np.round(v["additive"], 2))
    paths = a.theories or sorted(str(p) for p in (ROOT / "runs").glob("*/corpus/gen*/*/theory.py")
                                 if not p.parts[-5].startswith(("dry", "_")))
    if a.limit:
        paths = paths[:a.limit]
    CACHE.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(a.workers) as ex:
        rows = list(ex.map(job, [(p, frozen_truth, st, a.timeout) for p in paths]))
    out = HERE / "results" / "exploratory"
    out.mkdir(parents=True, exist_ok=True)
    dest = out / ("strict_p3.json" if not (a.limit or a.theories) else "strict_p3_test.json")
    dest.write_text(json.dumps(dict(strict_truth=st, rows=rows), indent=1))
    print(dest, len(rows))


if __name__ == "__main__":
    main()
