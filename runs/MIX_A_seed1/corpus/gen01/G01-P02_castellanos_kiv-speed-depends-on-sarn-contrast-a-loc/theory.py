def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        inst = str(experiment.get("instrument",""))
        N = {"circuit":200,"cluster":12,"span":1000000}.get(inst,200)
    a = [0.0]*N
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount",0.0))
        if "station" in dep:
            a[int(dep["station"])%N] += amt
        elif "from" in dep and "to" in dep:
            lo=int(dep["from"]); hi=int(dep["to"])
            for s in range(lo,hi):
                a[s%N] += amt
    mean = sum(a)/N if N else 0.0
    k_neg = 0.018 if N <= 20 else 0.011
    k_pos = 0.019
    def tau_of(start_station):
        d = a[start_station] - mean
        k = k_pos if d >= 0 else k_neg
        v = 1.0 + k*d
        if v < 0.2:
            v = 0.2
        return 1.0/v
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    gate_events=[]
    for kiv_idx, kv in enumerate(experiment.get("kivs") or []):
        cur = int(kv.get("station",0)) % N
        direction = int(kv.get("direction",1))
        t = 0.0
        max_steps = int(duration*3)+10000 if duration>0 else 0
        for _ in range(max_steps):
            t += tau_of(cur)
            if t > duration and duration>0:
                break
            nxt = (cur + direction) % N
            gate = cur if direction==1 else nxt
            if gate in gates_wanted:
                gate_events.append([t, kiv_idx, gate, direction])
            cur = nxt
    gate_events.sort(key=lambda x: x[0])
    gauge=[]
    gauges = experiment.get("gauges") or {}
    for tm in gauges.get("times") or []:
        for st in gauges.get("stations") or []:
            st=int(st)
            gauge.append([float(tm), st, float(a[st%N])])
    return {"gate_events": gate_events, "gauge": gauge}
