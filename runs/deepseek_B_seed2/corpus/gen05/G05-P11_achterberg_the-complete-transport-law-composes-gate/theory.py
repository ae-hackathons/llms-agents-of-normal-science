import heapq
import random
_A = 33.0388
_P = 0.69538
def _m(a):
    if a <= 0.0: return 1.0
    return (1.0 + a / _A) ** (-_P)
def _p(s, Ainf=0.0478, B=1.0):
    if s <= 0.0: return 0.0
    return Ainf * s / (s + B)
def _mkfield(N, sarn):
    sig = {}
    for dep in sarn or []:
        if 'station' in dep:
            s = int(dep['station']) % N
            sig[s] = sig.get(s, 0.0) + float(dep['amount'])
        else:
            a = int(dep['from']); b = int(dep['to']); amt = float(dep['amount'])
            for s in range(a, b):
                ss = s % N
                sig[ss] = sig.get(ss, 0.0) + amt
    return {k: v for k, v in sig.items() if abs(v) > 1e-12}
def _run(N, init, kivs, gates, times, duration, tau, rng, carry_from='gate'):
    sig = dict(init)
    ssum = sum(_m(v) for v in sig.values()); nt = len(sig)
    gs = set(gates); ev = []; seq = 0
    def _ks(k):
        if isinstance(k, dict): return int(k['station']), int(k['direction'])
        return int(k[0]), int(k[1])
    kv = [{'s': _ks(k)[0] % N, 'd': 1 if _ks(k)[1] == 1 else -1} for k in kivs]
    def sched(i, t):
        nonlocal seq
        heapq.heappush(ev, (t, seq, 'd', i)); seq += 1
    for i in range(len(kv)): sched(i, 0.0)
    ts = sorted(t for t in set(times) if t <= duration + 1e-9)
    snap = {}; idxt = 0; ge = []
    while ev:
        t, _, kind, pay = heapq.heappop(ev)
        if t > duration + 1e-9: break
        while idxt < len(ts) and ts[idxt] < t - 1e-12:
            snap[ts[idxt]] = dict(sig); idxt += 1
        if kind == 'd':
            i = pay; k = kv[i]; s = k['s']
            M = (N - nt + ssum) / N
            hop = _m(sig.get(s, 0.0)) / M; tarr = t + hop
            g = s if k['d'] == 1 else (s - 1) % N
            if g in gs and tarr <= duration + 1e-9: ge.append([tarr, i, g, k['d']])
            v = sig.get(s, 0.0)
            if v >= 1.0 and rng.random() < _p(v):
                nv = v - 1.0
                if nv <= 1e-12:
                    ssum -= _m(v); sig.pop(s, None); nt -= 1
                else:
                    ssum += _m(nv) - _m(v); sig[s] = nv
                tref = tarr if carry_from == 'gate' else t
                heapq.heappush(ev, (tref + tau, seq, 'c', (i,))); seq += 1
            heapq.heappush(ev, (tarr, seq, 'a', i)); seq += 1
        elif kind == 'a':
            i = pay; kv[i]['s'] = (kv[i]['s'] + kv[i]['d']) % N; sched(i, t)
        else:
            i = pay[0]; st = kv[i]['s']; v = sig.get(st, 0.0)
            if st in sig:
                ssum += _m(v + 1.0) - _m(v)
            else:
                ssum += _m(1.0); nt += 1
            sig[st] = v + 1.0
    while idxt < len(ts):
        snap[ts[idxt]] = dict(sig); idxt += 1
    return snap, ge
def predict(experiment):
    N = int(experiment.get('stations', 10))
    init = _mkfield(N, experiment.get('sarn', []) or [])
    kivs = experiment.get('kivs', []) or []
    gates = experiment.get('gates', []) or []
    dur = float(experiment.get('duration', 0.0) or 0.0)
    g = experiment.get('gauges', {}) or {}
    gst = [int(s) % N for s in (g.get('stations', []) or [])]
    gts = [float(t) for t in (g.get('times', []) or [])]
    nens = 300; acc = {}
    gsum = {}; gcnt = {}
    for e in range(nens):
        rng = random.Random(1000003 + e)
        snap, ge = _run(N, init, kivs, gates, gts, dur, 5.50, rng)
        for t in gts:
            acc.setdefault(t, {})
            field = snap.get(t, {})
            for st in gst: acc[t][st] = acc[t].get(st, 0.0) + field.get(st, 0.0)
        seen = {}
        for ev in ge:
            key = (ev[1], ev[2], ev[3])
            k = (key, seen.get(key, 0)); seen[key] = seen.get(key, 0) + 1
            gsum[k] = gsum.get(k, 0.0) + ev[0]
            gcnt[k] = gcnt.get(k, 0) + 1
    gate_all = [[gsum[k] / gcnt[k], k[0][0], k[0][1], k[0][2]] for k in gsum]
    gate_all.sort(key=lambda r: r[0])
    gout = [[t, st, acc[t].get(st, 0.0) / nens] for t in gts for st in gst]
    return {'gate_events': gate_all, 'gauge': gout}
