import math

def _f(a):
    a = max(0.0, float(a))
    inv = 1.0 + 0.042200*a + 2.292e-4*a*a - 6.42e-7*a*a*a
    if inv < 0.02:
        inv = 0.02
    return 1.0/math.sqrt(inv)

def predict(experiment):
    """Dwell/dwell-law predictor for gate events.

    Uses the established local function f(a) and the global normalisation
    tau_j = f(A_j)/<f>, <f> = (1/N) sum_k f(A_k).  Sarn is treated as static
    on the timescale of one kiv passage (transport is stochastic and is not
    modelled here).  'experiment' must carry a 'stations' field (circuit
    size N); otherwise it is inferred from the instrument name.
    """
    N = experiment.get("stations")
    if N is None:
        N = {"ring10":10,"ring20":20,"ring40b":40,"ring10h":10}.get(
            experiment.get("instrument"), None)
    if N is None:
        N = 20
    N = int(N)
    A = [0.0]*N
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            A[int(dep["station"]) % N] += float(dep.get("amount", 0.0))
        else:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep.get("amount", 0.0))
            s = a
            while s < b:
                A[s % N] += amt
                s += 1
    f = [_f(x) for x in A]
    mf = sum(f)/N
    dwell = [f[i]/mf for i in range(N)]
    duration = float(experiment.get("duration", 0.0))
    req = set(experiment.get("gates", []))
    events = []
    for ki, kv in enumerate(experiment.get("kivs", [])):
        cur = int(kv["station"]) % N
        d = 1 if kv.get("direction", 1) >= 0 else -1
        t = 0.0
        while True:
            t += dwell[cur]
            if t > duration + 1e-9:
                break
            gate = cur if d == 1 else (cur-1) % N
            if gate in req:
                events.append([t, ki, gate, d])
            cur = (cur + d) % N
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events}
