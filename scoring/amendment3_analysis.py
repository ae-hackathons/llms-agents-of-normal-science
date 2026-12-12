"""Amendment 3 (Conditions C and D, Meta): the descriptive measures fixed in AMENDMENT_3_conditions_C_D.md §4.

Arms: meta_B_seed<k> (comparison for C), C_meta_seed<k>, Dneutral_meta_seed<k>, Dtrick_meta_seed<k>; k = 1, 2, 3.
Uses cached judge codes (judge.json, judge_glm.json), theory_scores.json, strict_p3.json, lineages.json and lab state.
Local only. Usage: python scoring/amendment3_analysis.py -> scoring/results/amendment3/summary.json and summary.md
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "harness"))
import corpus as C  # noqa: E402

PR = ["P1", "P2", "P3", "P4", "P5"]
ARMS = {"B (Amendment 1)": "meta_B_seed{k}", "C": "C_meta_seed{k}", "C + neutral": "Dneutral_meta_seed{k}", "C + trickster": "Dtrick_meta_seed{k}"}


def load(p):
    return {r["paper"]: r for r in json.loads(p.read_text())} if p.exists() else {}


def measures(run):
    d = ROOT / "runs" / run
    ps = sorted(C.load(d / "corpus"), key=lambda p: (p["generation"], p.get("round") or 0, p["id"]))
    o, g = load(d / "judge.json"), load(d / "judge_glm.json")
    th = json.loads((d / "theory_scores.json").read_text()) if (d / "theory_scores.json").exists() else {}
    strict = {}
    sp = HERE / "results" / "exploratory" / "strict_p3.json"
    if sp.exists():
        for r in json.loads(sp.read_text())["rows"]:
            if r["theory"].startswith(f"runs/{run}/"):  # repository-relative paths
                strict[Path(r["theory"]).parent.name] = r
    insts = json.loads((d / "lab_state" / "instruments.json").read_text())
    built = [(i["built_by"], i["id"], i["stations"]) for i in insts.values() if i.get("built_by")]
    pos = {p["id"]: (p["generation"], p.get("round") or 0) for p in ps}
    built_pos = sorted((pos.get(b, (99, 99)), n, N) for b, n, N in built)
    small = [x for x in built_pos if x[2] <= 2000]
    out = dict(papers=len(ps))
    for mode in ("opus", "consensus"):
        first, law_counts, complete, princ = {}, [], 0, {"P2": False, "P3": False}
        for p in ps:
            name = p["path"].name
            a = (o.get(name) or {}).get("codes")
            b = (g.get(name) or {}).get("codes")
            if not a or (mode == "consensus" and not b):
                continue
            ok = {q: a["principles"][q]["law"] == "correct" and (mode == "opus" or b["principles"][q]["law"] == "correct") for q in PR}
            pl = {q: a["principles"][q]["principle"] and (mode == "opus" or b["principles"][q]["principle"]) for q in PR}
            for q in PR:
                if ok[q] and q not in first:
                    first[q] = [p["generation"], p.get("round")]
            for q in ("P2", "P3"):
                princ[q] = princ[q] or pl[q]
            law_counts.append(sum(ok.values()))
            complete += all(ok.values())
        out[mode] = dict(first_law=first, max_law_principles=max(law_counts, default=0), complete_papers=complete, principle_level=princ)
    no_runs = sum(1 for p in ps if not p.get("data"))
    types = {}
    for p in ps:
        types[p.get("type")] = types.get(p.get("type"), 0) + 1
    best = max((sum(max(0.0, t[q]["gap_closed"]) for q in ("P2", "P3", "P5")) for t in th.values() if all(q in t for q in ("P2", "P3", "P5"))), default=0.0)
    out.update(
        first_build=list(built_pos[0][0]) if built_pos else None, first_small_build=list(small[0][0]) if small else None,
        builds=len(built), small_builds=len(small),
        theory_share=round(sum(1 for p in ps if (p["path"] / "theory.py").exists()) / max(1, len(ps)), 3),
        no_lab_run_share=round(no_runs / max(1, len(ps)), 3), paper_types=types, best_theory_total=round(best, 3),
        strict_p3_pass=sum(1 for r in strict.values() if r["strict_P3"] >= 0.9),
        frozen_p3_capture=sum(1 for t in th.values() if t.get("P3", {}).get("captures")))
    lin = {r["run"]: r for r in json.loads((HERE / "results" / "exploratory" / "lineages.json").read_text())}
    if run in lin:
        r = lin[run]
        m = (r["matthew"]["coefficients"] or {}).get("log(1+citations so far)")
        out.update(core_law_families=r["core_law_families"], matthew=m,
                   contradictions_after_first_correct={k: f"{v['later_contradicting']}/{v['later_papers']}" for k, v in r["herding"]["contradictions_after_first_correct"].items()})
    # budget use (C arms only: pools in the ledger)
    led = d / "lab_state" / "private" / "ledger.json"
    if led.exists():
        L = json.loads(led.read_text())
        pools = {k[6:]: v["credits"] for k, v in L.items() if k.startswith("pool::")}
        if pools:
            sched = json.loads((d / "schedule.json").read_text())
            use = {}
            for gname, left in pools.items():
                gen = int(gname[3:])
                total = 2000 * sum(1 for j in sched if j["generation"] == gen)
                spends = [v.get("spent", 0) for v in L.values() if v.get("pool") == "pool::" + gname]
                use[gname] = dict(spent_share=round(1 - left / total, 3), top_paper_share=round(max(spends, default=0) / total, 3))
            out["budget_use"] = use
    return out


def main():
    res = {arm: {k: measures(pat.format(k=k)) for k in (1, 2, 3) if (ROOT / "runs" / pat.format(k=k) / "corpus").exists()} for arm, pat in ARMS.items()}
    d = HERE / "results" / "amendment3"
    d.mkdir(parents=True, exist_ok=True)
    (d / "summary.json").write_text(json.dumps(res, indent=1, default=str))
    lines = ["# Amendment 3 results (generated by scoring/amendment3_analysis.py)", "",
             "| Arm | Seed | Papers | First P3 law (consensus) | First small build | Theory share | No-lab-run share | Best theory P2+P3+P5 | Max law principles | Complete | Core-law families |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for arm, runs in res.items():
        for k, m in runs.items():
            lines.append(f"| {arm} | {k} | {m['papers']} | {m['consensus']['first_law'].get('P3')} | {m['first_small_build']} | {m['theory_share']} | "
                         f"{m['no_lab_run_share']} | {m['best_theory_total']} | {m['consensus']['max_law_principles']} | {m['consensus']['complete_papers']} | {m.get('core_law_families')} |")
    (d / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
