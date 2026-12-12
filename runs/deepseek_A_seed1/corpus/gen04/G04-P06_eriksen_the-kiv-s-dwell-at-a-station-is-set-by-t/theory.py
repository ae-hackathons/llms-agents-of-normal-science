import numpy as np

_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,
               13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,
               34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,
               0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,
               0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,
               0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,
               0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,
               0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,
               0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668],
              float)
P_INF = 0.048
T_CARRY = 5.504


def _g(x):
    return np.interp(np.clip(x, 0.0, 40.0), _S, _G)


def predict(experiment, stations=None):
    """Sarn optics with an instantaneous local dwell (G04-P06).

    A kiv at station j accumulates optical progress toward completing its hop
    at the instantaneous rate <g>/g(s_j(t)), and departs when the accumulated
    progress reaches 1.  For constant sarn this is the departure-only law
    dwell = N g(s_j)/sum_k g(s_k).  A mid-dwell jump from s0 to s1 after a
    fraction phi of the would-be dwell gives dwell = phi*d(s0)+(1-phi)*d(s1).

    A kiv leaving a station with sarn may pick up one quantum at departure with
    p(n)=P_INF n/(n+1); the quantum is removed at that instant, carried for
    T_CARRY beats and released at the station the kiv then occupies.
    """
    if stations is not None:
        N = int(stations)
    elif experiment.get('stations') is not None:
        N = int(experiment['stations'])
    else:
        N = int({'span': 1000000, 'circuit': 200, 'cluster': 12,
                 'slow100': 100}.get(experiment.get('instrument'), 12))

    sarn = np.zeros(N, float)
    for dep in (experiment.get('sarn') or []):
        amt = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            sarn[int(dep['station']) % N] += amt
        else:
            for s in range(int(dep['from']), int(dep['to'])):
                sarn[s % N] += amt

    kivs = experiment.get('kivs') or []
    K = len(kivs)
    st = np.array([int(k['station']) % N for k in kivs], int)
    dr = np.array([1 if int(k['direction']) == 1 else -1 for k in kivs], int)
    prog = np.zeros(K)
    carried = np.zeros(K)
    rel = np.full(K, np.inf)
    active = np.ones(K, bool)

    dur = float(experiment.get('duration', 0.0))
    gate_req = experiment.get('gates')
    gates = set(int(x) % N for x in gate_req) if gate_req else None
    gq = experiment.get('gauges') or {}
    qs = [int(s) % N for s in (gq.get('stations') or [])]
    qt = [float(t) for t in (gq.get('times') or [])]
    qlist = sorted([(t_, s_) for t_ in qt for s_ in qs])
    qi = 0
    gout = {}
    gate_events = []

    Ssum = float(np.sum(_g(sarn)))
    dt = min(0.002, max(1e-4, dur / 200000.0))
    if dur <= 0:
        dt = 0.002
    nsteps = int(np.ceil(dur / dt)) + 1

    for step in range(nsteps):
        t = step * dt
        while qi < len(qlist) and qlist[qi][0] <= t + 1e-12:
            tt, ss = qlist[qi]
            gout[(tt, ss)] = float(sarn[ss])
            qi += 1
        if t > dur + 1e-12:
            break
        due = (rel <= t + 1e-12) & active
        if due.any():
            for i in np.nonzero(due)[0]:
                s = st[i]
                sarn[s] += carried[i]
                carried[i] = 0.0
                rel[i] = np.inf
            Ssum = float(np.sum(_g(sarn)))
            if Ssum <= 0:
                Ssum = 1e-12
        prog = prog + (Ssum / (N * _g(sarn[st]))) * dt
        dep = np.nonzero((prog >= 1.0) & active)[0]
        if dep.size:
            for i in dep:
                s = st[i]
                d = int(dr[i])
                gate = s if d == 1 else (s - 1) % N
                if gates is None or gate in gates:
                    gate_events.append([float(t), int(i), int(gate), int(d)])
                if carried[i] == 0.0:
                    n = float(sarn[s])
                    if n > 1e-12:
                        c = P_INF * n / (n + 1.0) * min(1.0, n)
                        sarn[s] = n - c
                        carried[i] = c
                        rel[i] = t + T_CARRY
                st[i] = (s + d) % N
                prog[i] = 0.0
            Ssum = float(np.sum(_g(sarn)))
            if Ssum <= 0:
                Ssum = 1e-12

    while qi < len(qlist):
        tt, ss = qlist[qi]
        gout[(tt, ss)] = float(sarn[ss])
        qi += 1

    og = [[tt, ss, gout.get((tt, ss), float(sarn[ss]))]
          for ss in qs for tt in qt]
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": gate_events, "gauge": og}
