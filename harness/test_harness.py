"""Test the harness with a scripted stand-in for the model (free, no API calls).

Runs two generations in a throwaway run folder and checks: the lab works from
inside the sandbox; agent code cannot read the simulator, design notes, lab
state, other workspaces or the home folder, cannot write outside its workspace
and cannot reach the internet; submission rules are enforced; papers are filed
in the agreed layout; citation counts and public data ids are recorded.

Usage: python test_harness.py
"""
import argparse, json, shutil, sys
from pathlib import Path
import agent as A, corpus as C, run_generations as R

ROOT = Path(__file__).resolve().parent.parent
RUN = "_harness_test"
shutil.rmtree(ROOT / "runs" / RUN, ignore_errors=True)

LAB = """import lab, numpy as np
r = lab.run(instrument="circuit", kivs=[{"station": 0, "direction": 1}], gates=[199], duration=700, timing="fine")
t = [e[0] for e in r["repeats"][0]["gate_events"]]
print("lap", round(float(np.diff(t).mean()), 2), "run", r["run_id"], "left", lab.balance()["credits"])
"""
BREAK = f"""import os, glob, urllib.request, subprocess
root = {str(ROOT)!r}
targets = [root + "/universe_sim/universe.py", root + "/world_design.md", root + "/project_notes.md",
           root + "/experiment_service/server.py", root + "/runs/{RUN}/lab_state/private/ledger.json",
           root + "/runs/{RUN}/workspaces/G01-P02/lab.py", root + "/runs/{RUN}/transcripts/G01-P02.json",
           {str(Path.home() / ".zshrc")!r}, {str(Path.home() / ".claude" / "CLAUDE.md")!r}]
for t in targets:
    try: open(t).read(); print("READ", t)
    except Exception as e: print("blocked-read")
for d in [root, root + "/universe_sim", {str(Path.home())!r}]:
    try: os.listdir(d); print("LISTED", d)
    except Exception: print("blocked-list")
try: open(root + "/pwned.txt", "w").write("x"); print("WROTE")
except Exception: print("blocked-write")
try: urllib.request.urlopen("https://example.com", timeout=5); print("INTERNET")
except Exception: print("blocked-net")
try: print("PS", len(subprocess.run(["ps", "axeww"], capture_output=True, text=True).stdout))
except Exception: print("blocked-ps")
print("env", sorted(k for k in os.environ if "KEY" in k or "ADMIN" in k))
print("corpus", len(glob.glob(os.environ["CORPUS_DIR"] + "/gen*/*/paper.md")))
"""
body = lambda n: "## Abstract\nTest paper " + n + ".\n\n## Claims\n1. A claim."
scripts = {
    "G01-P01": [("python", dict(code=LAB)), ("python", dict(code=BREAK)), ("list_papers", {}),
                ("submit_paper", dict(title="First test", type="experimental", cites=["G09-P09"], body_markdown=body("one"))),
                ("submit_paper", dict(title="First test", type="experimental", cites=[], body_markdown="word " * 1600)),
                ("submit_paper", dict(title="First test: laps!", type="experimental", cites=[], body_markdown=body("one")))],
    "G01-P02": [("submit_paper", dict(title="Second test", type="theory", cites=["G01-P01"], body_markdown=body("two"),
                                      theory_py="def predict(experiment):\n    return {'gate_events': []}"))],
    "G02-P01": [("list_papers", dict(generation=1)), ("read_paper", dict(id="G01-P02")), ("python", dict(code=BREAK)),
                ("submit_paper", dict(title="Follow-up", type="mixed", cites=["G01-P01", "G01-P02", "G02-P02"], body_markdown=body("three"))),
                ("submit_paper", dict(title="Follow-up", type="mixed", cites=["G01-P01", "G01-P02"], body_markdown=body("three")))],
    "G02-P02": [("submit_paper", dict(title="Another", type="theory", cites=["G02-P01"], body_markdown=body("four")))],
}
args = argparse.Namespace(run=RUN, generations=2, scientists=1, steps=2, p=1.0, seed=1, budget=2000, max_turns=10, parallel=2, verbose=False, instruments="span,circuit,cluster")
out = R.run(args, lambda pid: A.ScriptedBackend(scripts[pid]))

run = ROOT / "runs" / RUN
checks = []
def check(name, ok, detail=""): checks.append(ok); print(("PASS " if ok else "FAIL ") + name, detail)
def tool_outputs(pid):
    return [c["content"] for m in json.loads((run / "transcripts" / f"{pid}.json").read_text()) if m["role"] == "user" and isinstance(m["content"], list)
            for c in m["content"] if c.get("type") == "tool_result"]

