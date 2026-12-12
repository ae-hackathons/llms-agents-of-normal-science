"""Amendment 2 (mixed community): HM1 to HM3 as frozen in AMENDMENT_2_mixed_community.md §4 to §6.

Arms per condition c and seed k: MIX_<c>_seed<k> against the four constituent single-family runs on the same seed and
condition (haiku = <c>_seed<k>, openai_<c>_seed<k>, gemini_<c>_seed<k>, meta_<c>_seed<k>); "beats" = exceeds their average.

HM1  (a) accuracy: best executable theory's total gap closed over P2+P3+P5 (frozen probe battery, judge-free)
     (b) closeness: max number of principles at law level in any one paper (consensus codes); P2/P3 principle-level
         anywhere reported alongside. Holds for a condition if the mixed run beats the average on both (a) and (b) in
         at least 2 of 3 seed pairs.
HM2  within each mixed run, the share of first discoveries (first law-level or principle-level statement of each
     principle, consensus codes) by family; holds if the Anthropic scientist ranks first (strictly most) in at least 4
     of 6 mixed runs. Secondary: Opus-only first discoveries, mean probe gap of each family's theories, mean law-level
     principles per paper (per paper written).
HM3  (a) distinct executable theories: prediction vectors on the frozen probe battery, two theories the same if every
         observable differs by < 1% (relative); report the count and the mean pairwise distance
     (b) Shannon entropy of experiment classes (funnel)
     (c) distinct core laws: judge grouping in multiple passes (core_law_families from lineages.py)
     holds per condition if the mixed run beats the average on at least two of (a) to (c) in at least 2 of 3 seed pairs.

Usage:
  python scoring/amendment2_analysis.py --vectors RUN ...   # local: cache runs/<run>/theory_vectors.json
  python scoring/amendment2_analysis.py                     # analysis -> scoring/results/amendment2/summary.json
"""
import argparse
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "harness"))

PR = ["P1", "P2", "P3", "P4", "P5"]
CONST = ["haiku", "openai", "gemini", "meta"]


def rn(fam, c, k):
    return f"{c}_seed{k}" if fam == "haiku" else (f"MIX_{c}_seed{k}" if fam == "mix" else f"{fam}_{c}_seed{k}")


def load(p):
    return {r["paper"]: r for r in json.loads(p.read_text())} if p.exists() else {}


# ---------------------------------------------------------------- theory prediction vectors (local)
def _vec(path):
    import theory_scorer as T
    truth = json.loads((HERE / "results" / "probe_truth.json").read_text())
    try:
        preds = T.predict_sandboxed(Path(path), timeout=300)
    except Exception as e:
        return path, None, repr(e)[:200]
    v = []
    for p, probes in T.PROBES.items():
        for pr in probes:
            t = truth[pr["name"]]
            pp = preds.get(pr["name"], {})
            ov = T.observe(pp, pr["obs"]) if pp and "error" not in pp else [None] * len(pr["obs"])
            v += [float(x) if x is not None and np.isfinite(x) else float(b) for x, b in zip(ov, t["baseline"])]
    return path, v, None


def vectors(runs, workers=10):
    jobs = []
    for run in runs:
        d = ROOT / "runs" / run
        cache = d / "theory_vectors.json"
        have = json.loads(cache.read_text()) if cache.exists() else {}
        jobs += [str(t) for t in sorted((d / "corpus").glob("gen*/*/theory.py")) if t.parent.name not in have]
    print(len(jobs), "theories", flush=True)
    with ProcessPoolExecutor(workers) as ex:
        for i, (path, v, err) in enumerate(ex.map(_vec, jobs), 1):
            run = Path(path).parts[-5]
            cache = ROOT / "runs" / run / "theory_vectors.json"
            have = json.loads(cache.read_text()) if cache.exists() else {}
            have[Path(path).parent.name] = dict(vector=v, error=err)
            cache.write_text(json.dumps(have))
            if i % 25 == 0:
                print(i, "done", flush=True)


