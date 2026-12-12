K = 0.030132
P = 0.69857
R = 0.42

def _q(a):
    return 0.056 * a / (a + 5.0) if a > 0 else 0.0

def _phi(a):
    return (1.0 + K * max(a, 0.0)) ** (-P)

def predict(experiment):
    n = int(experiment['stations'])
    a = [0.0]*n
    for dep in experiment.get('sarn', []) or []:
        if 'station' in dep:
            a[int(dep['station']) % n] += float(dep['amount'])
        else:
            lo, hi = int(dep['from']), int(dep['to'])
            for s in range(lo, hi):
                a[s % n] += float(dep['amount'])
    mean0 = sum(_phi(x) for x in a)/n
    gates = set(int(g) for g in (experiment.get('gates', []) or []))
    duration = float(experiment.get('duration', 0) or 0)
    kivs = experiment.get('kivs', []) or []
    groups = {}
    order = []
    for ki, kiv in enumerate(kivs):
        key = (int(kiv['station']) % n, int(kiv['direction']))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(ki)
    events = []
    for key in order:
        s0, d = key
        members = groups[key]
        m = len(members)
        s = s0
        t = 0.0
        schedule = []
        while True:
            if t >= duration:
                break
            a_before = a[s]
            cap = m * _q(a_before)
            if cap > 1e-9:
                for j in range(8):
                    amt = cap * R * ((1.0-R)**j)
                    if amt > 1e-4:
                        schedule.append([t + 6.0 + 6.0*j, amt])
            tau_base = _phi(a_before)/mean0
            dep_amt = 0.0
            new_schedule = []
            for (tm, amt) in schedule:
                if t <= tm <= t + tau_base:
                    dep_amt += amt
                else:
                    new_schedule.append([tm, amt])
            schedule = new_schedule
            tau = _phi(a_before + dep_amt)/mean0 if dep_amt > 0 else tau_base
            a[s] = a_before - cap + dep_amt
            t_new = t + tau
            if t_new > duration:
                break
            gate = s if d == 1 else (s-1) % n
            if gate in gates:
                for ki in members:
                    events.append([t_new, ki, gate, d])
            t = t_new
            s = (s + d) % n
    events.sort(key=lambda e: (e[0], e[1]))
    return {'gate_events': events}
