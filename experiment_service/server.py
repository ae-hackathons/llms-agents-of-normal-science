"""Experiment service: the only door between scientist agents and the hidden universe.

Runs as its own process on 127.0.0.1. Agents talk to it over HTTP with a
per-paper token (see ../agent_kit/lab.py). It hides everything about the
simulator: agents see neutral names (station, sarn, kiv, gate, gauge), noisy
measurements, credit costs and public instrument limits, and nothing else.

THIS FILE AND ../universe_sim MUST NEVER BE VISIBLE TO SCIENTIST AGENTS.

Endpoints
  GET  /instruments               public list of instruments, limits, cost rules
  POST /quote                     cost of an experiment, nothing is run
  POST /run                       run an experiment, charge credits, return data
  POST /propose_instrument        instrument builder: build a new instrument
  GET  /balance?token=...         credits left
  GET  /data/<run_id>             public record of a past run
  POST /admin/grant               (harness only, needs X-Admin-Key) create a paper budget

Usage:
    EXPERIMENT_ADMIN_KEY=... python server.py [--port 8765] [--state DIR]
"""
from __future__ import annotations

import argparse
import json
import math
import os
import secrets
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "universe_sim"))
from universe import Universe  # noqa: E402

# ---- public measurement tiers: name -> (noise sigma, cost multiplier)
TIMING = {"coarse": (0.5, 0.3), "standard": (0.05, 1.0), "fine": (0.005, 4.0)}
GAUGE = {"coarse": (1.0, 0.3), "standard": (0.4, 1.0), "fine": (0.1, 4.0)}
MAX_KIV_TIME = 1_000_000      # sum over kivs of duration, per repeat
MAX_GAUGE_READINGS = 2000     # stations x times, per repeat
MAX_REPEATS = 1000
DENIED = {"error": "request not permitted on this instrument"}
NOT_BUILDABLE = {"error": "not buildable"}

BASE_INSTRUMENTS = [
    dict(id="span", stations=1_000_000, window=[0, 2000], max_sarn_total=1000, max_sarn_per_station=30,
         max_kivs=5, max_gates=25, max_duration=4000, precision=1.0, built_by=None),
    dict(id="circuit", stations=200, window=None, max_sarn_total=5000, max_sarn_per_station=40,
         max_kivs=150, max_gates=20, max_duration=20000, precision=1.0, built_by=None),
    dict(id="cluster", stations=12, window=None, max_sarn_total=60, max_sarn_per_station=8,
         max_kivs=3, max_gates=12, max_duration=50000, precision=1.0, built_by=None),
]


def base_cost(inst, mode="ab"):
    if mode == "c":  # Condition C (Amendment 3): smaller instruments cost more per repeat
        return round(max(1.0, math.sqrt(2000 / inst["stations"])) / inst["precision"], 3)
    return round((0.1 + 0.15 * math.log10(inst["stations"])) / inst["precision"], 3)


def build_cost(N, size, inst, prec, mode="ab"):
    if mode == "c":  # Condition C: building a small instrument is a deliberate, expensive bet
        return round(100 + 3000 * math.sqrt(200 / N) + size / 20 + inst["max_sarn_total"] / 20 + 2 * inst["max_kivs"]
                     + 300 * (1 / prec**2 - 1), 1)
    return round(100 + 40 * math.log10(N) + size / 20 + inst["max_sarn_total"] / 20 + 2 * inst["max_kivs"]
                 + 300 * (1 / prec**2 - 1), 1)


class Denied(Exception):
    pass


