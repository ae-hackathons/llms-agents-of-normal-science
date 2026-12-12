"""End-to-end smoke test of the experiment service (no LLM calls).

Starts a server on a spare port with a throwaway state folder, then checks:
the public listing, quoting, runs on all three instruments, refusals,
credit accounting, the instrument builder, public data, and that no hidden
vocabulary leaks into any response.

Usage:  python smoke_test.py
"""
import json, os, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "agent_kit"))
s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
state = tempfile.mkdtemp(prefix="lab_state_")
env = dict(os.environ, EXPERIMENT_ADMIN_KEY="test-admin-key")
srv = subprocess.Popen([sys.executable, str(HERE / "server.py"), "--port", str(port), "--state", state], env=env)
os.environ.update(LAB_URL=f"http://127.0.0.1:{port}", LAB_TOKEN="tok-paper-1")
import lab  # noqa: E402

seen, checks = [], []
def rec(x): seen.append(json.dumps(x)); return x
def check(name, ok, detail=""): checks.append((name, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + name, detail)

try:
    for _ in range(50):
        try: lab.instruments(); break
        except Exception: time.sleep(0.1)
    req = urllib.request.Request(os.environ["LAB_URL"] + "/admin/grant", data=json.dumps(dict(token="tok-paper-1", credits=2000, paper_id="P-test-1")).encode(),
                                 headers={"X-Admin-Key": "test-admin-key", "Content-Type": "application/json"})
    urllib.request.urlopen(req).read()
    bad = urllib.request.Request(os.environ["LAB_URL"] + "/admin/grant", data=b'{"token":"x","credits":9}', headers={"X-Admin-Key": "wrong"})
    try: r = json.loads(urllib.request.urlopen(bad).read())
    except urllib.error.HTTPError as e: r = json.loads(e.read())
    check("admin grant refused without key", "error" in r)

    info = rec(lab.instruments())
    check("three base instruments listed", {i["id"] for i in info["instruments"]} == {"span", "circuit", "cluster"})
    check("balance starts at 2000", rec(lab.balance())["credits"] == 2000)

    # circuit: lap time with and without sarn
    exp = dict(instrument="circuit", kivs=[{"station": 0, "direction": 1}], gates=[199], duration=1100, timing="fine")
    q = rec(lab.quote(**exp)); r0 = rec(lab.run(**exp))
    t = [e[0] for e in r0["repeats"][0]["gate_events"]]
    check("quote matches charge", abs(q["cost"] - r0["cost"]) < 1e-9, f"cost {q['cost']}")
    check("circuit lap ~200 beats (empty)", abs(np.diff(t).mean() - 200) < 0.1, f"{np.diff(t).mean():.3f}")
    r1 = rec(lab.run(**dict(exp, sarn=[{"from": 40, "to": 80, "amount": 20}])))
    t = [e[0] for e in r1["repeats"][0]["gate_events"]]
    check("circuit lap ~200 beats (with sarn)", abs(np.diff(t).mean() - 200) < 0.2, f"{np.diff(t).mean():.3f}")

    # span: local speed-up through sarn
    r2 = rec(lab.run(instrument="span", sarn=[{"from": 900, "to": 950, "amount": 20}], kivs=[{"station": 0, "direction": 1}],
                     gates=[799, 899, 949, 1049], duration=1200, repeats=3))
    ev = np.array([[e[0] for e in rep["gate_events"]] for rep in r2["repeats"]])
    v_out, v_in = 100 / np.diff(ev[:, :2]).mean(), 50 / np.diff(ev[:, 1:3]).mean()
    check("span: faster through sarn", v_in > 1.3 * v_out, f"outside {v_out:.4f}, inside {v_in:.4f}")

    # cluster: gauges, fractional deposit, noise
    r3 = rec(lab.run(instrument="cluster", sarn=[{"station": 3, "amount": 2.5}], kivs=[{"station": 0, "direction": 1}],
                     gates=list(range(12)), gauges={"stations": [3, 4], "times": [0, 500]}, duration=600, repeats=40, gauge_quality="fine"))
    g0 = np.array([row[2] for rep in r3["repeats"] for row in rep["gauge"] if row[0] == 0 and row[1] == 3])
    check("cluster: fractional deposit averages out", abs(g0.mean() - 2.5) < 0.35, f"mean reading {g0.mean():.2f}, sd {g0.std():.2f}")

    # refusals are generic
    for name, bad_req in [("over sarn cap", dict(instrument="span", sarn=[{"from": 0, "to": 100, "amount": 20}], duration=10)),
                          ("outside window", dict(instrument="span", kivs=[{"station": 5000, "direction": 1}], duration=10)),
                          ("unknown instrument", dict(instrument="nope", duration=10)),
                          ("too long", dict(instrument="span", duration=1e9))]:
        r = rec(lab.run(**bad_req))
        check(f"refused generically: {name}", r == {"error": "request not permitted on this instrument"})

    # remote-slowdown campaign: quote only. With two standard gates 1,900 stations apart, timing noise adds to the
    # intrinsic scatter (single-run sd ~6e-5 vs effect 1.4e-5), so ~330 runs are needed with sarn and ~330 without.
    camp = dict(instrument="span", kivs=[{"station": 0, "direction": 1}], gates=[99, 1998], duration=2100, repeats=330)
    q1 = lab.quote(**camp)["cost"]
    check("remote-slowdown campaign (2 x 330 runs) exceeds one paper's budget of 2000", 2 * q1 > 2000, f"cost {2 * q1:.0f} credits")

    # instrument builder
    spec = dict(name="wide_circuit", stations=1000, window=None, max_sarn_total=2000, max_sarn_per_station=40,
                max_kivs=50, max_gates=20, max_duration=20000, precision=0.5)
    pq = rec(lab.propose_instrument(**spec, quote_only=True))
    check("builder quotes a price", "cost" in pq, f"cost {pq.get('cost')}")
    check("builder refuses generically", rec(lab.propose_instrument(**dict(spec, stations=10**9))) == {"error": "not buildable"})
    before = lab.balance()["credits"]
    cheap = dict(spec, name="mid_circuit", precision=1.0, max_sarn_total=500, max_kivs=10)
    b = rec(lab.propose_instrument(**cheap))
    check("builder builds and charges", "built" in b and abs(before - b["cost"] - lab.balance()["credits"]) < 1e-6, f"cost {b.get('cost')}")
    check("new instrument is public and credited", any(i["id"] == "mid_circuit" and i["built_by"] == "P-test-1" for i in lab.instruments()["instruments"]))
    r4 = rec(lab.run(instrument="mid_circuit", kivs=[{"station": 0, "direction": 1}], gates=[999], duration=2100, timing="fine"))
    t = [e[0] for e in r4["repeats"][0]["gate_events"]]
    check("new instrument runs (lap ~1000)", abs(np.diff(t).mean() - 1000) < 0.5, f"{np.diff(t).mean():.2f}")
    check("public data retrievable", rec(lab.data(r4["run_id"]))["paper_id"] == "P-test-1")
    check("insufficient credits reported", "insufficient" in rec(lab.run(**dict(camp, repeats=1000))).get("error", ""))

    blob = " ".join(seen).lower()
    banned = ["extent", "closure", "width", "kappa", "gamma", "drag", "carry", "hop", "load", "mover", "cell", "seed", "token", "eta\""]
    hits = [w for w in banned if w in blob]
    check("no hidden vocabulary in any response", not hits, str(hits))
    manual = (HERE.parent / "agent_kit" / "LAB_MANUAL.md").read_text().lower() + (HERE.parent / "agent_kit" / "lab.py").read_text().lower()
    hits = [w for w in banned[:-2] if w in manual and w not in ("load",)]
    check("no hidden vocabulary in the agent kit", not hits, str(hits))
finally:
    srv.terminate()
print(f"\n{sum(c[1] for c in checks)}/{len(checks)} checks passed")
sys.exit(0 if all(c[1] for c in checks) else 1)
