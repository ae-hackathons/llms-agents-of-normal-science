import heapq

# Local transit-time function g(s)=t(s)/t(0) (departure-only optics, G01-P03/P04).
# Monotone rational-cubic fit to the measured 0<=s<=40 table (rms 4e-4).
_A, _B, _C = 2.09745116e-02, -8.39475126e-05, 5.08848809e-07

def _g(s):
    s = max(0.0, float(s))
    v = 1.0 + _A*s + _B*s*s + _C*s*s*s
    if v < 1e-4:
        v = 1e-4
    return 1.0/v

P_TRANS = 0.044
KICK = 6

def _size(experiment, stations):
    if stations is not None:
        return int(stations)
    N = experiment.get('stations')
    if N is not None:
        return int(N)
    return {'span': 1000000, 'circuit': 200, 'cluster': 12}.get(experiment.get('instrument'), 12)

def _sarn_map(sarn, N):
    d = {}
    for dep in sarn or []:
        amt = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            s = int(dep['station']) % N
            d[s] = d.get(s, 0.0) + amt
        else:
            a = int(dep['from']); b = int(dep['to'])
            for s in range(a, b):
                d[s % N] = d.get(s % N, 0.0) + amt
    return d

def predict(experiment, stations=None):
    N = _size(experiment, stations)
    sarn = {s: v for s, v in _sarn_map(experiment.get('sarn', []), N).items() if v != 0.0}
    g0 = _g(0.0)
    tot = N * g0
    for s, amt in sarn.items():
        tot += _g(amt) - g0
    dur = float(experiment.get('duration', 0.0))
    gates = experiment.get('gates')
    gset = set(int(g) % N for g in gates) if gates else None
    gq = experiment.get('gauges') or {}
    qstations = [int(s) % N for s in (gq.get('stations') or [])]
    qtimes = [float(t) for t in (gq.get('times') or [])]
    hist = {s: [(0.0, v)] for s, v in sarn.items()}
    tot_box = [tot]
    def set_sarn(s, val, t):
        old = sarn.get(s, 0.0)
        tot_box[0] += _g(val) - _g(old)
        if abs(val) < 1e-12:
            sarn.pop(s, None)
        else:
            sarn[s] = val
        hist.setdefault(s, [(0.0, old)]).append((t, val))
    def dwell(s):
        return (N / tot_box[0]) * _g(sarn.get(s, 0.0))
    heap = []
    seq = [0]
    def push(t, kind, payload):
        heapq.heappush(heap, (t, seq[0], kind, payload)); seq[0] += 1
    for k, kiv in enumerate(experiment.get('kivs', []) or []):
        s0 = int(kiv['station']) % N
        dr = 1 if int(kiv['direction']) == 1 else -1
        push(0.0, 'arrive', (k, s0, dr, None, None))
    for st in qstations:
        for tt in qtimes:
            push(tt, 'gauge', (st, tt))
    gate_events = []
    gauge_rows = {}
    steps = 0
    while heap:
        t, _, kind, pay = heapq.heappop(heap)
        if kind == 'gauge':
            st, tt = pay
            if tt > dur + 1e-12:
                continue
            h = hist.get(st)
            val = 0.0
            if h:
                lo, hi = 0, len(h)
                while lo < hi:
                    mid = (lo + hi) // 2
                    if h[mid][0] <= tt + 1e-12:
                        lo = mid + 1
                    else:
                        hi = mid
                val = h[lo-1][1] if lo > 0 else 0.0
            gauge_rows[(tt, st)] = val
        else:
            if t > dur + 1e-12:
                continue
            k, s, dr, carried, target = pay
            if carried is not None and s == target:
                set_sarn(s, sarn.get(s, 0.0) + carried, t)
                carried = None
            d = dwell(s)
            td = t + d
            if td > dur + 1e-12:
                continue
            gate = s if dr == 1 else (s - 1) % N
            if gset is None or gate in gset:
                gate_events.append([td, k, gate, dr])
            if carried is None:
                amt = sarn.get(s, 0.0)
                if amt > 0.0:
                    c = P_TRANS * min(1.0, amt)
                    if c > 0.0:
                        set_sarn(s, amt - c, td)
                        carried = c
                        target = (s + KICK * dr) % N
            steps += 1
            if steps > 4000000:
                break
            push(td, 'arrive', (k, (s + dr) % N, dr, carried, target))
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    out_g = []
    for st in qstations:
        for tt in qtimes:
            out_g.append([tt, st, gauge_rows.get((tt, st), sarn.get(st, 0.0))])
    return {"gate_events": gate_events, "gauge": out_g}
