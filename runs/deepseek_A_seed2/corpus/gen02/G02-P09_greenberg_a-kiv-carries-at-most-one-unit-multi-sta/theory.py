import numpy as np

# Community crossing law: T(s) = w(s)/wbar, w = (1 + a s)^(-gamma)
A = 0.0297
GAMMA = 0.705

# Per-passage transport probability for an EMPTY-HANDED kiv (G02-P07)
P_INF = 0.0527
C = 1.25


def p_transport(s):
    # per-passage removal probability for an empty-handed kiv at amount s
    s = np.asarray(s, dtype=float)
    p = P_INF * s / (s + C)
    return np.where(s >= 1.0, p, 0.0)


def block_pickup_probability(s, L):
    # probability a kiv removes at least one unit crossing L consecutive
    # loaded stations (capacity one unit per kiv): 1-(1-p)^L
    p = float(p_transport(s))
    return 1.0 - (1.0 - p) ** L


def predict(experiment):
    # noise-free gate records; transport is stochastic and not included
    N = int(experiment['stations'])
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get('sarn', []):
        if 'station' in dep:
            sarn[int(dep['station']) % N] += dep['amount']
        else:
            for st in range(int(dep['from']), int(dep['to'])):
                sarn[st % N] += dep['amount']
    w = np.power(1.0 + A * sarn, -GAMMA)
    wbar = float(np.mean(w))
    T = w / wbar
    gates = set(int(g) for g in experiment.get('gates', []))
    dur = float(experiment['duration'])
    events = []
    for kid, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % N
        d = int(kiv['direction'])
        gate = (pos - 1) % N if d == 1 else pos
        t = 0.0
        while True:
            if d == 1:
                nxt = (gate + 1) % N
                station = nxt
            else:
                nxt = (gate - 1) % N
                station = gate % N
            t += T[station]
            gate = nxt
            if t > dur:
                break
            if gate in gates:
                events.append([float(t), kid, int(gate), int(d)])
    events.sort(key=lambda e: e[0])
    return {'gate_events': events}
