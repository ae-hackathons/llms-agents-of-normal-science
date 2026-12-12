"""Deviation D-4: non-Anthropic consensus judges. Validation and cost check on a sample of Haiku papers.

Each candidate judge codes the same papers with the frozen rubric, blinding and validation from judge.py (same request
body; provider pinned). Agreement is measured against the existing Opus codes in runs/<run>/judge.json.

Usage (paid):
    python scoring/consensus_judges.py --n 40 --seed 20261210
Output: scoring/results/judge_checks/consensus_validation.json (per-judge codes, cost, tokens, agreement).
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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import judge as J  # noqa: E402

JUDGES = {
    "minimax": dict(model="minimax/minimax-m4", providers=["Minimax"]),
    "glm": dict(model="z-ai/glm-5.3", providers=["Z.AI"]),
    "grok": dict(model="x-ai/grok-4.7", providers=["xAI"]),  # replaced Mistral Large 4 (2026-12-10): 8,000 reasoning tokens, no answer, at medium and low effort
    "terra": dict(model="openai/gpt-6.1-terra", providers=["OpenAI"]),
}
PRINCIPLES = ["P1", "P2", "P3", "P4", "P5"]


def call(cfg, text, key):
    body = dict(model=cfg["model"], max_tokens=8000, reasoning={"effort": "medium"},
                provider={"order": cfg["providers"], "allow_fallbacks": False},
                messages=[{"role": "system", "content": J.RUBRIC}, {"role": "user", "content": "PAPER\n\n" + text}])
    for attempt in range(5):
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                out = json.loads(r.read())
            if out.get("error") or not out.get("choices"):
                raise RuntimeError(str(out.get("error"))[:300])
            return out
        except urllib.error.HTTPError as e:
            err = e.read()[:500]
            if attempt == 4:
                return {"error": f"{e.code} {err!r}"}
        except (urllib.error.URLError, TimeoutError, RuntimeError) as e:
            if attempt == 4:
                return {"error": repr(e)[:300]}
        time.sleep(2 ** attempt * 2)


def code_paper(name, cfg, path, key):
    text = J.blind(path.read_text())
    cost, tokens, last = 0.0, [], None
    for _ in range(2):
        out = call(cfg, text, key)
        if "error" in out and "choices" not in out:
            last = out["error"]
            continue
        u = out.get("usage") or {}
        cost += float(u.get("cost") or 0)
        tokens.append((u.get("prompt_tokens"), u.get("completion_tokens")))
        content = out["choices"][0]["message"].get("content") or ""
        m = re.search(r"\{.*\}", content, re.S)
        try:
            d = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError:
            d = None
        if d and J.validate(d):
            return dict(judge=name, paper=str(path), model=out.get("model"), provider=out.get("provider"), cost=cost, tokens=tokens, codes=d)
        last = "invalid JSON"
    return dict(judge=name, paper=str(path), cost=cost, tokens=tokens, codes=None, error=last)


def kappa(a, b):
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    cats = set(a) | set(b)
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in cats)
    return None if pe == 1 else round((po - pe) / (1 - pe), 3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--seed", type=int, default=20261210)
    ap.add_argument("--judges", nargs="*", default=list(JUDGES))
    a = ap.parse_args()
    opus = {}
    for f in sorted((ROOT / "runs").glob("[AB]_seed*/judge.json")):
        rows = json.loads(f.read_text())
        rows = rows if isinstance(rows, list) else rows.get("papers", [])
        for r in rows:
            if r.get("codes"):
                path = next((f.parent / "corpus").glob(f"gen*/{r['paper']}/paper.md"), None)
                if path:
                    opus[str(path)] = r["codes"]
    paths = sorted(opus)
    random.Random(a.seed).shuffle(paths)
    sample = [Path(p) for p in paths[:a.n]]
    key = J._load_key("OPENROUTER_API_KEY")
    jobs = [(n, JUDGES[n], p) for n in a.judges for p in sample]
    with ThreadPoolExecutor(12) as ex:
        res = list(ex.map(lambda j: code_paper(j[0], j[1], j[2], key), jobs))
    summary = {}
    for n in a.judges:
        rs = [r for r in res if r["judge"] == n]
        ok = [r for r in rs if r["codes"]]
        law_j, law_o, cor_j, cor_o = [], [], [], []
        for r in ok:
            o = opus[r["paper"]]["principles"]
            for p in PRINCIPLES:
                law_j.append(r["codes"]["principles"][p]["law"]); law_o.append(o[p]["law"])
                cor_j.append(law_j[-1] == "correct"); cor_o.append(law_o[-1] == "correct")
        per_p = {}
        for i, p in enumerate(PRINCIPLES):
            jj = [r["codes"]["principles"][p]["law"] == "correct" for r in ok]
            oo = [opus[r["paper"]]["principles"][p]["law"] == "correct" for r in ok]
            per_p[p] = dict(agree=round(sum(x == y for x, y in zip(jj, oo)) / max(1, len(ok)), 3), kappa=kappa(jj, oo),
                            judge_correct=sum(jj), opus_correct=sum(oo))
        toks = [t for r in rs for t in r["tokens"] if t[0]]
        summary[n] = dict(model=JUDGES[n]["model"], served=sorted({r.get("model") or "" for r in ok}), providers=sorted({r.get("provider") or "" for r in ok}),
                          papers=len(rs), valid=len(ok), cost_total=round(sum(r["cost"] for r in rs), 4),
                          cost_per_paper=round(sum(r["cost"] for r in rs) / max(1, len(rs)), 5),
                          mean_prompt_tokens=round(sum(t[0] for t in toks) / max(1, len(toks))),
                          mean_completion_tokens=round(sum(t[1] or 0 for t in toks) / max(1, len(toks))),
                          law4_agree=round(sum(x == y for x, y in zip(law_j, law_o)) / max(1, len(law_j)), 3), law4_kappa=kappa(law_j, law_o),
                          correct_agree=round(sum(x == y for x, y in zip(cor_j, cor_o)) / max(1, len(cor_j)), 3), correct_kappa=kappa(cor_j, cor_o),
                          per_principle=per_p, errors=[r.get("error") for r in rs if not r["codes"]][:5])
    out = HERE / "results" / "judge_checks" / "consensus_validation.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(dict(sample=[str(p) for p in sample], summary=summary, rows=res), indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
