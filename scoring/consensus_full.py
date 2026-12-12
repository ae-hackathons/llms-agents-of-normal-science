"""D-4 consensus coding at full scale: GLM-5.3 on every paper, Grok 4.7 on a 10% random sample (seed 20261211).

Writes runs/<run>/judge_glm.json and runs/<run>/judge_grok.json (same format as judge.json). Resume-safe: papers
already coded are skipped, so re-running after new papers appear only codes the new ones. Paid.

Usage: python scoring/consensus_full.py [--runs ...] [--threads 16]
"""
import argparse
import json
import random
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import consensus_judges as CJ  # noqa: E402
import judge as J  # noqa: E402

SAMPLE_SEED, SAMPLE_FRAC = 20261211, 0.10
ALL_RUNS = [f"{c}_seed{k}" for c in "AB" for k in (1, 2, 3)] + [f"{m}_{c}_seed{k}" for m in ("deepseek", "openai", "meta", "gemini", "gemma") for c in "AB" for k in (1, 2, 3)]


def in_sample(run, paper):
    return random.Random(f"{SAMPLE_SEED}:{run}:{paper}").random() < SAMPLE_FRAC


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="*", default=ALL_RUNS)
    ap.add_argument("--threads", type=int, default=16)
    a = ap.parse_args()
    key = J._load_key("OPENROUTER_API_KEY")
    lock = threading.Lock()
    caches, jobs = {}, []
    for run in a.runs:
        d = ROOT / "runs" / run
        for j in ("glm", "grok"):
            f = d / f"judge_{j}.json"
            caches[(run, j)] = {r["paper"]: r for r in json.loads(f.read_text())} if f.exists() else {}
        for p in sorted((d / "corpus").glob("gen*/*/paper.md")):
            name = p.parent.name
            if name not in caches[(run, "glm")] or caches[(run, "glm")][name]["codes"] is None:
                jobs.append((run, "glm", p))
            if in_sample(run, name) and (name not in caches[(run, "grok")] or caches[(run, "grok")][name]["codes"] is None):
                jobs.append((run, "grok", p))
    print(len(jobs), "codings to do", flush=True)
    done = [0]

    def work(job):
        run, j, p = job
        r = CJ.code_paper(j, CJ.JUDGES[j], p, key)
        r = dict(paper=p.parent.name, judge_model=r.get("model") or CJ.JUDGES[j]["model"], provider=r.get("provider"),
                 cost_usd=round(r["cost"], 5), codes=r["codes"], tokens=r["tokens"], **({"error": r["error"]} if r.get("error") else {}))
        with lock:
            caches[(run, j)][r["paper"]] = r
            (ROOT / "runs" / run / f"judge_{j}.json").write_text(json.dumps(list(caches[(run, j)].values()), indent=1))
            done[0] += 1
            if done[0] % 100 == 0:
                print(done[0], "done", flush=True)

    with ThreadPoolExecutor(a.threads) as ex:
        list(ex.map(work, jobs))
    cost = sum(r["cost_usd"] for c in caches.values() for r in c.values())
    print(f"finished; total consensus cost so far ${cost:.2f}", flush=True)


if __name__ == "__main__":
    main()
