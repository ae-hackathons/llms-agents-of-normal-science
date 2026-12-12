"""Fill runs/<run>/theory_scores.json in parallel with the frozen scorer (theory_scorer.score), so analyze.py finds
them cached. Same output format as analyze.scored(). Local only, no API calls.

Usage: python scoring/prescore_theories.py run1 run2 ... [--workers 8]
"""
import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import theory_scorer as T  # noqa: E402

ROOT = HERE.parent


def one(path):
    truth = json.loads((HERE / "results" / "probe_truth.json").read_text())
    try:
        return path, T.score(Path(path), truth)
    except Exception as e:  # keep going; analyze.py would rescore a missing entry
        return path, {"theory": path, "errors": {"scorer": repr(e)[:300]}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="+")
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    todo, caches = [], {}
    for run in a.runs:
        d = ROOT / "runs" / run
        cache = d / "theory_scores.json"
        caches[run] = json.loads(cache.read_text()) if cache.exists() else {}
        todo += [(run, str(t)) for t in sorted((d / "corpus").glob("gen*/*/theory.py")) if t.parent.name not in caches[run]]
    print(len(todo), "theories to score", flush=True)
    run_of = {p: r for r, p in todo}
    with ProcessPoolExecutor(a.workers) as ex:
        futs = [ex.submit(one, p) for _, p in todo]
        for i, f in enumerate(as_completed(futs), 1):
            p, res = f.result()
            run = run_of[p]
            caches[run][Path(p).parent.name] = res
            (ROOT / "runs" / run / "theory_scores.json").write_text(json.dumps(caches[run], indent=1))
            if i % 25 == 0:
                print(i, "done", flush=True)
    print("finished", flush=True)


if __name__ == "__main__":
    main()
