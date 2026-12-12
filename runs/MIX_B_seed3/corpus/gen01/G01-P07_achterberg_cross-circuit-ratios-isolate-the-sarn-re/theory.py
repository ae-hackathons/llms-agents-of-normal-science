K = 0.03006
P = 0.69919

def _s(amount):
    return (1.0 + K * float(amount)) ** (-P)

def predict(experiment):
    n = int(experiment.get('stations') or 64)
    loads = {}
    for item in experiment.get('sarn') or []:
        amount = float(item.get('amount', 0.0))
        if 'station' in item:
            st = int(item['station']) % n
            loads[st] = loads.get(st, 0.0) + amount
        elif 'from' in item and 'to' in item:
            st = int(item['from'])
            stop = int(item['to'])
            guard = 0
            while st != stop and guard <= n:
                j = st % n
                loads[j] = loads.get(j, 0.0) + amount
                st += 1
                guard += 1
    mean_s = 1.0 + sum(_s(a) - 1.0 for a in loads.values()) / n
    events = []
    duration = float(experiment.get('duration', 4000.0))
    gates = set(int(g) % n for g in (experiment.get('gates') or []))
    min_step = min([_s(a) / mean_s for a in loads.values()] + [1.0 / mean_s])
    max_steps = max(10, int(duration / min_step) + 2) if duration > 0 else 0
    for k, kiv in enumerate(experiment.get('kivs') or []):
        st = int(kiv['station']) % n
        direction = int(kiv['direction'])
        t = 0.0
        for _ in range(max_steps):
            t += _s(loads.get(st, 0.0)) / mean_s
            if t > duration:
                break
            nxt = (st + direction) % n
            gate = st if direction == 1 else nxt
            if gate in gates:
                events.append([t, k, gate, direction])
            st = nxt
    events.sort(key=lambda x: x[0])
    result = {'gate_events': events}
    gauges = experiment.get('gauges') or {}
    if gauges.get('stations') and gauges.get('times'):
        result['gauge'] = [[float(t), int(st) % n, float(loads.get(int(st) % n, 0.0))]
                           for t in gauges['times'] for st in gauges['stations']]
    return result
