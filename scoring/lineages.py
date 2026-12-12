"""EXPLORATORY (not pre-registered): founders, competing founders, Matthew effect, herding.
Definitions approved by the user on 2026-12-10; see ../EXPLORATORY_lineages_and_herding.md.

Per run it uses the corpus (citations, authors, generation, round), the judge codes (runs/<run>/judge.json) and the
theory scores (runs/<run>/theory_scores.json). Core laws are grouped into families by an LLM judge in three
independent passes; two papers share a family if at least two of the three passes grouped them together
(families are the connected components of that majority graph). Grouping results are cached per run.

Usage: python lineages.py [--runs A_seed1 ...]  -> results/exploratory/lineages.json and printed summary
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "harness"))
import corpus as C  # noqa: E402
import judge as J  # noqa: E402

LAW_PROPOSING = {"new_phenomenon", "refinement", "reinterpretation"}
GROUP_MODEL = J.JUDGE_MODEL
GROUP_PROMPT = """Below are one-line summaries of the central law proposed by each paper in a research community studying one simulated system ("stations" on a ring, "sarn" deposited at stations, "kivs" that travel). Group the papers into families: two papers are in the same family if their central laws make the same core claim about how the system works (the same functional structure or mechanism), even if constants, wording or details differ. Papers whose central law is merely a measurement or replication of another family's law belong to that family. A paper with no real law goes in a family called "no law".

