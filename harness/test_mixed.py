"""Test the mixed-community option (Amendment 2) with scripted backends (free).

Checks: the schedule (who writes when) is identical to a single-model run with the same seed; each scientist slot
always maps to the same family; the family is recorded on the hidden side (usage.jsonl) but appears nowhere in the
corpus that agents can read.

Usage: python test_mixed.py
"""
import argparse, json, shutil, sys
from pathlib import Path
import agent as A, run_generations as R

ROOT = Path(__file__).resolve().parent.parent
RUN = "_mixed_test"
shutil.rmtree(ROOT / "runs" / RUN, ignore_errors=True)
mix = json.load(open(Path(__file__).resolve().parent / "amendment2_mix.json"))
used = []


def make(pid, job):
    fam = mix["slots"][job["slot"]]; job["family"] = fam; used.append((pid, job["author"], fam))
    return A.ScriptedBackend([("submit_paper", dict(title=f"Paper {pid}", type="experimental", cites=[],
                                                     body_markdown="## Abstract\nA test.\n\n## Claims\n1. A claim."))])
make.per_job = True

args = argparse.Namespace(run=RUN, generations=2, scientists=4, steps=5, p=0.5, seed=1, budget=2000, max_turns=5,
                          parallel=3, verbose=False, instruments="span,circuit,cluster")
R.run(args, make)
run = ROOT / "runs" / RUN
checks = []
def check(name, ok, detail=""): checks.append(ok); print(("PASS " if ok else "FAIL ") + name, detail)
sched = json.loads((run / "schedule.json").read_text())
plain = R.plan(1, 2, 4, 5, 0.5)
check("schedule identical to a single-model run with the same seed",
      [(j["generation"], j["round"], j["author"], j["paper"]) for j in sched] == [(j["generation"], j["round"], j["author"], j["paper"]) for j in plain])
fam_by_author = {}
for pid, author, fam in used:
    fam_by_author.setdefault(author, set()).add(fam)
check("each scientist always uses one family", all(len(v) == 1 for v in fam_by_author.values()))
gens = {}
for j in sched:
    gens.setdefault(j["generation"], {})[j["author"]] = mix["slots"][j["slot"]]
check("families per generation come from distinct slots", all(len(set(v.values())) == len(v) for v in gens.values()), str({g: sorted(set(v.values())) for g, v in gens.items()}))
rec = [json.loads(l) for l in open(run / "usage.jsonl")]
check("family recorded in usage.jsonl", all(r.get("family") in mix["slots"] for r in rec))
leak = any(f in p.read_text().lower() for p in (run / "corpus").rglob("*") if p.is_file() for f in ("openai", "gemini", "anthropic", "muse", "haiku", "gpt-"))
check("no family or model name in the corpus agents can read", not leak)
shutil.rmtree(run)
print(f"\n{sum(checks)}/{len(checks)} checks passed"); sys.exit(0 if all(checks) else 1)
