"""Exploratory (2026-12-11, after audit finding S1): re-judge every paper that Opus coded "P3 correct" with a strict
closure criterion, using GLM-5.3 (Z.AI). The frozen rubric also accepts "lap time invariant + remote slowing", which an
additive (wrong) closure law satisfies. The strict question: is the closure law the multiplicative renormalisation
(each station's size proportional to f(a_i) divided by the ring's sum or mean of f)?

Paid, with a hard budget stop. Output: scoring/results/exploratory/strict_p3_judge.json
Usage: python scoring/strict_p3_judge.py [--budget 5.0] [--threads 12]
"""
import argparse
import json
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import consensus_judges as CJ  # noqa: E402
import judge as J  # noqa: E402

SYSTEM = """You audit one claim in a paper about an invented physical system. Stations sit on a ring; sarn (a load) can sit on stations; kivs travel from station to station. The TRUE closure law is: every station has a size; sarn shrinks a station's size by a factor f(x) that decreases with the sarn x; and the sizes are renormalised so that the ring's total size is fixed: size_k = N f(x_k) / sum_j f(x_j) (equivalently f(x_k) divided by the ring's mean of f). A kiv's crossing time is proportional to size. Consequences: lap time is constant whatever the sarn; adding sarn anywhere slows kivs at every other station by a common factor.

WRONG laws that also keep lap time constant include: additive compensation (each station's time is f(x_k) plus a common correction (N - sum f)/N, or any time minus/plus a shared constant), a global slowdown factor that depends only on the total sarn rather than on sum f, or a fitted ring-wide factor whose form is not the ratio to the sum or mean of the local factors.

Decide whether the paper states the TRUE closure law at law level: its formula, or an unambiguous verbal statement, that each station's crossing time (or speed's reciprocal) equals the local factor divided by the ring's sum or average of the local factors (times a constant). Answer with JSON only:
{"strict_P3": "correct" | "wrong_form" | "unclear", "evidence": "<= 25 words quoted from the paper"}
"correct" = the multiplicative ratio form is stated; "wrong_form" = a different closure form is stated; "unclear" = closure is asserted (e.g. laps constant) without enough to tell the form."""


def call(text, key):
    cfg = CJ.JUDGES["glm"]
    body = dict(model=cfg["model"], max_tokens=1500, reasoning={"effort": "low"},
                provider={"order": cfg["providers"], "allow_fallbacks": False},
                messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": "PAPER\n\n" + text}])
    import time
    import urllib.request
    for attempt in range(4):
        try:
            req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                         headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=300) as r:
                out = json.loads(r.read())
            if out.get("choices"):
                return out
        except Exception:
            pass
        time.sleep(2 ** attempt * 2)
    return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=5.0)
    ap.add_argument("--threads", type=int, default=12)
    a = ap.parse_args()
    out_path = HERE / "results" / "exploratory" / "strict_p3_judge.json"
    done = {r["path"]: r for r in json.loads(out_path.read_text())} if out_path.exists() else {}
    jobs = []
    for f in sorted((ROOT / "runs").glob("*/judge.json")):
        if f.parent.name.startswith(("dry", "_")):
            continue
        for r in json.loads(f.read_text()):
            if r.get("codes") and r["codes"]["principles"]["P3"]["law"] == "correct":
                p = next((f.parent / "corpus").glob(f"gen*/{r['paper']}/paper.md"), None)
                if p and str(p) not in done:
                    jobs.append((f.parent.name, p))
    print(len(jobs), "papers to re-judge;", len(done), "cached", flush=True)
    key = J._load_key("OPENROUTER_API_KEY")
    lock = threading.Lock()
    spent = [sum(r.get("cost", 0) for r in done.values())]
    stop = [False]

    def work(job):
        run, p = job
        if stop[0]:
            return
        out = call(J.blind(p.read_text()), key)
        cost = float((out.get("usage") or {}).get("cost") or 0)
        content = ((out.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
        m = re.search(r"\{.*\}", content, re.S)
        try:
            d = json.loads(m.group(0)) if m else None
        except json.JSONDecodeError:
            d = None
        with lock:
            spent[0] += cost
            done[str(p)] = dict(run=run, paper=p.parent.name, path=str(p), cost=cost,
                                strict_P3=(d or {}).get("strict_P3"), evidence=(d or {}).get("evidence"))
            if len(done) % 50 == 0:
                out_path.write_text(json.dumps(list(done.values()), indent=1))
                print(len(done), f"done, ${spent[0]:.2f}", flush=True)
            if spent[0] >= a.budget:
                stop[0] = True

    with ThreadPoolExecutor(a.threads) as ex:
        list(ex.map(work, jobs))
    out_path.write_text(json.dumps(list(done.values()), indent=1))
    print(f"finished: {len(done)} papers, ${spent[0]:.2f}" + (" (BUDGET STOP)" if stop[0] else ""), flush=True)


if __name__ == "__main__":
    main()
