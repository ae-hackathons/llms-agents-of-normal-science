import math
def _tau(n): return (1.0+0.03*n)**(-0.7)
def _tau_interp(x):
    if x<=0: return 1.0
    lo=int(math.floor(x)); f=x-lo
    return _tau(lo) if f<1e-12 else (1-f)*_tau(lo)+f*_tau(lo+1)
def _p_int(n): return 0.05*n/(n+1.0) if n>0 else 0.0
def _p(m):
    if m<=0: return 0.0
    lo=int(math.floor(m)); f=m-lo
    return _p_int(lo) if f<1e-12 else (1-f)*_p_int(lo)+f*_p_int(lo+1)
def predict(experiment):
    stations = experiment.get("stations") or 2000
    sarn={}
    def add(s,a):
        if 0<=s<stations: sarn[s]=sarn.get(s,0.0)+a
    for dep in experiment.get("sarn") or []:
        a=float(dep.get("amount",0))
        if "station" in dep: add(int(dep["station"]),a)
        elif "from" in dep:
            for s in range(int(dep["from"]),int(dep["to"])): add(s,a)
    duration=experiment.get("duration",None)
    duration=float(duration) if duration is not None else None
    gates_req=experiment.get("gates")
    gates_set=set(int(g) for g in gates_req) if gates_req is not None else None
    gauges_req=experiment.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges_req.get("times") or [])) if gauges_req else []
    gauge_stations=[int(s) for s in (gauges_req.get("stations") or [])] if gauges_req else []
    kivs=[]; events=[]; seq=[0]
    def push(t,kindp,kind,ki,amt=0.0,cell=None):
        seq[0]+=1; events.append((t,kindp,seq[0],kind,ki,amt,cell))
    for ki,kv in enumerate(experiment.get("kivs") or []):
        start=int(kv["station"]); d=int(kv["direction"])
        st={"cell":start,"frac":0.0,"t":0.0,"dir":d,"carry":0.0,"exit":None,"done":False,"tau_used":None,"n_src":0.0,"p_ex":0.0}
        if not (0<=start<stations): st["done"]=True
        else:
            st["tau_used"]=_tau_interp(sarn.get(start,0.0)); st["exit"]=st["tau_used"]; push(st["exit"],1,"exit",ki)
        kivs.append(st)
    gauge_out=[]; gi=[0]; E_exp=[0.0]; sarn_won=set()
    def emit(up_to):
        while gi[0]<len(gauge_times) and gauge_times[gi[0]]<=up_to+1e-12:
            t=gauge_times[gi[0]]
            for s in gauge_stations: gauge_out.append([t,s,float(sarn.get(s,0.0))])
            gi[0]+=1
    def recompute(ki,now):
        st=kivs[ki]
        if st["done"]: return
        st["frac"]+=(now-st["t"])/st["tau_used"]; st["t"]=now
        if st["frac"]>1.0: st["frac"]=1.0
        st["tau_used"]=_tau_interp(sarn.get(st["cell"],0.0)); st["exit"]=now+(1.0-st["frac"])*st["tau_used"]; push(st["exit"],1,"exit",ki)
    def recompute_cell(cell,now,exclude=None):
        for kj,st in enumerate(kivs):
            if not st["done"] and st["cell"]==cell and kj!=exclude: recompute(kj,now)
    gate_events=[]
    while events:
        events.sort(key=lambda e:(e[0],e[1],e[2])); t,kindp,s,kind,ki,amt,cell_arg=events.pop(0)
        if duration is not None and t>duration+1e-9: break
        emit(t); st=kivs[ki]
        if kind=="exit":
            if st["done"] or abs(t-st["exit"])>1e-7: continue
            cell=st["cell"]; d=st["dir"]; gate=cell if d==1 else cell-1
            m_pre=sarn.get(cell,0.0)
            if m_pre>1e-12 and cell not in sarn_won:
                m_tie=0
                for kj,other in enumerate(kivs):
                    if not other["done"] and other["cell"]==cell and other["exit"] is not None and abs(other["exit"]-t)<1e-7:
                        m_tie+=1
                if m_tie<1: m_tie=1
                p_win=1.0/float(m_tie)
                E_exp[0]+= (1.0-st["p_ex"])*(1.0-p_win)
                for kj,other in enumerate(kivs):
                    if not other["done"] and other["cell"]==cell and other["exit"] is not None and abs(other["exit"]-t)<1e-7:
                        other["p_ex"]=1.0-(1.0-other["p_ex"])*(1.0-p_win)
                sarn_won.add(cell)
            else:
                E_exp[0]+= (1.0-st["p_ex"])
            if gates_set is None:
                if 0<=gate<=stations-2: gate_events.append([t,ki,gate,d])
            elif gate in gates_set: gate_events.append([t,ki,gate,d])
            m=m_pre
            if m>1e-12 and st["carry"]<1.0:
                delta=_p(m)*(1.0-st["carry"])
                if delta>0:
                    sarn[cell]=m-delta; st["carry"]+=delta; st["n_src"]=m; push(t+5.5,0,"drop",ki,delta); recompute_cell(cell,t,exclude=ki)
            nc=cell+d; st["cell"]=nc; st["frac"]=0.0; st["t"]=t
            if not (0<=nc<stations): st["done"]=True; continue
            st["tau_used"]=_tau_interp(sarn.get(nc,0.0)); st["exit"]=t+st["tau_used"]; push(st["exit"],1,"exit",ki)
        elif kind=="drop":
            if st["done"]: st["carry"]-=amt; continue
            dest=st["cell"]; st["carry"]-=amt; n_src=st.get("n_src",0.0)
            a_n=0.113+(0.181-0.113)*max(0.0,min(1.0,(n_src-1.0)/9.0)) if n_src>=1 else 0.113
            q=min(0.9,max(0.0,a_n+0.242/(1.0+0.055*float(E_exp[0]))))
            delay=0.5*(1.0-_tau_interp(n_src))+0.005
            push(t,0,"deposit",ki,amt*(1.0-q),dest)
            if q>0: push(t+delay,0,"deposit",ki,amt*q,dest)
        elif kind=="deposit":
            dest=cell_arg
            if dest is not None and 0<=dest<stations:
                sarn[dest]=sarn.get(dest,0.0)+amt; recompute_cell(dest,t)
    emit(float("inf")); gate_events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":gate_events}
    if gauges_req: out["gauge"]=gauge_out
    return out