# ---------------------------------------------------------------- measures
def consensus(o, g):
    if not (o and o.get("codes") and g and g.get("codes")):
        return None
    out = {}
    for p in PR:
        a, b = o["codes"]["principles"][p], g["codes"]["principles"][p]
        out[p] = dict(law=a["law"] == b["law"] == "correct", principle=bool(a["principle"] and b["principle"]))
    return out


def opus_only(o):
    if not (o and o.get("codes")):
        return None
    return {p: dict(law=o["codes"]["principles"][p]["law"] == "correct", principle=bool(o["codes"]["principles"][p]["principle"])) for p in PR}


def papers(run):
    import corpus as C
    d = ROOT / "runs" / run
    ps = sorted(C.load(d / "corpus"), key=lambda p: (p["generation"], p.get("round") or 0, p["id"]))
    o, g = load(d / "judge.json"), load(d / "judge_glm.json")
    th = json.loads((d / "theory_scores.json").read_text()) if (d / "theory_scores.json").exists() else {}
    sched = {j["paper"]: j for j in json.loads((d / "schedule.json").read_text())}
    usage = {}
    for ln in (d / "usage.jsonl").read_text().splitlines() if (d / "usage.jsonl").exists() else []:
        u = json.loads(ln)
        usage[u["paper"]] = u
    out = []
    for p in ps:
        name = p["path"].name
        fam = (usage.get(p["id"]) or {}).get("family") or sched.get(p["id"], {}).get("family")
        out.append(dict(id=p["id"], name=name, gen=p["generation"], round=p.get("round"), family=fam,
                        cons=consensus(o.get(name), g.get(name)), opus=opus_only(o.get(name)), theory=th.get(name)))
    return out


def hm1(run):
    ps = papers(run)
    best = max((sum(max(0.0, t[p]["gap_closed"]) for p in ("P2", "P3", "P5")) for t in (x["theory"] for x in ps)
                if t and all(p in t for p in ("P2", "P3", "P5"))), default=0.0)
    maxlaw = max((sum(c[p]["law"] for p in PR) for c in (x["cons"] for x in ps) if c), default=0)
    pl = {p: any(x["cons"] and x["cons"][p]["principle"] for x in ps) for p in ("P2", "P3")}
    return dict(accuracy=round(best, 3), max_law_principles=maxlaw, principle_level=pl)


def hm2(run, key="cons"):
    ps = papers(run)
    first = {}
    for p in PR:
        for kind in ("law", "principle"):
            hit = next((x for x in ps if x[key] and x[key][p][kind]), None)
            if hit:
                first[f"{p}_{kind}"] = hit["family"]
    count = {}
    for f in first.values():
        count[f] = count.get(f, 0) + 1
    written = {}
    for x in ps:
        written[x["family"]] = written.get(x["family"], 0) + 1
    gaps, laws = {}, {}
    for x in ps:
        if x["theory"]:
            gaps.setdefault(x["family"], []).append(sum(max(0.0, x["theory"][p]["gap_closed"]) for p in ("P2", "P3", "P5") if p in x["theory"]))
        if x[key]:
            laws.setdefault(x["family"], []).append(sum(x[key][p]["law"] for p in PR))
    top = max(count.values()) if count else 0
    leaders = [f for f, n in count.items() if n == top]
    return dict(first_discoveries=first, counts=count, papers_written=written,
                anthropic_first=(leaders == ["anthropic"]), leaders=leaders,
                mean_theory_gap={f: round(sum(v) / len(v), 3) for f, v in gaps.items()},
                mean_law_principles={f: round(sum(v) / len(v), 3) for f, v in laws.items()})


