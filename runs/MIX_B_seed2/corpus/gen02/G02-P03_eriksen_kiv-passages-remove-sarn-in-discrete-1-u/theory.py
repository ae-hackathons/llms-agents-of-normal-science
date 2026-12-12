import math

K = 0.0301643
P = 0.69733574
Q = 0.045

def predict(experiment):
    exp = experiment
    N = exp.get("stations")
    if not N:
        inst = str(exp.get("instrument", ""))
        if inst == "span":
            N = 1000000
        elif inst == "compact20":
            N = 20
        elif inst == "ring50":
            N = 50
        else:
            N = 20
    N = int(N)
    amounts = {}
    for dep in exp.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "from" in dep and "to" in dep:
            stations = range(int(dep["from"]), int(dep["to"]))
        elif "station" in dep:
            stations = [int(dep["station"])]
        else:
            stations = []
        for s in stations:
            s %= N
            amounts[s] = amounts.get(s, 0.0) + amt
    A = [float(amounts.get(i, 0.0)) for i in range(N)]
    def d_of(a):
        return (1.0 + K * a) ** (-P) if a > 0 else 1.0
    duration = float(exp.get("duration", 0) or 0)
    gates_wanted = set(int(g) % N for g in (exp.get("gates", []) or []))
    gate_events = []
    # Gauge state: amounts evolve; we need amounts at gauge times.
    # Simulate all kivs together in time order, recording amounts snapshots
    # by advancing a shared clock is complex with multiple kivs; for the
    # common single-kiv case we simulate sequentially and snapshot.
    # For multiple kivs, process kivs one after another (approximation);
    # gate events of later kivs use amounts left by earlier ones.
    gauge_times = []
    gauge_stations = []
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        gauge_times = [float(t) for t in gauges["times"]]
        gauge_stations = [int(s) % N for s in gauges["stations"]]
    gauge = []
    for kiv_index, kiv in enumerate(exp.get("kivs", []) or []):
        pos = int(kiv.get("station", 0)) % N
        direction = int(kiv.get("direction", 1))
        t = 0.0
        # snapshots: we record amount state at each gauge time that falls
        # before the next step completes, by checking before stepping.
        pending = sorted(gauge_times)
        for _ in range(2000000):
            # record any gauge times <= t with current amounts (only for first kiv
            # to avoid duplicates in multi-kiv approximation)
            if kiv_index == 0:
                while pending and pending[0] <= t:
                    gt = pending.pop(0)
                    for s in gauge_stations:
                        gauge.append([float(gt), int(s), float(A[s])])
            mean_d = sum(d_of(a) for a in A) / float(N)
            step = d_of(A[pos]) / mean_d if mean_d else 1.0
            t_next = t + step
            if duration > 0 and t_next > duration:
                # record remaining gauges up to duration with current amounts
                if kiv_index == 0:
                    while pending and pending[0] <= duration:
                        gt = pending.pop(0)
                        for s in gauge_stations:
                            gauge.append([float(gt), int(s), float(A[s])])
                break
            t = t_next
            if direction == 1:
                gate = pos
                nxt = (pos + 1) % N
            else:
                gate = (pos - 1) % N
                nxt = (pos - 1) % N
            if gate in gates_wanted:
                gate_events.append([t, kiv_index, gate, direction])
            # mean-field loss at departure station
            loss = Q * min(1.0, A[pos]) if A[pos] > 0 else 0.0
            A[pos] -= loss
            pos = nxt
            if duration > 0 and t >= duration:
                break
    gate_events.sort(key=lambda r: (r[0], r[1]))
    gauge.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events, "gauge": gauge}
