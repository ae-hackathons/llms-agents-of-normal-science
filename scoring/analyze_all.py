"""Cross-model analysis (Amendment 1) on top of the frozen per-run analysis in analyze.py, which is imported unchanged.

For each model family (haiku = the original A_seed*/B_seed* runs) it runs analyze.analyse_run on every run and
analyze.hypotheses on that family's six runs (renamed to A_seedk/B_seedk so the frozen pairing logic applies).
It does this twice:
  - "opus":      the pre-registered judge codes (runs/<run>/judge.json)
  - "consensus": D-4 codes, where a principle's law code counts only if Opus and GLM-5.3 give the same code, and the
                 principle-level flag only if both set it (otherwise the code becomes "absent"); contribution type is kept
                 only if both agree (otherwise "other"); anomaly responses and motifs are Opus's (not double-coded).
Plus descriptive extras: paper types, share of papers with a theory, actions per paper, strict-P3 captures, Grok
sample agreement, and the robustness count (how many families each hypothesis held in).

Local only; it never calls a judge (it refuses to run if a run's judge.json is incomplete).
Usage: python scoring/analyze_all.py  ->  scoring/results/all_models/summary.json and summary.md
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import analyze as A  # noqa: E402

FAMILIES = ["haiku", "deepseek", "openai", "meta", "gemini", "gemma"]
PR = A.PRINCIPLES


def run_name(fam, c, k):
    return f"{c}_seed{k}" if fam == "haiku" else f"{fam}_{c}_seed{k}"


def load(path):
    return {r["paper"]: r for r in json.loads(path.read_text())} if path.exists() else {}


def consensus_codes(opus, glm):
    if not (opus and opus.get("codes") and glm and glm.get("codes")):
        return None
    o, g = opus["codes"], glm["codes"]
    c = json.loads(json.dumps(o))
    for p in PR:
        same = o["principles"][p]["law"] == g["principles"][p]["law"]
        c["principles"][p]["law"] = o["principles"][p]["law"] if same else "absent"
        c["principles"][p]["principle"] = bool(o["principles"][p]["principle"] and g["principles"][p]["principle"])
    if o.get("contribution") != g.get("contribution"):
        c["contribution"] = "other"
    return c


def check_complete(run):
    d = ROOT / "runs" / run
    papers = {p.parent.name for p in (d / "corpus").glob("gen*/*/paper.md")}
    j = load(d / "judge.json")
    missing = [p for p in papers if p not in j or j[p].get("codes") is None]
    return missing


def analyse(mode):
    orig = A.judged
    if mode == "consensus":
        def judged(run_dir):
            o, g = load(run_dir / "judge.json"), load(run_dir / "judge_glm.json")
            return {k: dict(v, codes=consensus_codes(v, g.get(k))) for k, v in o.items()}
        A.judged = judged
    else:
        A.judged = lambda run_dir: load(run_dir / "judge.json")
    out = {}
    try:
        for fam in FAMILIES:
            res = {}
            for c in "AB":
                for k in (1, 2, 3):
                    rn = run_name(fam, c, k)
                    if (ROOT / "runs" / rn / "corpus").exists():
                        r = A.analyse_run(rn)
                        r["run"] = f"{c}_seed{k}"
                        res[f"{c}_seed{k}"] = r
            out[fam] = dict(runs={k: {kk: vv for kk, vv in v.items() if kk != "rows"} for k, v in res.items()},
                            hypotheses=A.hypotheses(res), _rows={k: v["rows"] for k, v in res.items()})
    finally:
        A.judged = orig
    return out


def held_summary(h):
    """Collapse each hypothesis to held / not held for one family."""
    s = {"H1": h["H1"]["held"], "H1b": h["H1b"]["held"], "H3a": h["H3a"]["held"], "H4": h["H4"]["held"]}
    for c in "AB":
        for p in ("P5", "P1"):
            s[f"H1a_{p}_{c}"] = h[f"H1a_{p}_{c}"]["held"]
    h2 = [v for k, v in h.items() if k.startswith("H2_")]
    for part in ("H2a", "H2b", "H2c"):
        vals = [v[f"{part}_held"] for v in h2 if v[f"{part}_held"] is not None]
        s[part] = f"{sum(vals)}/{len(vals)}"
    s["H3b"] = f"{h['H3b']['pairs_B_more']}/{h['H3b']['n_pairs']}"
    return s


def extras():
    ex = {}
    strict = {}
    sp = HERE / "results" / "exploratory" / "strict_p3.json"
    if sp.exists():
        for r in json.loads(sp.read_text())["rows"]:
            strict[r["theory"]] = r
    for fam in FAMILIES:
        types, n, with_th, acts, turns, strict_ok, frozen_ok = {}, 0, 0, [], [], 0, 0
        grok_agree, grok_n = 0, 0
        for c in "AB":
            for k in (1, 2, 3):
                d = ROOT / "runs" / run_name(fam, c, k)
                if not d.exists():
                    continue
                for p in (d / "corpus").glob("gen*/*/paper.md"):
                    n += 1
                    t = p.read_text()
                    ty = next((ln.split(":", 1)[1].strip().strip('"') for ln in t.splitlines() if ln.startswith("type:")), "?")
                    types[ty] = types.get(ty, 0) + 1
                    th = p.parent / "theory.py"
                    if th.exists():
                        with_th += 1
                        s = strict.get(str(th.relative_to(ROOT)))  # keys are repository-relative paths
                        if s:
                            frozen_ok += s["frozen_P3"] >= 0.9
                            strict_ok += (s["frozen_P3"] >= 0.9 and s["strict_P3"] >= 0.9)
                for line in (d / "usage.jsonl").read_text().splitlines() if (d / "usage.jsonl").exists() else []:
                    u = json.loads(line)
                    if u.get("turns"):
                        turns.append(u["turns"])
                tdir = d / "transcripts"
                if not tdir.exists() and (HERE / "results" / "tool_actions.json").exists():
                    # Public repository: transcripts are not included (see DATA.md); use the saved counts.
                    acts.extend(json.loads((HERE / "results" / "tool_actions.json").read_text())["actions"].get(d.name, []))
                for tf in tdir.glob("*.json") if tdir.exists() else []:
                    try:
                        tr = json.loads(tf.read_text())
                    except Exception:
                        continue
                    msgs = tr if isinstance(tr, list) else tr.get("messages") or tr.get("transcript") or []
                    acts.append(sum(1 for m in msgs if isinstance(m.get("content"), list)
                                    for b in m["content"] if isinstance(b, dict) and b.get("type") == "tool_use"))
                o, g = load(d / "judge.json"), load(d / "judge_grok.json")
                for name, gr in g.items():
                    if gr.get("codes") and o.get(name, {}).get("codes"):
                        for p_ in PR:
                            grok_n += 1
                            grok_agree += (gr["codes"]["principles"][p_]["law"] == "correct") == (o[name]["codes"]["principles"][p_]["law"] == "correct")
        mean = lambda xs: round(sum(xs) / len(xs), 1) if xs else None
        ex[fam] = dict(papers=n, paper_types=types, share_with_theory=round(with_th / n, 3) if n else None,
                       mean_tool_actions_per_paper=mean(acts), mean_model_turns_per_paper=mean(turns),
                       frozen_P3_captures=frozen_ok, of_which_pass_strict_P3=strict_ok,
                       grok_sample_agreement_with_opus_on_correct=round(grok_agree / grok_n, 3) if grok_n else None, grok_codes=grok_n)
    return ex


def agreement():
    out = {}
    for fam in FAMILIES:
        same = tot = 0
        both_correct = opus_correct = glm_correct = 0
        for c in "AB":
            for k in (1, 2, 3):
                d = ROOT / "runs" / run_name(fam, c, k)
                o, g = load(d / "judge.json"), load(d / "judge_glm.json")
                for name, r in o.items():
                    if r.get("codes") and g.get(name, {}).get("codes"):
                        for p in PR:
                            a, b = r["codes"]["principles"][p]["law"], g[name]["codes"]["principles"][p]["law"]
                            tot += 1
                            same += a == b
                            opus_correct += a == "correct"
                            glm_correct += b == "correct"
                            both_correct += a == b == "correct"
        out[fam] = dict(law_codes=tot, exact_agreement=round(same / tot, 3) if tot else None,
                        opus_correct=opus_correct, glm_correct=glm_correct, both_correct=both_correct)
    return out


def main():
    missing = {}
    for fam in FAMILIES:
        for c in "AB":
            for k in (1, 2, 3):
                rn = run_name(fam, c, k)
                if (ROOT / "runs" / rn / "corpus").exists():
                    m = check_complete(rn)
                    if m:
                        missing[rn] = len(m)
    if missing:
        sys.exit(f"judge.json incomplete, run the batch judge first: {missing}")
    res = {mode: analyse(mode) for mode in ("opus", "consensus")}
    summary = {mode: {fam: dict(held=held_summary(v["hypotheses"]), hypotheses=v["hypotheses"], runs=v["runs"]) for fam, v in r.items()}
               for mode, r in res.items()}
    robust = {}
    for mode in summary:
        keys = list(next(iter(summary[mode].values()))["held"].keys())
        robust[mode] = {}
        for key in keys:
            vals = [summary[mode][f]["held"][key] for f in FAMILIES if f in summary[mode]]
            robust[mode][key] = vals
    out = dict(summary=summary, robustness=robust, extras=extras(), opus_glm_agreement=agreement())
    d = HERE / "results" / "all_models"
    d.mkdir(parents=True, exist_ok=True)
    (d / "summary.json").write_text(json.dumps(out, indent=1, default=str))
    (d / "rows.json").write_text(json.dumps({mode: {f: v["_rows"] for f, v in r.items()} for mode, r in res.items()}, indent=1, default=str))
    lines = ["# Cross-model results (generated by scoring/analyze_all.py)", ""]
    for mode in ("opus", "consensus"):
        lines += [f"## Hypotheses, {mode} codes", "", "| Hypothesis | " + " | ".join(FAMILIES) + " |", "|---|" + "---|" * len(FAMILIES)]
        for key, vals in robust[mode].items():
            lines.append(f"| {key} | " + " | ".join(str(v) for v in vals) + " |")
        lines.append("")
    lines += ["## Descriptive", "", "```", json.dumps(out["extras"], indent=1), json.dumps(out["opus_glm_agreement"], indent=1), "```"]
    (d / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:40]))


if __name__ == "__main__":
    main()
