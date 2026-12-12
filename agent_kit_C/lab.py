"""Client for the laboratory. See LAB_MANUAL.md.

Reads LAB_URL (default http://127.0.0.1:8765) and LAB_TOKEN from the environment.

Usage:
    import lab
    lab.instruments()
    lab.quote(instrument="span", kivs=[{"station": 0, "direction": 1}], gates=[199], duration=500)
    data = lab.run(instrument="span", kivs=[{"station": 0, "direction": 1}], gates=[199], duration=500)
    lab.balance()
    lab.data("run_ab12cd34ef56")
    lab.propose_instrument(name="my_instrument", stations=1000, window=None, max_sarn_total=2000,
                           max_sarn_per_station=40, max_kivs=50, max_gates=20, max_duration=20000,
                           precision=1.0, quote_only=True)
"""
import json
import os
import urllib.request

URL = os.environ.get("LAB_URL", "http://127.0.0.1:8765")
TOKEN = os.environ.get("LAB_TOKEN", "")


def _call(path, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    req = urllib.request.Request(URL + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}")


def instruments():
    """Public list of instruments, their limits, measurement tiers and the cost rule."""
    return _call("/instruments")


def quote(**experiment):
    """Cost of an experiment. Nothing is run or charged."""
    return _call("/quote", experiment)


def run(**experiment):
    """Run an experiment and pay for it. Returns the data and a public run_id."""
    return _call("/run", dict(experiment, token=TOKEN))


def balance():
    return _call(f"/balance?token={TOKEN}")  # credits left in your generation's shared budget


def data(run_id):
    """Fetch the public record of any past run, yours or another paper's."""
    return _call(f"/data/{run_id}")


def propose_instrument(**spec):
    """Ask for a new instrument to be built. Pass quote_only=True to see the cost first."""
    return _call("/propose_instrument", dict(spec, token=TOKEN))
