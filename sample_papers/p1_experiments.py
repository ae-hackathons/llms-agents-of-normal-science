"""Experiments behind sample paper S-0001 (uses only the lab client, as an agent would).
Usage: LAB_TOKEN=tok-S1 python p1_experiments.py  -> writes S-0001/data_summary.json
"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent_kit"))
import lab

out = {"runs": {}}
# A. empty span, gates every 100 stations
gates = list(range(99, 1999, 100))
r = lab.run(instrument="span", kivs=[{"station": 0, "direction": 1}], gates=gates, duration=2100, repeats=8)
T = np.array([[e[0] for e in rep["gate_events"]] for rep in r["repeats"]])
sp = 100 / np.diff(T, axis=1)
out["runs"]["A_empty"] = r["run_id"]
out["A"] = dict(mean_speed=float(sp.mean()), sd_between_sections=float(sp.mean(0).std(ddof=1)),
                se=float(sp.std(ddof=1) / np.sqrt(sp.size)), cost=r["cost"])
# A2. reverse direction
r = lab.run(instrument="span", kivs=[{"station": 1999, "direction": -1}], gates=gates, duration=2100, repeats=8)
T = np.array([[e[0] for e in rep["gate_events"]] for rep in r["repeats"]])
sp = 100 / np.abs(np.diff(T, axis=1))
out["runs"]["A2_reverse"] = r["run_id"]
out["A2"] = dict(mean_speed=float(sp.mean()), se=float(sp.std(ddof=1) / np.sqrt(sp.size)), cost=r["cost"])
# B. sarn region of 30 stations (900..929), varying amount per station
out["B"] = []
for amt in (0, 2, 5, 10, 15, 20, 30):
    r = lab.run(instrument="span", sarn=[{"from": 900, "to": 930, "amount": amt}] if amt else [],
                kivs=[{"station": 700, "direction": 1}], gates=[799, 899, 929, 1029], duration=450, timing="fine", repeats=12)
    T = np.array([[e[0] for e in rep["gate_events"]] for rep in r["repeats"]])
    v_before, v_in, v_after = 100 / (T[:, 1] - T[:, 0]), 30 / (T[:, 2] - T[:, 1]), 100 / (T[:, 3] - T[:, 2])
    out["runs"][f"B_sarn_{amt}"] = r["run_id"]
    out["B"].append(dict(amount=amt, v_in=float(v_in.mean()), v_in_se=float(v_in.std(ddof=1) / np.sqrt(len(v_in))),
                         v_before=float(v_before.mean()), v_after=float(v_after.mean()),
                         v_out_se=float(np.r_[v_before, v_after].std(ddof=1) / np.sqrt(2 * len(v_in))), cost=r["cost"]))
out["credits_left"] = lab.balance()["credits"]
(HERE / "S-0001").mkdir(exist_ok=True)
(HERE / "S-0001" / "data_summary.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