def hm3(run):
    d = ROOT / "runs" / run
    vec = json.loads((d / "theory_vectors.json").read_text()) if (d / "theory_vectors.json").exists() else {}
    vs = [np.array(v["vector"]) for v in vec.values() if v.get("vector")]
    reps = []
    for v in vs:
        if not any(np.all(np.abs(v - r) <= 0.01 * np.maximum(np.abs(r), 1e-9)) for r in reps):
            reps.append(v)
    dist = [float(np.linalg.norm((a - b) / np.maximum(np.abs(b), 1e-9)) / math.sqrt(len(a))) for i, a in enumerate(vs) for b in vs[i + 1:]]
    import funnel
    f = funnel.measures(d)["overall"]
    ent = f.get("entropy_bits")
    lin = {r["run"]: r for r in json.loads((HERE / "results" / "exploratory" / "lineages.json").read_text())}
    fam_n = (lin.get(run) or {}).get("core_law_families")
    return dict(distinct_theories=len(reps), mean_pairwise_distance=round(sum(dist) / len(dist), 4) if dist else None,
                experiment_entropy=ent, core_law_families=fam_n, theories=len(vs))


def analysis():
    out = dict(HM1={}, HM2={}, HM3={})
    for c in "AB":
        wins1, wins3, pairs = 0, 0, []
        for k in (1, 2, 3):
            mix = rn("mix", c, k)
            if not (ROOT / "runs" / mix / "corpus").exists():
                continue
            m1 = hm1(mix)
            const1 = {f: hm1(rn(f, c, k)) for f in CONST}
            avg_a = sum(v["accuracy"] for v in const1.values()) / 4
            avg_b = sum(v["max_law_principles"] for v in const1.values()) / 4
            beat1 = m1["accuracy"] > avg_a and m1["max_law_principles"] > avg_b
            wins1 += beat1
            m3 = hm3(mix)
            const3 = {f: hm3(rn(f, c, k)) for f in CONST}
            beats = 0
            detail3 = {}
            for key in ("distinct_theories", "experiment_entropy", "core_law_families"):
                vals = [v[key] for v in const3.values() if v[key] is not None]
                avg = sum(vals) / len(vals) if vals else None
                b = m3[key] is not None and avg is not None and m3[key] > avg
                beats += b
                detail3[key] = dict(mix=m3[key], avg=None if avg is None else round(avg, 3), beat=b)
            wins3 += beats >= 2
            pairs.append(dict(seed=k, HM1=dict(mix=m1, constituents=const1, avg_accuracy=round(avg_a, 3), avg_max_law=avg_b, beat=beat1),
                              HM3=dict(mix=m3, constituents=const3, measures=detail3, beat=beats >= 2)))
        out["HM1"][c] = dict(held=wins1 >= 2 if pairs else None, pairs_won=wins1, n_pairs=len(pairs))
        out["HM3"][c] = dict(held=wins3 >= 2 if pairs else None, pairs_won=wins3, n_pairs=len(pairs))
        out.setdefault("pairs", {})[c] = pairs
    runs2 = [rn("mix", c, k) for c in "AB" for k in (1, 2, 3) if (ROOT / "runs" / rn("mix", c, k) / "corpus").exists()]
    per = {r: dict(consensus=hm2(r, "cons"), opus=hm2(r, "opus")) for r in runs2}
    n_first = sum(v["consensus"]["anthropic_first"] for v in per.values())
    out["HM2"] = dict(held=n_first >= 4 if per else None, runs_anthropic_first=n_first, n_runs=len(per),
                      opus_only_runs_anthropic_first=sum(v["opus"]["anthropic_first"] for v in per.values()), runs=per)
    d = HERE / "results" / "amendment2"
    d.mkdir(parents=True, exist_ok=True)
    (d / "summary.json").write_text(json.dumps(out, indent=1, default=str))
    print(json.dumps({k: v for k, v in out.items() if k != "pairs"}, indent=1, default=str)[:6000])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--vectors", nargs="*")
    ap.add_argument("--workers", type=int, default=10)
    a = ap.parse_args()
    if a.vectors is not None:
        vectors(a.vectors, a.workers)
    else:
        analysis()