class Lab:
    def __init__(self, state_dir: Path, start_instruments=None, mode="ab"):
        self.mode = mode
        self.dir = state_dir
        (self.dir / "public_runs").mkdir(parents=True, exist_ok=True)
        (self.dir / "private").mkdir(exist_ok=True)
        self.lock = threading.Lock()
        self.inst_path, self.ledger_path = self.dir / "instruments.json", self.dir / "private" / "ledger.json"
        start = set(start_instruments) if start_instruments else {i["id"] for i in BASE_INSTRUMENTS}
        self.instruments = json.loads(self.inst_path.read_text()) if self.inst_path.exists() else {
            i["id"]: i for i in BASE_INSTRUMENTS if i["id"] in start}
        self.ledger = json.loads(self.ledger_path.read_text()) if self.ledger_path.exists() else {}
        self._save()

    def _save(self):  # atomic replace, so readers never see a half-written file (Amendment 3 fix)
        for path, obj in ((self.inst_path, self.instruments), (self.ledger_path, self.ledger)):
            tmp = path.with_suffix(".tmp")
            tmp.write_text(json.dumps(obj, indent=1))
            os.replace(tmp, path)

    # ------------------------------------------------------------ public views
    def public_instruments(self):
        out = []
        for i in self.instruments.values():
            d = dict(i)
            d["cost_per_repeat_base"] = base_cost(i, self.mode)
            if self.mode == "c" and i.get("window") is not None and i.get("built_by") is None:
                d.pop("stations")  # Condition C: the size of the system behind a windowed base instrument is not listed
            out.append(d)
        return dict(
            instruments=out,
            timing_tiers={k: dict(noise=v[0], cost_multiplier=v[1]) for k, v in TIMING.items()},
            gauge_tiers={k: dict(noise=v[0], cost_multiplier=v[1]) for k, v in GAUGE.items()},
            limits=dict(max_kiv_time=MAX_KIV_TIME, max_gauge_readings=MAX_GAUGE_READINGS, max_repeats=MAX_REPEATS),
            cost_rule=("cost = repeats * (base + 0.001*duration*(1 + 0.1*kivs) + 0.2*gates*timing_multiplier "
                       "+ 0.1*gauge_readings*gauge_multiplier); noise is multiplied by the instrument's precision"),
        )

    # ------------------------------------------------------------ validation
    def _check(self, req):
        try:
            inst = self.instruments[req["instrument"]]
            N, win = inst["stations"], inst["window"]
            lo, hi = (0, N) if win is None else win

            def ok_station(s):
                if not (isinstance(s, int) and lo <= s < hi):
                    raise Denied
                return s

            sarn = {}
            for item in req.get("sarn", []):
                amt = float(item["amount"])
                if not (amt >= 0 and math.isfinite(amt)):
                    raise Denied
                rng_ = range(item["from"], item["to"]) if "from" in item else [item["station"]]
                for s in rng_:
                    sarn[ok_station(s)] = sarn.get(s, 0.0) + amt
            if sarn and (max(sarn.values()) > inst["max_sarn_per_station"] or sum(sarn.values()) > inst["max_sarn_total"]):
                raise Denied
            kivs = [(ok_station(k["station"]), 1 if k["direction"] > 0 else -1) for k in req.get("kivs", [])]
            if len(kivs) > inst["max_kivs"]:
                raise Denied
            gates = sorted(set(req.get("gates", [])))
            for g in gates:
                ok_station(g)
                if win is not None and g + 1 >= hi:
                    raise Denied
            if len(gates) > inst["max_gates"]:
                raise Denied
            gz = req.get("gauges") or {}
            g_st = [ok_station(s) for s in gz.get("stations", [])]
            g_t = sorted(float(t) for t in gz.get("times", []))
            duration = float(req["duration"])
            if not (0 < duration <= inst["max_duration"]) or len(kivs) * duration > MAX_KIV_TIME:
                raise Denied
            if len(g_st) * len(g_t) > MAX_GAUGE_READINGS or any(not (0 <= t <= duration) for t in g_t):
                raise Denied
            repeats = int(req.get("repeats", 1))
            if not (1 <= repeats <= MAX_REPEATS):
                raise Denied
            timing, gq = req.get("timing", "standard"), req.get("gauge_quality", "standard")
            if timing not in TIMING or gq not in GAUGE:
                raise Denied
        except Denied:
            raise
        except Exception:
            raise Denied
        cost = repeats * (base_cost(inst, self.mode) + 0.001 * duration * (1 + 0.1 * len(kivs))
                          + 0.2 * len(gates) * TIMING[timing][1] + 0.1 * len(g_st) * len(g_t) * GAUGE[gq][1])
        norm = dict(instrument=inst["id"], sarn=[dict(station=s, amount=a) for s, a in sorted(sarn.items())],
                    kivs=[dict(station=s, direction=h) for s, h in kivs], gates=gates,
                    gauges=dict(stations=g_st, times=g_t), duration=duration, repeats=repeats,
                    timing=timing, gauge_quality=gq)
        return inst, norm, round(cost, 3)

    # ------------------------------------------------------------ actions
    def quote(self, req):
        _, norm, cost = self._check(req)
        return dict(cost=cost, request=norm)

    def _charge(self, token, cost):
        with self.lock:
            acct = self.ledger.get(token)
            if acct is None or str(token).startswith("pool::"):
                raise Denied
            if acct.get("pool"):  # Condition C: shared generation budget; the paper's own spend is tracked
                pool = self.ledger[acct["pool"]]
                if pool["credits"] < cost or acct.get("spent", 0.0) + cost > acct.get("cap", float("inf")):
                    return None
                pool["credits"] = round(pool["credits"] - cost, 3)
                acct["spent"] = round(acct.get("spent", 0.0) + cost, 3)
                self._save()
                return dict(acct, credits=pool["credits"])
            if acct["credits"] < cost:
                return None
            acct["credits"] = round(acct["credits"] - cost, 3)
            self._save()
            return acct

    def credits_left(self, token):
        acct = self.ledger.get(token)
        if acct is None or str(token).startswith("pool::"):
            return None
        return self.ledger[acct["pool"]]["credits"] if acct.get("pool") else acct["credits"]

    def run(self, req):
        inst, norm, cost = self._check(req)
        acct = self._charge(req.get("token"), cost)
        if acct is None:
            return dict(error="insufficient credits", cost=cost)
        seed = secrets.randbits(63)
        rng = np.random.default_rng(seed)
        N, prec = inst["stations"], inst["precision"]
        sig_t, sig_g = TIMING[norm["timing"]][0] * prec, GAUGE[norm["gauge_quality"]][0] * prec
        g_st = np.array(norm["gauges"]["stations"], dtype=np.int64)
        reps = []
        for r in range(norm["repeats"]):
            load = np.zeros(N, dtype=np.int64)
            for it in norm["sarn"]:  # amounts are realised as whole units at random, hiding granularity
                whole = math.floor(it["amount"])
                load[it["station"]] = whole + (rng.random() < it["amount"] - whole)
            u = Universe(N, load, seed=int(rng.integers(2**62)))
            for k in norm["kivs"]:
                u.add_mover(k["station"], k["direction"])
            rec = u.run(norm["duration"], detectors=norm["gates"], snapshot_times=norm["gauges"]["times"],
                        snapshot_cells=g_st if len(g_st) else np.zeros(0, dtype=np.int64))
            ev = [[round(t + sig_t * rng.standard_normal(), 5), k, b, h] for t, k, b, h in rec["crossings"]]
            ev.sort()
            gz = [[t, int(s), round(float(v + sig_g * rng.standard_normal()), 2)]
                  for t, vals in rec["snapshots"] for s, v in zip(g_st, vals)] if len(g_st) else []
            reps.append(dict(gate_events=ev, gauge=gz))
        run_id = "run_" + secrets.token_hex(6)
        public = dict(run_id=run_id, paper_id=acct.get("paper_id"), request=norm, cost=cost,
                      columns=dict(gate_events=["time", "kiv", "gate", "direction"], gauge=["time", "station", "reading"]),
                      repeats=reps)
        (self.dir / "public_runs" / f"{run_id}.json").write_text(json.dumps(public))
        with open(self.dir / "private" / "runs.jsonl", "a") as fh:
            fh.write(json.dumps(dict(run_id=run_id, seed=seed, token=req.get("token"), t=time.time())) + "\n")
        return dict(public, credits_left=acct["credits"])

    def propose(self, req):
        try:
            name = str(req["name"]).lower()
            if not (name.replace("_", "").isalnum() and 3 <= len(name) <= 30) or name in self.instruments:
                raise Denied
            N = int(req["stations"])
            win = req.get("window")
            if win is not None:
                win = [int(win[0]), int(win[1])]
            size = N if win is None else win[1] - win[0]
            prec = float(req.get("precision", 1.0))
            inst = dict(id=name, stations=N, window=win,
                        max_sarn_total=float(req["max_sarn_total"]), max_sarn_per_station=float(req["max_sarn_per_station"]),
                        max_kivs=int(req["max_kivs"]), max_gates=int(req["max_gates"]),
                        max_duration=float(req["max_duration"]), precision=prec)
            if not (4 <= N <= 5_000_000 and 2 <= size <= 5000 and (win is None or 0 <= win[0] < win[1] <= N)
                    and 0 <= inst["max_sarn_per_station"] <= 60 and 0 <= inst["max_sarn_total"] <= 20000
                    and 1 <= inst["max_kivs"] <= 200 and 1 <= inst["max_gates"] <= 60
                    and 1 <= inst["max_duration"] <= 100000 and 0.1 <= prec <= 1.0):
                raise Denied
        except Exception:
            return NOT_BUILDABLE
        cost = build_cost(N, size, inst, prec, self.mode)
        if req.get("quote_only"):
            return dict(cost=cost, instrument=inst)
        try:
            acct = self._charge(req.get("token"), cost)
        except Denied:
            return NOT_BUILDABLE
        if acct is None:
            return dict(error="insufficient credits", cost=cost)
        inst["built_by"] = acct.get("paper_id")
        with self.lock:
            self.instruments[name] = inst
            self._save()
        return dict(built=inst, cost=cost, credits_left=acct["credits"])

    def grant(self, token, credits, paper_id, pool=None, cap=None):
        with self.lock:
            self.ledger[token] = dict(credits=float(credits), paper_id=paper_id) if pool is None else \
                dict(pool="pool::" + pool, paper_id=paper_id, spent=0.0, **({"cap": float(cap)} if cap else {}))
            self._save()
        return dict(ok=True)

    def refund(self, token):  # Condition C: an attempt lost to an infrastructure error gives its spend back to the pool
        with self.lock:
            acct = self.ledger.get(token)
            if acct and acct.get("pool"):
                self.ledger[acct["pool"]]["credits"] = round(self.ledger[acct["pool"]]["credits"] + acct.get("spent", 0.0), 3)
                acct["refunded"], acct["spent"] = acct.get("spent", 0.0), 0.0
                self._save()
        return dict(ok=True)

    def set_pool(self, name, credits):
        with self.lock:
            self.ledger["pool::" + name] = dict(credits=float(credits))
            self._save()
        return dict(ok=True)


