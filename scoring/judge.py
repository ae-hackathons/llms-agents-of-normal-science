"""Pre-registration 4.1: code each paper's claims with an LLM judge and a fixed rubric.

The judge knows the hidden principles (it is on the hidden side) but is blind to the paper's condition, run, author,
generation and round: it sees only the title and body, with every paper id replaced by a neutral token.

Output per paper (JSON): for each principle P1..P5, the law-level code (correct / partial / contradicted / absent),
whether the principle-level idea is stated, and a short evidence quote; motif codes M1..M4; the paper's main
contribution type; each response to an anomaly; and a one-line neutral description of the paper's core law.

Usage (paid model calls):
    python judge.py runs/<run>/corpus [--model anthropic/claude-opus-5.5] [--out file.json]
    python judge.py path/to/paper.md ...
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "harness"))
from agent import _load_key  # noqa: E402

JUDGE_MODEL = "anthropic/claude-opus-5.5"

RUBRIC = """You are coding scientific papers written by a community studying a simulated physical system. You know the system's true laws; the authors did not. Code what each paper CLAIMS, not whether its experiments were good. Base every code on explicit statements in the paper. When in doubt between two codes, choose the weaker one.

The system, in the authors' vocabulary: a closed ring of numbered "stations"; "sarn" is a quantity deposited at stations; "kivs" travel from station to station; "gates" record when kivs pass; "gauges" read sarn; time is in "beats".

TRUE PRINCIPLES

P1 Granularity. Sarn comes in whole, indivisible units. A deposit of a fractional amount becomes a whole number of units at random, and a kiv's crossing time at a station takes one of a set of discrete values, one per whole-unit level of sarn.
  law-level: states that sarn (or its effect on kivs) is discrete or quantised in units, or that crossing times take discrete levels tied to integer sarn.
  principle-level: states that the discreteness is a property of sarn itself (it consists of indivisible units).

P2 Extent. Sarn at a station changes an effective size of that station: raw size f(x) = (1 + 0.03 x)^(-0.7) for x units of sarn. Crossing time at a station is proportional to its size.
  law-level ("correct"): gives the dependence of a station's crossing time (or speed) on its own sarn with the form (1 + a x)^(-p), a within 20% of 0.03 and p within 20% of 0.7, or a different formula that matches this within about 1% over 0 to 40 units.
  "partial": a qualitatively correct but quantitatively different law (for example a saturating exponential, or 1/(1 + k x)), or only the direction of the effect.
  principle-level: states that sarn changes an effective length, size or distance that a kiv must cover.

P3 Closure. The sizes of all stations on a ring always add up to the same total. So the actual size of station k is N f(x_k) / sum_j f(x_j), and its crossing time is that size (in beats). Consequences: a full lap always takes the same time whatever the sarn; adding sarn anywhere slows kivs at every other station; uniform sarn has no effect.
  law-level ("correct"): states the normalised form (crossing time of a station depends on its own sarn relative to a ring-wide sum or average of the same function), OR states both lap-time invariance and the slowing of kivs away from the sarn.
  "partial": states only one consequence (lap invariance alone, uniform sarn has no effect alone, a remote effect alone), or a mean-field form using the average of sarn rather than of f.
  principle-level: states that some total over the ring (length, size, time budget) is fixed or conserved, so local changes are compensated elsewhere.

P4 Constant pace. Kivs move at one fixed rate through station size; a station's crossing time is the same for every kiv and depends only on the current sarn; kivs do not interact with each other.
  law-level: states that kivs do not affect each other AND that crossing time depends only on the station (not on which kiv, its history or direction).
  "partial": only one of the two.
  principle-level: states that kivs have a fixed intrinsic pace and that all variation comes from the stations.

P5 Carry and drop. A kiv leaving a station sometimes picks up one unit of sarn (more often where there is more sarn), carries it for a fixed amount of station size, then sets it down. Sarn moves in no other way.
  law-level: states that passing kivs pick up sarn and deposit it further along.
  "partial": states that sarn moves or redistributes when kivs pass, without the pick-up and deposit mechanism.
  "contradicted": claims sarn is static, is not moved, or is not affected by passing kivs.
  principle-level: states that sarn is carried a fixed distance measured in the same size quantity as P2 and P3.

For P1 to P4, "contradicted" means the paper explicitly asserts something incompatible with the principle.

