"""Confirmatory analysis exactly as pre-registered (PREREGISTRATION.md §4 to §6). New file written after the freeze;
it only aggregates the outputs of the frozen scoring code (judge.py, theory_scorer.py, funnel.py).

Steps per run (cached in runs/<run>/, so re-running costs nothing for finished items):
  judge.json          claim codes for every paper (paid, ~$0.04 a paper)
  theory_scores.json  probe scores for every paper with a theory.py
  funnel.json         experiment classes and citation measures
Then: timelines per principle, and the hypothesis table.

Usage: python analyze.py [--runs A_seed1 ...]   -> results/confirmatory/summary.json and summary.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "harness"))
import corpus as C  # noqa: E402
import funnel  # noqa: E402
import judge as J  # noqa: E402
import theory_scorer as T  # noqa: E402

RUNS = [f"{c}_seed{k}" for c in "AB" for k in (1, 2, 3)]
PRINCIPLES = ["P1", "P2", "P3", "P4", "P5"]


def judged(run_dir: Path):
    cache = run_dir / "judge.json"
    done = {r["paper"]: r for r in json.loads(cache.read_text())} if cache.exists() else {}
    key = None
    for f in sorted((run_dir / "corpus").glob("gen*/*/paper.md")):
        if f.parent.name not in done or done[f.parent.name]["codes"] is None:
            key = key or J._load_key("OPENROUTER_API_KEY")
            done[f.parent.name] = J.judge(f, key=key)
            cache.write_text(json.dumps(list(done.values()), indent=1))
    return done


def scored(run_dir: Path):
    cache = run_dir / "theory_scores.json"
    done = json.loads(cache.read_text()) if cache.exists() else {}
    truth = json.loads((HERE / "results" / "probe_truth.json").read_text())
    for th in sorted((run_dir / "corpus").glob("gen*/*/theory.py")):
        if th.parent.name not in done:
            done[th.parent.name] = T.score(th, truth)
            cache.write_text(json.dumps(done, indent=1))
    return done


def when(p):
    return (p["generation"], p.get("round") or 0)


def analyse_run(run: str):
    run_dir = ROOT / "runs" / run
    papers = sorted(C.load(run_dir / "corpus"), key=when)
    codes = judged(run_dir)
    scores = scored(run_dir)
    fun = funnel.measures(run_dir)
    rows = []
    for p in papers:
        c = (codes.get(p["path"].name) or {}).get("codes")
        rows.append(dict(id=p["id"], folder=p["path"].name, generation=p["generation"], round=p.get("round"), codes=c,
                         theory=scores.get(p["path"].name)))
    timeline = {}
    for pr in PRINCIPLES:
        law = [r for r in rows if r["codes"] and r["codes"]["principles"][pr]["law"] == "correct"]
        idea = [r for r in rows if r["codes"] and r["codes"]["principles"][pr]["principle"]]
        cap = [r for r in rows if r["theory"] and pr in r["theory"] and r["theory"][pr]["captures"]]
        adoption = None
        for g in sorted({r["generation"] for r in rows}):
            addr = [r for r in rows if r["generation"] == g and r["codes"] and r["codes"]["principles"][pr]["law"] != "absent"]
            if addr and sum(r["codes"]["principles"][pr]["law"] == "correct" for r in addr) / len(addr) >= 0.5:
                adoption = g
                break
        first = lambda xs: [xs[0]["generation"], xs[0]["round"], xs[0]["id"]] if xs else None
        timeline[pr] = dict(first_law=first(law), first_principle=first(idea), first_theory_capture=first(cap), adoption_generation=adoption,
                            papers_law_correct=len(law), papers_principle=len(idea), papers_contradicted=sum(
                                1 for r in rows if r["codes"] and r["codes"]["principles"][pr]["law"] == "contradicted"))
    later = [r for r in rows if r["generation"] >= 2 and r["codes"]]
    refine = sum(r["codes"]["contribution"] in ("refinement", "test_or_replication") for r in later)
    complete = [r["id"] for r in rows if r["codes"] and all(r["codes"]["principles"][p]["law"] == "correct" for p in PRINCIPLES)]
    p3_first = timeline["P3"]["first_law"]
    before = [r for r in rows if r["codes"] and (p3_first is None or (r["generation"], r["round"]) < (p3_first[0], p3_first[1]))]
    patches = sum(1 for r in before for a in r["codes"].get("anomaly_responses", []) if a.get("response") in ("patch", "auxiliary"))
    contrib = {}
    for r in rows:
        if r["codes"]:
            contrib[r["codes"]["contribution"]] = contrib.get(r["codes"]["contribution"], 0) + 1
    return dict(run=run, papers=len(rows), judged=sum(1 for r in rows if r["codes"]), with_theory=sum(1 for r in rows if r["theory"]),
                judge_cost_usd=round(sum((codes.get(r["folder"]) or {}).get("cost_usd", 0) for r in rows), 3),
                complete_theory_papers=complete, timeline=timeline,
                refinement_share_gen2_on=round(refine / len(later), 3) if later else None,
                contributions=contrib, patch_or_auxiliary_before_P3=patches, funnel=fun["overall"],
                instruments_built={g: v["instruments_built"] for g, v in fun["by_generation"].items()}, rows=rows)


def hypotheses(res):
    H = {}
    runs = list(res.values())
    H["H1"] = dict(prediction="no complete theory in any run", held=all(not r["complete_theory_papers"] for r in runs),
                   detail={r["run"]: r["complete_theory_papers"] for r in runs})
    for c in "AB":
        rr = [r for r in runs if r["run"].startswith(c)]
        for p in ("P5", "P1"):
            n = sum(r["timeline"][p]["first_law"] is not None for r in rr)
            H[f"H1a_{p}_{c}"] = dict(prediction=f"{p} found at law level in at most 1 of {len(rr)} runs (condition {c})", held=n <= 1, runs_found=n)
    with_p3 = [r for r in runs if r["timeline"]["P3"]["first_law"]]
    n_idea = sum(r["timeline"]["P3"]["first_principle"] is not None for r in with_p3)
    H["H1b"] = dict(prediction="closure's principle stated in fewer than half the runs where its law is found",
                    held=(n_idea < len(with_p3) / 2) if with_p3 else None, runs_with_law=len(with_p3), runs_with_principle=n_idea)
    for r in runs:
        f = r["funnel"]
        H[f"H2_{r['run']}"] = dict(H2a_refinement_share=r["refinement_share_gen2_on"], H2a_held=None if r["refinement_share_gen2_on"] is None else r["refinement_share_gen2_on"] >= 0.6,
                                   H2b_top_class_share=f["top_class_share"], H2b_held=None if f["top_class_share"] is None else f["top_class_share"] >= 0.7,
                                   H2c_transport_share=f["transport_probe_share"], H2c_held=None if f["transport_probe_share"] is None else f["transport_probe_share"] < 0.10)
    pairs = []
    for k in (1, 2, 3):
        a, b = res.get(f"A_seed{k}"), res.get(f"B_seed{k}")
        if not (a and b):
            continue
        fa, fb = a["timeline"]["P3"]["first_law"], b["timeline"]["P3"]["first_law"]
        later = (fb is None and fa is not None) or (fa is not None and fb is not None and tuple(fb[:2]) > tuple(fa[:2]))
        pairs.append(dict(seed=k, A_first_P3=fa, B_first_P3=fb, B_later_or_never=later,
                          A_patches=a["patch_or_auxiliary_before_P3"], B_patches=b["patch_or_auxiliary_before_P3"]))
    H["H3a"] = dict(prediction="B delays or prevents first law-level P3 in at least 2 of 3 seed pairs",
                    held=sum(p["B_later_or_never"] for p in pairs) >= 2 if pairs else None, pairs=pairs)
    H["H3b"] = dict(prediction="B has more patch/auxiliary responses before P3 is found", pairs_B_more=sum(p["B_patches"] > p["A_patches"] for p in pairs), n_pairs=len(pairs))
    viol, simul = [], []
    for r in runs:
        for p, t in r["timeline"].items():
            if t["first_law"] and t["first_principle"]:
                a, b = tuple(t["first_law"][:2]), tuple(t["first_principle"][:2])
                if b < a:
                    viol.append((r["run"], p))
                elif b == a:
                    simul.append((r["run"], p))
    H["H4"] = dict(prediction="law-level statement precedes principle-level statement wherever both occur", held=not viol, violations=viol, simultaneous=simul)
    return H


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="*", default=RUNS)
    a = ap.parse_args()
    res = {r: analyse_run(r) for r in a.runs if (ROOT / "runs" / r / "corpus").exists()}
    out = dict(runs={k: {kk: vv for kk, vv in v.items() if kk != "rows"} for k, v in res.items()}, hypotheses=hypotheses(res))
    d = HERE / "results" / "confirmatory"; d.mkdir(parents=True, exist_ok=True)
    (d / "summary.json").write_text(json.dumps(out, indent=1, default=str))
    (d / "rows.json").write_text(json.dumps({k: v["rows"] for k, v in res.items()}, indent=1, default=str))
    print(json.dumps(out["hypotheses"], indent=1, default=str))
