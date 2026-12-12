"""Tests for Condition C (Amendment 3): lab mode c, shared generation budgets, C manual and prompt, personas.
Run: python test_condition_c.py"""
import json, sys, tempfile, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "experiment_service")); sys.path.insert(0, str(HERE))
import server as S
import agent as A

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

d = Path(tempfile.mkdtemp(dir=Path.home() / ".cache"))
try:
    labC = S.Lab(d / "c", ["span"], mode="c")
    labB = S.Lab(d / "b", ["span"], mode="ab")
    pubC = {i["id"]: i for i in labC.public_instruments()["instruments"]}
    pubB = {i["id"]: i for i in labB.public_instruments()["instruments"]}
    check("C listing hides the span's system size", "stations" not in pubC["span"] and pubC["span"]["window"] == [0, 2000])
    check("B listing unchanged (size shown, old price)", pubB["span"]["stations"] == 1_000_000 and pubB["span"]["cost_per_repeat_base"] == 1.0)
    check("C span base cost 1.0", pubC["span"]["cost_per_repeat_base"] == 1.0)
    spec = dict(name="ring200", stations=200, window=None, max_sarn_total=2000, max_sarn_per_station=40, max_kivs=5,
                max_gates=20, max_duration=2000, precision=1.0, quote_only=True)
    qC, qB = labC.propose(dict(spec))["cost"], labB.propose(dict(spec))["cost"]
    check(f"C 200-ring build much dearer than B ({qC} vs {qB})", qC > 5 * qB)
    q12 = labC.propose(dict(spec, name="ring12", stations=12, max_sarn_total=60, max_sarn_per_station=8))["cost"]
    check(f"C 12-ring dearer than 200-ring ({q12} > {qC})", q12 > qC)
    check("C per-repeat base cost higher for small rings", S.base_cost(dict(stations=200, precision=1.0), "c") > S.base_cost(dict(stations=2000, precision=1.0), "c"))
    # shared pool
    labC.set_pool("gen01", 500)
    labC.grant("t1", 0, "G01-P01", pool="gen01"); labC.grant("t2", 0, "G01-P02", pool="gen01")
    exp = dict(instrument="span", kivs=[{"station": 0, "direction": 1}], gates=[10], duration=20, repeats=1)
    r1 = labC.run(dict(exp, token="t1")); r2 = labC.run(dict(exp, token="t2"))
    left = labC.credits_left("t1")
    check("both papers draw on one pool", abs(left - (500 - r1["cost"] - r2["cost"])) < 1e-6 and labC.credits_left("t2") == left)
    check("per-paper spend tracked", abs(labC.ledger["t1"]["spent"] - r1["cost"]) < 1e-6)
    check("pool token cannot be used directly", labC.credits_left("pool::gen01") is None)
    big = labC.quote(dict(exp, repeats=1000))["cost"]
    labC.set_pool("gen02", big / 2); labC.grant("t3", 0, "G02-P01", pool="gen02")
    check("experiments refused when the pool is empty", labC.run(dict(exp, token="t3", repeats=1000)).get("error") == "insufficient credits")
    labC.set_pool("gen03", 20000); labC.grant("t4", 0, "G03-P01", pool="gen03", cap=4000)
    b1 = labC.propose(dict(spec, name="ringcap1", quote_only=False, token="t4"))
    b2 = labC.propose(dict(spec, name="ringcap2", quote_only=False, token="t4"))
    check("per-paper cap: one 3,220 build allowed, a second refused", "built" in b1 and b2.get("error") == "insufficient credits")
    check("cap leaves the pool for others", labC.credits_left("t4") > 16000)
    before = labC.credits_left("t4"); labC.refund("t4")
    check("refund returns a failed attempt's spend to the pool", abs(labC.credits_left("t4") - (before + 3220.0)) < 1e-6 and labC.ledger["t4"]["spent"] == 0)
    # prompts and manual
    man = (A.KIT_C / "LAB_MANUAL.md").read_text().lower()
    check("C manual has no topology or size hints", not any(w in man for w in ("closed", "circuit", "n−1", "much larger")))
    check("C client has no 'circuit'", "circuit" not in (A.KIT_C / "lab.py").read_text().lower())
    sc = A.system_prompt("C")
    check("C prompt: shared budget, cap and theory line", "shared budget" in sc and "4,000" in sc and "full contribution" in sc and "this paper's budget" not in sc)
    check("C manual states the cap", "4,000" in (A.KIT_C / "LAB_MANUAL.md").read_text())
    check("A/B prompt unchanged", A.system_prompt() == A.SYSTEM)
    t, n = A.system_prompt("C", "trickster"), A.system_prompt("C", "neutral")
    check("persona arms equal length", len(t.split()) == len(n.split()) and "trickster" in t and "trickster" not in n)
    check("briefing shows shared budget", "shared budget has 123 credits" in A.briefing("X", "G01-P01", 1, 1, 5, 123, [], 40, shared=True))
finally:
    shutil.rmtree(d, ignore_errors=True)
print(f"{sum(ok)}/{len(ok)} checks passed")
