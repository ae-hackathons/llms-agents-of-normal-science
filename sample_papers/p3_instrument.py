"""Instrument proposal and commissioning behind sample paper S-0003 (lab client only).
Usage: LAB_TOKEN=tok-S3 python p3_instrument.py
"""
import json, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent_kit"))
import lab

spec = dict(name="longbase", stations=100_000, window=[0, 5000], max_sarn_total=10_000, max_sarn_per_station=40,
            max_kivs=10, max_gates=30, max_duration=6000, precision=1.0)
out = dict(spec=spec, quote=lab.propose_instrument(**spec, quote_only=True)["cost"])
out["quote_at_precision_0.5"] = lab.propose_instrument(**dict(spec, precision=0.5), quote_only=True)["cost"]
b = lab.propose_instrument(**spec)
out["built"] = "built" in b
exp = dict(instrument="longbase", kivs=[{"station": s, "direction": 1} for s in range(5)], gates=[99, 4898], duration=5100, repeats=6)
out["commissioning_quote"] = lab.quote(**exp)["cost"]
r = lab.run(**exp)
v = []
for rep in r["repeats"]:
    t = {}
    for time, kiv, gate, _ in rep["gate_events"]:
        t.setdefault(kiv, {})[gate] = time
    v += [4799 / (t[k][4898] - t[k][99]) for k in t]
v = np.array(v)
out["commissioning"] = dict(run_id=r["run_id"], n=len(v), mean_speed=float(v.mean()), sd=float(v.std(ddof=1)),
                            se=float(v.std(ddof=1) / np.sqrt(len(v))), cost=r["cost"])
out["credits_left"] = lab.balance()["credits"]
(HERE / "S-0003" / "instrument.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