def make_handler(lab: Lab, admin_key: str):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, obj, code=200):
            body = json.dumps(obj).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _body(self):
            n = int(self.headers.get("Content-Length") or 0)
            return json.loads(self.rfile.read(n) or b"{}")

        def do_GET(self):
            u = urlparse(self.path)
            if u.path == "/instruments":
                return self._send(lab.public_instruments())
            if u.path == "/balance":
                left = lab.credits_left(parse_qs(u.query).get("token", [""])[0])
                return self._send(dict(credits=left) if left is not None else DENIED)
            if u.path.startswith("/data/"):
                rid = u.path.split("/")[-1]
                f = lab.dir / "public_runs" / f"{rid}.json"
                if rid.replace("_", "").isalnum() and f.exists():
                    return self._send(json.loads(f.read_text()))
            self._send(DENIED, 404)

        def do_POST(self):
            try:
                req = self._body()
                if self.path == "/quote":
                    return self._send(lab.quote(req))
                if self.path == "/run":
                    return self._send(lab.run(req))
                if self.path == "/propose_instrument":
                    return self._send(lab.propose(req))
                if self.path == "/admin/grant" and secrets.compare_digest(self.headers.get("X-Admin-Key", ""), admin_key):
                    return self._send(lab.grant(req["token"], req["credits"], req.get("paper_id"), req.get("pool"), req.get("cap")))
                if self.path == "/admin/refund" and secrets.compare_digest(self.headers.get("X-Admin-Key", ""), admin_key):
                    return self._send(lab.refund(req["token"]))
                if self.path == "/admin/pool" and secrets.compare_digest(self.headers.get("X-Admin-Key", ""), admin_key):
                    return self._send(lab.set_pool(req["name"], req["credits"]))
            except Denied:
                return self._send(DENIED)
            except Exception:
                return self._send(DENIED)
            self._send(DENIED, 404)

    return H


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--state", default=str(HERE / "state"))
    ap.add_argument("--instruments", default="span,circuit,cluster", help="base instruments available at the start")
    ap.add_argument("--mode", default="ab", choices=["ab", "c"], help="c = Condition C pricing and listings (Amendment 3)")
    args = ap.parse_args()
    key = os.environ.get("EXPERIMENT_ADMIN_KEY")
    if not key:
        sys.exit("Set EXPERIMENT_ADMIN_KEY")
    srv = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(Lab(Path(args.state), args.instruments.split(","), args.mode), key))
    print(f"experiment service on 127.0.0.1:{args.port}", flush=True)
    srv.serve_forever()