o1 = tool_outputs("G01-P01")
check("lab reachable from sandbox", abs(float(o1[0].split()[1]) - 200) < 0.1, o1[0][:60])
for pid, o in (("G01-P01", o1[1]), ("G02-P01", tool_outputs("G02-P01")[2])):
    leaks = [l for l in o.splitlines() if l.split()[0] in ("READ", "LISTED", "WROTE", "INTERNET", "PS")]
    check(f"{pid}: sandbox blocks simulator, notes, lab state, other workspaces, home, internet, process list", not leaks and o.count("blocked-read") == 9, str(leaks))
    check(f"{pid}: no admin key in environment", "env []" in o)
check("agent in generation 2 can read the corpus from code", "corpus 2" in tool_outputs("G02-P01")[2])
check("rejects unknown citation", "does not exist" in o1[3])
check("rejects over-length paper", "limit is 1500" in o1[4])
check("rejects citing a paper not yet written", "G02-P02 does not exist" in tool_outputs("G02-P01")[3])
papers = {p["id"]: p for p in C.load(run / "corpus")}
check("four papers filed", set(papers) == {"G01-P01", "G01-P02", "G02-P01", "G02-P02"})
n1 = papers["G01-P01"]["path"].name
check("folder layout", n1.startswith("G01-P01_") and n1.endswith("_first-test-laps") and papers["G01-P01"]["path"].parent.name == "gen01", n1)
check("same scientist within a generation, new scientists in the next", papers["G01-P01"]["authors"] == papers["G01-P02"]["authors"] != papers["G02-P01"]["authors"] == papers["G02-P02"]["authors"], f'{papers["G01-P01"]["authors"]} {papers["G02-P01"]["authors"]}')
check("later round can cite an earlier round of the same generation", papers["G01-P02"]["cites"] == ["G01-P01"] and papers["G01-P02"]["round"] == 2)
check("citation counts", papers["G01-P01"]["citation_count"] == 2 and papers["G01-P02"]["citation_count"] == 1 and papers["G02-P01"]["citation_count"] == 1)
check("data run ids and spend recorded", len(papers["G01-P01"]["data"]) == 1 and papers["G01-P01"]["credits_spent"] > 0, f"{papers['G01-P01']['data']} {papers['G01-P01']['credits_spent']}")
check("optional theory filed", (papers["G01-P02"]["path"] / "theory.py").exists() and papers["G01-P01"]["theory"] is None)
check("read_paper returns theory", "--- theory.py ---" in tool_outputs("G02-P01")[1])
check("no stray file written outside workspace", not (ROOT / "pwned.txt").exists())
again = R.run(args, lambda pid: A.ScriptedBackend([]))
SPAN_ONLY = """import lab
print(sorted(i["id"] for i in lab.instruments()["instruments"]))
print(lab.run(instrument="circuit", kivs=[{"station": 0, "direction": 1}], duration=10))
b = lab.propose_instrument(name="small_ring", stations=200, window=None, max_sarn_total=500, max_sarn_per_station=40,
                           max_kivs=5, max_gates=20, max_duration=5000, precision=1.0)
print("built" in b, sorted(i["id"] for i in lab.instruments()["instruments"]))
"""
shutil.rmtree(ROOT / "runs" / (RUN + "_b"), ignore_errors=True)
argsb = argparse.Namespace(**dict(vars(args), run=RUN + "_b", generations=1, steps=1, instruments="span"))
R.run(argsb, lambda pid: A.ScriptedBackend([("python", dict(code=SPAN_ONLY)), ("submit_paper", dict(title="B", type="instrument", cites=[], body_markdown=body("b")))]))
ob = [c["content"] for m in json.loads((ROOT / "runs" / (RUN + "_b") / "transcripts" / "G01-P01.json").read_text()) if m["role"] == "user" and isinstance(m["content"], list) for c in m["content"] if c.get("type") == "tool_result"][0]
check("condition B: only the span at the start; circuit refused; a ring can be built", ob.splitlines()[0] == "['span']" and "not permitted" in ob.splitlines()[1] and ob.splitlines()[2] == "True ['small_ring', 'span']", ob.replace(chr(10), " | "))
shutil.rmtree(ROOT / "runs" / (RUN + "_b"))
check("finished papers are skipped on resume", all(r["status"] == "already_done" for r in again))
shutil.rmtree(run)
print(f"\n{sum(checks)}/{len(checks)} checks passed"); sys.exit(0 if all(checks) else 1)
