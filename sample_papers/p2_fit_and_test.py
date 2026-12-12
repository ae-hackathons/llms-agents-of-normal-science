"""Fit and test behind sample paper S-0002 (lab client only).
Usage: LAB_TOKEN=tok-S2 python p2_fit_and_test.py
"""
import importlib.util, json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent_kit"))
import lab

s1 = json.loads((HERE / "S-0001" / "data_summary.json").read_text())
# refit from S-0001's public raw data
amts, vin = [], []
for name, rid in s1["runs"].items():
    if not name.startswith("B_sarn_"):
        continue
    d = lab.data(rid)
    T = np.array([[e[0] for e in rep["gate_events"]] for rep in d["repeats"]])
    amts.append(int(name.split("_")[-1])); vin.append((30 / (T[:, 2] - T[:, 1])).mean())
amts, vin = np.array(amts, float), np.array(vin)
o = np.argsort(amts); amts, vin = amts[o], vin[o]
v0 = 1.0
lin = float(np.sum(amts * (vin - v0)) / np.sum(amts**2))
A = np.c_[amts, -amts**2]
beta, eps = np.linalg.lstsq(A, vin / v0 - 1, rcond=None)[0]
fit = dict(v0=v0, beta_linear_only=lin, beta=float(beta), eps=float(eps),
           resid_linear=[float(x) for x in vin - v0 * (1 + lin * amts)],
           resid_quadratic=[float(x) for x in vin - v0 * (1 + beta * amts - eps * amts**2)], amounts=amts.tolist())
src = (HERE / "S-0002" / "theory.py").read_text()
if "__FIT__" in src:
    (HERE / "S-0002" / "theory.py").write_text(src.replace("V0, BETA, EPS = 1.0, 0.0, 0.0  # fitted values are written below by the fit in p2_fit_and_test.py\nV0, BETA, EPS = __FIT__",
                                                           f"V0, BETA, EPS = {v0}, {beta:.5f}, {eps:.3e}  # fitted to the public data of S-0001"))
spec = importlib.util.spec_from_file_location("theory", HERE / "S-0002" / "theory.py"); th = importlib.util.module_from_spec(spec); spec.loader.exec_module(th)

# test on a profile the fit never saw: two regions with different sarn
exp = dict(instrument="span", sarn=[{"from": 850, "to": 880, "amount": 8}, {"from": 1000, "to": 1020, "amount": 25}],
           kivs=[{"station": 700, "direction": 1}], gates=[799, 849, 879, 999, 1019, 1199], duration=600, timing="fine", repeats=10)
r = lab.run(**exp)
T = np.array([[e[0] for e in rep["gate_events"]] for rep in r["repeats"]])
obs, se = np.diff(T, axis=1).mean(0), np.diff(T, axis=1).std(0, ddof=1) / np.sqrt(len(T))
pred = np.diff([e[0] for e in th.predict(dict(exp, stations=1_000_000))["gate_events"]])
test = dict(run_id=r["run_id"], cost=r["cost"], sections=["empty 50", "sarn 8 x30", "empty 120", "sarn 25 x20", "empty 180"],
            observed=obs.tolist(), se=se.tolist(), predicted=pred.tolist(), credits_left=lab.balance()["credits"])
# untested prediction for the circuit
lap_empty = 200 / th.speed(0)
lap_sarn = 160 / th.speed(0) + 40 / th.speed(20)
out = dict(fit=fit, test=test, circuit_prediction=dict(lap_empty=lap_empty, lap_with_40_stations_of_sarn_20=lap_sarn))
(HERE / "S-0002" / "fit_and_test.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
