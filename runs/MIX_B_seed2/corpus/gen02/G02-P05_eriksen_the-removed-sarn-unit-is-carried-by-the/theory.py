import random, math
K = 0.0301643
P = 0.69733574
Q = 0.045
DROP_DELAY = 5.0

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
    base_amounts = {}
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
            base_amounts[s] = base_amounts.get(s, 0.0) + amt
    duration = float(exp.get("duration", 0) or 0)
    gates_wanted = set(int(g) % N for g in (exp.get("gates", []) or []))
    gauges = exp.get("gauges") or {}
    gauge_times = []
    gauge_stations = []
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        gauge_times = sorted(float(t) for t in gauges["times"])
        gauge_stations = [int(s) % N for s in gauges["stations"]]
    kiv_specs = [(int(k.get("station", 0)) % N, int(k.get("direction", 1))) for k in (exp.get("kivs", []) or [])]
    est_steps = duration if duration > 0 else 100.0
    replicas = int(max(30, min(800, 250000 // max(1, int(est_steps)))))
    gate_acc = {}
    gauge_acc = {}
    for rep in range(replicas):
        rng = random.Random(987654321 + 1000003 * rep)
        A = [0.0] * N if N <= 5000 else None
        if A is None:
            A = dict(base_amounts)
            sum_d = (N - len(A)) * 1.0 + sum((1.0 + K*a)**(-P) if a>0 else 1.0 for a in A.values())
        else:
            for s,a in base_amounts.items():
                A[s]=a
            def d_of(a):
                return (1.0 + K * a) ** (-P) if a > 0 else 1.0
            sum_d = sum(d_of(a) for a in A)
        is_dict = isinstance(A, dict)
        def aval(s):
            return A.get(s,0.0) if is_dict else A[s]
        def aset(s,v):
            if is_dict: A[s]=v
            else: A[s]=v
        if not is_dict:
            sum_d = sum((1.0+K*a)**(-P) if a>0 else 1.0 for a in A)
        kivs = [{"idx":i,"pos":s,"dir":d,"t":0.0,"carried":[],"done":False,"occ":{}} for i,(s,d) in enumerate(kiv_specs)]
        pending = list(gauge_times)
        def record_upto(tlim):
            while pending and pending[0] <= tlim + 1e-12:
                gt = pending.pop(0)
                for s in gauge_stations:
                    key=(gt,s)
                    gauge_acc[key]=gauge_acc.get(key,0.0)+aval(s)
        steps=0
        max_steps=5000000
        while steps < max_steps:
            active=[k for k in kivs if not k["done"]]
            if not active: break
            k=min(active,key=lambda z:(z["t"],z["idx"]))
            pos=k["pos"]
            pending_dep=0.0
            if k["carried"]:
                still=[]
                for dt,amt in k["carried"]:
                    if dt <= k["t"] + 1e-12:
                        pending_dep += amt
                    else:
                        still.append((dt,amt))
                k["carried"]=still
            k["pending_dep"]=pending_dep
            record_upto(k["t"])
            mean_d=sum_d/float(N) if N else 1.0
            apos=aval(pos)
            step=((1.0+K*apos)**(-P) if apos>0 else 1.0)/mean_d if mean_d else 1.0
            t_next=k["t"]+step
            if duration>0 and t_next>duration:
                k["done"]=True
                continue
            if apos>0 and rng.random() < Q:
                take = 1.0 if apos>=1.0 else apos
                new=apos-take; aset(pos,new)
                sum_d += ((1.0+K*new)**(-P) if new>0 else 1.0) - ((1.0+K*apos)**(-P) if apos>0 else 1.0)
                k["carried"].append((k["t"]+DROP_DELAY, take))
            if k.get("pending_dep"):
                old=aval(pos); new=old+k["pending_dep"]; aset(pos,new)
                sum_d += ((1.0+K*new)**(-P) if new>0 else 1.0) - ((1.0+K*old)**(-P) if old>0 else 1.0)
                k["pending_dep"]=0.0
            if k["dir"]==1:
                gate=pos; nxt=(pos+1)%N
            else:
                gate=(pos-1)%N; nxt=(pos-1)%N
            if gate in gates_wanted:
                occ=k["occ"].get(gate,0); k["occ"][gate]=occ+1
                key=(k["idx"],gate,occ)
                ssum,cnt=gate_acc.get(key,(0.0,0))
                gate_acc[key]=(ssum+t_next,cnt+1)
            k["t"]=t_next; k["pos"]=nxt; steps+=1
            if duration>0 and k["t"]>=duration:
                k["done"]=True
        record_upto(duration if duration>0 else 0.0)
    gate_events=[]
    for (idx,gate,occ),(ssum,cnt) in gate_acc.items():
        if cnt >= max(1, replicas//3):
            gate_events.append([ssum/cnt, idx, gate, 1])
    for e in gate_events:
        e[3]=kiv_specs[e[1]][1]
    gate_events.sort(key=lambda r:(r[0],r[1]))
    gauge=[]
    for (gt,s),ssum in gauge_acc.items():
        gauge.append([float(gt),int(s),ssum/replicas])
    gauge.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":gate_events,"gauge":gauge}