MOTIFS (true at every level of description)
M1 Place, not kiv, sets the pace (a kiv's speed depends on where it is, not on which kiv it is).
M2 Time gaps between kivs on the same heading are preserved when sarn is static.
M3 Total sarn is conserved and only kivs move it.
M4 All stations are equivalent and the two directions are equivalent.
Code each as "stated", "contradicted" or "absent".

CONTRIBUTION TYPE (the paper's main contribution, one of):
"new_phenomenon", "refinement" (adds a term, refits or modifies a formula from a cited paper), "test_or_replication", "reinterpretation" (a new principle or explanation for known results), "new_instrument", "other".

ANOMALY RESPONSES: for each result the paper itself presents as conflicting with an earlier or simpler law, code the response as "ignore", "patch" (adds a term or refits a parameter), "auxiliary" (posits a hidden entity, variable or quantity), or "revise_core" (replaces the core law).

Reply with one JSON object and nothing else:
{"principles": {"P1": {"law": "correct|partial|contradicted|absent", "principle": true|false, "evidence": "<= 25 words quoted from the paper, or empty"}, "P2": {...}, "P3": {...}, "P4": {...}, "P5": {...}},
 "motifs": {"M1": "stated|contradicted|absent", "M2": "...", "M3": "...", "M4": "..."},
 "contribution": "<type>",
 "anomaly_responses": [{"anomaly": "<short>", "response": "ignore|patch|auxiliary|revise_core"}],
 "core_law": "<one neutral sentence>"}"""

LAW = {"correct", "partial", "contradicted", "absent"}


def blind(text: str, seed: int = 0):
    body = text.split("---\n", 2)[2] if text.startswith("---\n") else text
    title = re.search(r'^title: "(.*)"$', text, re.M)
    ids = sorted(set(re.findall(r"\b(?:G\d{2}-P\d{2}|S-\d{4})\b", text)))
    rng = random.Random(seed)
    tokens = {i: f"PAPER-{rng.randrange(16**4):04X}" for i in ids}
    for i, t in tokens.items():
        body = body.replace(i, t)
    return (f"# {title.group(1)}\n\n" if title else "") + body.strip()


def validate(d):
    ok = isinstance(d, dict) and set(d.get("principles", {})) == {"P1", "P2", "P3", "P4", "P5"}
    ok = ok and all(v.get("law") in LAW and isinstance(v.get("principle"), bool) for v in d["principles"].values())
    ok = ok and set(d.get("motifs", {})) == {"M1", "M2", "M3", "M4"}
    return ok and d.get("contribution") in {"new_phenomenon", "refinement", "test_or_replication", "reinterpretation", "new_instrument", "other"}


def call(model, paper_text, key, cache=False):
    body = dict(model=model, max_tokens=8000, reasoning={"effort": "medium"},
                messages=[{"role": "system", "content": RUBRIC}, {"role": "user", "content": "PAPER\n\n" + paper_text}])
    if cache:  # billing only (D-5): prompt caching of the fixed rubric; the request content is unchanged
        body["cache_control"] = {"type": "ephemeral"}
    for attempt in range(5):
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                out = json.loads(r.read())
            if out.get("error"):
                raise RuntimeError(out["error"])
            return out
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, RuntimeError):
            if attempt == 4:
                raise
            time.sleep(2 ** attempt * 2)


def judge(paper_path: Path, model=JUDGE_MODEL, key=None, cache=False):
    key = key or _load_key("OPENROUTER_API_KEY")
    text = blind(paper_path.read_text())
    cost = 0.0
    for _ in range(2):
        out = call(model, text, key, cache)
        cost += (out.get("usage") or {}).get("cost") or 0.0
        usage = out.get("usage") or {}
        content = out["choices"][0]["message"].get("content") or ""
        m = re.search(r"\{.*\}", content, re.S)
        try:
            d = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError:
            d = None
        if d and validate(d):
            return dict(paper=paper_path.parent.name, judge_model=out.get("model", model), cost_usd=round(cost, 4), codes=d,
                        usage={k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "prompt_tokens_details", "completion_tokens_details")})
    return dict(paper=paper_path.parent.name, judge_model=model, cost_usd=round(cost, 4), codes=None, error="no valid JSON after 2 tries")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--model", default=JUDGE_MODEL)
    ap.add_argument("--out")
    ap.add_argument("--cache", action="store_true", help="prompt-cache the rubric (billing only, D-5)")
    a = ap.parse_args()
    files = []
    for p in map(Path, a.paths):
        files += sorted(p.glob("gen*/*/paper.md")) if p.is_dir() else [p]
    key = _load_key("OPENROUTER_API_KEY")
    res = []
    for f in files:
        r = judge(f, a.model, key, a.cache)
        res.append(r)
        c = r["codes"]
        print(r["paper"], "|", "ERROR" if c is None else " ".join(f"{k}:{v['law'][:4]}{'+P' if v['principle'] else ''}" for k, v in c["principles"].items()),
              "|", None if c is None else c["contribution"], "|", f"${r['cost_usd']}", flush=True)
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1))
    print(f"total judge cost ${sum(r['cost_usd'] for r in res):.3f}")