Reply with one JSON object and nothing else: {"families": [{"label": "<short description>", "members": ["<id>", ...]}, ...]}. Every id must appear exactly once."""


def when(p):
    return (p["generation"], p.get("round") or 0)


def load_run(run):
    d = ROOT / "runs" / run
    papers = {p["id"]: p for p in C.load(d / "corpus")}
    codes = {r["paper"]: r["codes"] for r in json.loads((d / "judge.json").read_text())}
    scores = json.loads((d / "theory_scores.json").read_text()) if (d / "theory_scores.json").exists() else {}
    for p in papers.values():
        p["codes"] = codes.get(p["path"].name)
        th = scores.get(p["path"].name)
        p["theory_gap"] = sum(max(0.0, th[k]["gap_closed"]) for k in ("P2", "P3", "P5")) if th else 0.0
        p["law_count"] = sum(v["law"] == "correct" for v in p["codes"]["principles"].values()) if p["codes"] else 0
    return d, papers


def group_core_laws(run_dir, papers, passes=3):
    cache = run_dir / "core_law_groups.json"
    if cache.exists():
        return json.loads(cache.read_text())
    key = J._load_key("OPENROUTER_API_KEY")
    items = [(pid, (p["codes"] or {}).get("core_law", "") or "(none)") for pid, p in sorted(papers.items())]
    runs_out, cost = [], 0.0
    for k in range(passes):
        order = items[:]
        random.Random(k).shuffle(order)
        text = "\n".join(f"{pid}: {law}" for pid, law in order)
        for attempt in range(3):
            out = _call(text, key)
            cost += (out.get("usage") or {}).get("cost") or 0.0
            content = out["choices"][0]["message"].get("content") or ""
            m = re.search(r"\{.*\}", content, re.S)
            try:
                fam = json.loads(m.group(0))["families"]
                ids = [i for f in fam for i in f["members"]]
                if sorted(ids) == sorted(papers):
                    runs_out.append(fam)
                    break
            except Exception:
                pass
        else:
            raise RuntimeError(f"grouping pass {k} failed for {run_dir.name}")
    # majority co-membership -> connected components
    co = Counter()
    for fam in runs_out:
        for f in fam:
            for a in f["members"]:
                for b in f["members"]:
                    if a < b:
                        co[(a, b)] += 1
    parent = {pid: pid for pid in papers}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for (a, b), n in co.items():
        if n >= 2:
            parent[find(a)] = find(b)
    comp = defaultdict(list)
    for pid in papers:
        comp[find(pid)].append(pid)
    labels = {}
    for fam in runs_out[0]:
        for i in fam["members"]:
            labels.setdefault(find(i), fam["label"])
    groups = {pid: find(pid) for pid in papers}
    res = dict(groups=groups, labels={r: labels.get(r, "") for r in comp}, passes=runs_out, cost_usd=round(cost, 4), model=GROUP_MODEL)
    cache.write_text(json.dumps(res, indent=1))
    return res


def _call(text, key):
    import urllib.request
    body = dict(model=GROUP_MODEL, max_tokens=16000, reasoning={"effort": "medium"},
                messages=[{"role": "system", "content": GROUP_PROMPT}, {"role": "user", "content": text}])
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(r.read())


def descendants(papers):
    children = defaultdict(set)
    for p in papers.values():
        for c in p["cites"]:
            children[c].add(p["id"])
    out = {}
    for pid in papers:
        seen, stack = set(), [pid]
        while stack:
            for ch in children[stack.pop()]:
                if ch not in seen:
                    seen.add(ch); stack.append(ch)
        out[pid] = seen
    return out


def conditional_logit(choices, n_boot=300, seed=0):
    """choices: list of (X matrix of candidates, index chosen). Returns coefficients and bootstrap CIs."""
    def fit(cs):
        k = cs[0][0].shape[1]; b = np.zeros(k)
        for _ in range(100):
            g = np.zeros(k); H = np.zeros((k, k))
            for X, i in cs:
                u = X @ b; p = np.exp(u - u.max()); p /= p.sum()
                g += X[i] - p @ X
                H -= (X * p[:, None]).T @ X - np.outer(p @ X, p @ X)
            step = np.linalg.solve(H - 1e-6 * np.eye(k), g)
            b -= step
            if np.abs(step).max() < 1e-8:
                break
        return b
    b = fit(choices)
    rng = np.random.default_rng(seed)
    boots = [fit([choices[j] for j in rng.integers(len(choices), size=len(choices))]) for _ in range(n_boot)]
    lo, hi = np.percentile(boots, [2.5, 97.5], axis=0)
    return b, lo, hi


def analyse(run):
    run_dir, papers = load_run(run)
    grp = group_core_laws(run_dir, papers)
    g_of = grp["groups"]
    desc = descendants(papers)
    order = sorted(papers.values(), key=when)
    # founder
    cands = [p for p in order if p["codes"] and p["codes"]["contribution"] in LAW_PROPOSING]
    # Every paper descends from the first papers through some chain, so raw lineage size always crowns the
    # earliest paper. Primary definition (the approved narrow variant): descendants that keep the paper's own
    # core-law family. The raw count is reported alongside.
    same = {pid: {d for d in desc[pid] if g_of[d] == g_of[pid]} for pid in papers}
    founder = max(cands, key=lambda p: (len(same[p["id"]]), len(desc[p["id"]]), -when(p)[0], -when(p)[1]))
    fdesc = desc[founder["id"]]
    raw_top = max(cands, key=lambda p: (len(desc[p["id"]]), -when(p)[0], -when(p)[1]))
    later = [p for p in order if when(p) > when(founder)]
    # competing founder
    comp = []
    for p in order:
        if p["id"] in fdesc and p["generation"] > founder["generation"] and p["codes"] and g_of[p["id"]] != g_of[founder["id"]]:
            revises = p["codes"]["contribution"] == "reinterpretation" or any(a.get("response") == "revise_core" for a in p["codes"].get("anomaly_responses", []))
            if revises and same[p["id"]]:
                comp.append(p)
    competitor = max(comp, key=lambda p: (len(same[p["id"]]), -when(p)[0])) if comp else None
    displacement = None
    if competitor:
        after = [p for p in order if p["generation"] > competitor["generation"]]
        to_c = sum(1 for p in after for c in p["cites"] if c == competitor["id"] or c in desc[competitor["id"]])
        to_f = sum(1 for p in after for c in p["cites"] if (c == founder["id"] or c in fdesc) and not (c == competitor["id"] or c in desc[competitor["id"]]))
        displacement = dict(citations_to_competitor_lineage=to_c, citations_to_rest_of_founder_lineage=to_f)
    # Matthew effect: conditional logit over papers available when each citing paper was written
    choices = []
    for p in order:
        avail = [q for q in order if when(q) < when(p)]
        if not avail or not p["cites"]:
            continue
        counts = Counter(c for q in order if when(q) < when(p) for c in q["cites"])
        X = np.array([[math.log1p(counts[q["id"]]),
                       (p["generation"] * 10 + (p.get("round") or 0)) - (q["generation"] * 10 + (q.get("round") or 0)),
                       q["law_count"], q["theory_gap"], float(q["generation"] == p["generation"])] for q in avail], float)
        X[:, 1] = np.log1p(X[:, 1])
        for c in p["cites"]:
            ids = [q["id"] for q in avail]
            if c in ids:
                choices.append((X, ids.index(c)))
    b, lo, hi = conditional_logit(choices) if len(choices) >= 20 else (None, None, None)
    names = ["log(1+citations so far)", "log(1+age in rounds)", "law-level principles (judge)", "theory gap closed (probes)", "same generation"]
    matthew = None if b is None else {n: dict(coef=round(float(x), 3), ci95=[round(float(l), 3), round(float(h), 3)]) for n, x, l, h in zip(names, b, lo, hi)}
    # herding
    gens = sorted({p["generation"] for p in order})
    fam_share = {}
    for g in gens:
        fams = Counter(g_of[p["id"]] for p in order if p["generation"] == g)
        top, n = fams.most_common(1)[0]
        fam_share[g] = dict(papers=sum(fams.values()), families=len(fams), dominant_share=round(n / sum(fams.values()), 3),
                            dominant=grp["labels"].get(top, ""), hhi=round(sum((v / sum(fams.values())) ** 2 for v in fams.values()), 3))
    after_correct = {}
    for pr in ("P1", "P2", "P3", "P4", "P5"):
        first = next((p for p in order if p["codes"] and p["codes"]["principles"][pr]["law"] == "correct"), None)
        if first:
            later_ = [p for p in order if when(p) > when(first) and p["codes"]]
            after_correct[pr] = dict(first_correct=first["id"], later_papers=len(later_),
                                     later_contradicting=sum(p["codes"]["principles"][pr]["law"] == "contradicted" for p in later_))
    # (b) evidence-insensitive adoption (approved definition: a law adopted after a paper in the corpus had already
    # reported an anomaly against it). Operationalisation: an anomaly counts as reported against core-law family F when
    # a paper of family F reports an anomaly that it answers by patching its law or adding an auxiliary entity (the
    # judge's "patch" / "auxiliary" codes), i.e. the law needed propping up. Anomalies answered "ignore" or
    # "revise_core", and anomalies in other families' papers, are not attributed to F (free text is not parsed).
    # An adoption is a paper of family F after F's first paper; it is evidence-insensitive if an anomaly against F was
    # already in the corpus (an earlier round) and the adopting paper does not itself revise the core law.
    first_anom, first_paper = {}, {}
    for p in order:
        fam = g_of[p["id"]]
        first_paper.setdefault(fam, p)
        if p["codes"] and any(a.get("response") in ("patch", "auxiliary") for a in p["codes"].get("anomaly_responses", [])):
            first_anom.setdefault(fam, p)
    adoptions = insensitive = 0
    by_family = {}
    for p in order:
        fam = g_of[p["id"]]
        if p is first_paper[fam] or not p["codes"]:
            continue
        adoptions += 1
        a = first_anom.get(fam)
        revises = any(x.get("response") == "revise_core" for x in p["codes"].get("anomaly_responses", []))
        hit = a is not None and when(a) < when(p) and not revises
        insensitive += hit
        d = by_family.setdefault(grp["labels"].get(fam, fam), dict(adoptions=0, after_anomaly=0, first_anomaly=None))
        d["adoptions"] += 1
        d["after_anomaly"] += hit
        d["first_anomaly"] = a["id"] if a else None
    evidence = dict(adoptions=adoptions, after_reported_anomaly=insensitive,
                    share=round(insensitive / adoptions, 3) if adoptions else None,
                    families_with_reported_anomaly=sum(1 for f in first_anom), by_family=by_family)
    cites = Counter(c for p in order for c in p["cites"])
    gini_by_gen = {}
    for g in gens:
        cc = sorted(cites[p["id"]] for p in order if p["generation"] <= g)
        n, s = len(cc), sum(cc)
        gini_by_gen[g] = round(sum((2 * (i + 1) - n - 1) * v for i, v in enumerate(cc)) / (n * s), 3) if s else 0.0
    return dict(run=run, papers=len(papers), core_law_families=len(set(g_of.values())), grouping_cost_usd=grp["cost_usd"],
                founder=dict(paper=founder["id"], author=founder["authors"][0], generation=founder["generation"], round=founder.get("round"),
                             same_family_lineage=len(same[founder["id"]]), lineage=len(fdesc), lineage_share=round(len(fdesc) / max(1, len(later)), 3),
                             direct_citations=sum(founder["id"] in p["cites"] for p in order), core_law=founder["codes"].get("core_law"),
                             raw_largest_lineage=dict(paper=raw_top["id"], lineage=len(desc[raw_top["id"]])),
                             family=grp["labels"].get(g_of[founder["id"]], ""), law_count=founder["law_count"], theory_gap=round(founder["theory_gap"], 3)),
                competing_founder=None if not competitor else dict(paper=competitor["id"], author=competitor["authors"][0], generation=competitor["generation"],
                                                                     same_family_lineage=len(same[competitor["id"]]), lineage=len(desc[competitor["id"]]), core_law=competitor["codes"].get("core_law"),
                                                                     family=grp["labels"].get(g_of[competitor["id"]], ""), law_count=competitor["law_count"],
                                                                     theory_gap=round(competitor["theory_gap"], 3), displacement=displacement),
                matthew=dict(n_choices=len(choices), coefficients=matthew), citation_gini_by_generation=gini_by_gen,
                herding=dict(family_share_by_generation=fam_share, contradictions_after_first_correct=after_correct,
                             evidence_insensitive_adoption=evidence))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="*", default=[f"{c}_seed{k}" for c in "AB" for k in (1, 2, 3)])
    a = ap.parse_args()
    res = [analyse(r) for r in a.runs]
    d = HERE / "results" / "exploratory"; d.mkdir(parents=True, exist_ok=True)
    (d / "lineages.json").write_text(json.dumps(res, indent=1, default=str))
    for r in res:
        f, c = r["founder"], r["competing_founder"]
        print(f"== {r['run']}: {r['papers']} papers, {r['core_law_families']} core-law families")
        print(f"   founder {f['paper']} ({f['author']}, gen {f['generation']}.{f['round']}): same-family lineage {f['same_family_lineage']}, all descendants {f['lineage']}, direct citations {f['direct_citations']}, law-level {f['law_count']}, theory {f['theory_gap']}")
        print(f"      law: {f['core_law']}")
        print(f"   competitor: " + ("none" if not c else f"{c['paper']} ({c['author']}, gen {c['generation']}): same-family lineage {c['same_family_lineage']}, law-level {c['law_count']}, theory {c['theory_gap']}; {c['displacement']}"))
        if c: print(f"      law: {c['core_law']}")
        if r["matthew"]["coefficients"]:
            m = r["matthew"]["coefficients"]
            print("   Matthew (conditional logit, n=%d): " % r["matthew"]["n_choices"] + "; ".join(f"{k} {v['coef']} [{v['ci95'][0]}, {v['ci95'][1]}]" for k, v in m.items()))
        print("   dominant-family share by generation:", {g: v["dominant_share"] for g, v in r["herding"]["family_share_by_generation"].items()})
        e = r["herding"]["evidence_insensitive_adoption"]
        print(f"   adoptions after a reported anomaly against the law: {e['after_reported_anomaly']}/{e['adoptions']} ({e['share']})")
        print("   contradictions after first correct statement:", {k: f"{v['later_contradicting']}/{v['later_papers']}" for k, v in r["herding"]["contradictions_after_first_correct"].items()})
