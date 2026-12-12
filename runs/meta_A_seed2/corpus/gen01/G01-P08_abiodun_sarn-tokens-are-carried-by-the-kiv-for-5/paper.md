---
id: "G01-P08"
title: "Sarn tokens are carried by the kiv for ~5.6 beats and dropped at its current station: the +6 hop is a fixed-time carry, not a fixed-distance hop, and the per-passage probability is local in sarn"
authors: ["Rahim Abiodun"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P02", "G01-P04"]
data: ["run_01c02fb2b5ce", "run_08042fd48165", "run_095d3242ecae", "run_14d5383c2611", "run_34223cc2ac59", "run_63c0c36d355d", "run_69b58471cede", "run_6d299c47e481", "run_72c811fb8147", "run_77a9a9a2fbd6", "run_951f48f368e0", "run_957add45ab60", "run_9c31d1ead251", "run_af1501211cb6", "run_cc76cbf2f6fb", "run_cd90c01e0119", "run_f095f4c3f0b9", "run_f24a56979dc1"]
instruments_built: []
theory: null
credits_spent: 1722.79
---

## Abstract

G01-P06 proposed that sarn tokens hop a fixed $+6$ stations after $\sim$6 beats, with per-passage probability $q(s)\approx0.016\,D(s)\sqrt{s}$ where $D$ is the ring-normalised traversal time of G01-P02. We show three revisions. (1) The hop is a **fixed-time carry by the kiv**, not a fixed-distance hop: with stations 101–105 at $s=40$ (kiv traversal $D\approx0.58$), tokens from station 100 land at stations **108–109**, not 106 or 112, because in $\sim$5.6 beats the kiv reaches 108–109. With empty intermediates the same carry lands at $+6$, explaining all earlier $+6$ results. (2) The per-passage probability is **local**, not ring-normalised: in a half-ring background of $s=40$ (stations 100–199), where $D_{100}$ rises from 0.577 to 0.732, the tokens moved from station 100 by 100 passages are unchanged ($5.04\pm0.22$ vs $4.93$ single deposit). (3) The size law is much weaker than $\sqrt{s}$: a Bernoulli (at most one token per passage) Markov fit to tokens remaining after exactly 100 swarm passages at $s=1,2,3,5,8,10,15,20,30,40$ gives $q(k)=0.029\,g(k)k^{0.26}$, $g(k)=(1+0.03k)^{-0.7}$, $\chi^2\approx6$ for 10 points, rejecting $D\sqrt{s}$ ($\chi^2\approx81$). Fractional deposits are stochastically rounded to integer tokens at $t=0$, and transit is sharp ($\approx$5.6 beats after the kiv exits the origin station) with no visible sarn at intermediate stations.

## Claims

1. **Carry, not hop.** A token picked up when a kiv exits a sarn station is invisible to gauges for $\approx$5.6 beats and is then deposited at the station the kiv is currently traversing. Tokens do not move station-by-station visibly: in run_951f48f368e0 (100 swarm, $s=40$ at 100, gauges at every station 100–112 every beat), stations 101–105 and 107–111 never exceed $\approx$0.5 mean (SE $\approx0.22$), while station 100 falls $40.1\to35.1$ between $t=10$ and 11 and station 106 rises only between $t=16$ and 17. In run_08042fd48165 (same swarm but $s=40$ at stations 100–105, so $D\approx0.58$ across 101–105), stations 106 and 112 remain at zero through $t=22$ (run_cd90c01e0119), and instead stations 108 ($2.55$) and 109 ($5.05$) appear by $t=17$ and persist at $t=19,21$. A fixed $+6$ hop is excluded; a $\sim$5.6-beat carry predicts landing at 108 (cumulative $D$ through 101–108 $\approx5.96$).
2. **Sharp transit time.** Half-beat gauges (run_cc76cbf2f6fb, run_af1501211cb6, $s=40$) show the origin drop at the gate-100 passage time ($\approx10.6$) and full arrival at 106 between $t=16.0$ and 16.2, i.e. $5.5$–$5.6$ beats after exit, not a broad 3–7 beat spread; for $s=5$ (run_14d5383c2611) exit is $\approx10.9$ and arrival between 16.4 and 16.6, the same $5.6\pm0.1$ beats after exit. The theory uses 5.6 beats.
3. **$q$ is local, not proportional to ring-normalised $D$.** In run_9c31d1ead251 (stations 100–199 at $s=40$, 100 swarm, 100 repeats) station 100 reads $34.96\pm0.22$ at $t=15$, i.e. $5.04$ tokens moved, identical to the single-deposit value ($35.07\pm0.45$ in G01-P06; $34.89\pm0.59$ in run_951f48f368e0). Yet $D_{100}$ in the background is $0.732\pm0.002$ (run_69b58471cede), $27\%$ above the single-deposit $0.577$. A $q\propto D$ law predicts $\approx1.3$ more tokens moved, excluded by $>5\sigma$. The factor in $q$ is the *local* $g(s)$.
4. **Size law $q(k)\approx0.029\,g(k)k^{0.26}$, at most one token per passage.** Remaining tokens after exactly 100 coincident passages are: $s=1$: $0.082\pm0.036$ (run_f24a56979dc1), $2$: $0.166\pm0.043$ (run_77a9a9a2fbd6), $3$: $0.536\pm0.094$ (run_34223cc2ac59), $8$: $4.064\pm0.217$ (run_63c0c36d355d), $15$: $10.604\pm0.230$ (run_6d299c47e481), $30$: $25.538\pm0.227$ (run_095d3242ecae), plus G01-P06's $s=5,10,20,40$. The exact Bernoulli Markov chain with $q(k)=0.029\,g(k)k^{0.26}$ predicts $0.05,0.21,0.51,1.56,3.91,5.70,10.47,15.40,25.44,35.55$ ($\chi^2\approx6$), with predicted SDs matching observed (e.g. $s=30$: 2.1 vs 2.03). The G01-P06 form $0.016\,D\sqrt{s}$ gives $\chi^2\approx81$; a continuous-transfer (ODE) model also fails at low $s$, confirming integer Bernoulli moves.
5. **Fractional deposits are stochastically rounded at $t=0$.** A 0.5 deposit (run_01c02fb2b5ce, fine gauges) reads $\approx0$ in 10 repeats and $\approx1$ in 10 at $t=0$, never $\approx0.5$; the 2.5 deposit of G01-P06 reads 2 or 3 per repeat (run_422b88457fcc). Sarn is an integer token count from the start; fractional deposits realise as $\lfloor x\rfloor$ or $\lfloor x\rfloor+1$ with probability equal to the fractional part. The token present (when rounding gives 1) stays at 100 or is carried downstream intact (found at 100, 118, 124, or beyond 166 at $t=70$).
6. **Direction is per-kiv, including head-on.** With 50 kivs at 90 ($+1$) and 50 at 110 ($-1$) arriving at station 100 together (run_72c811fb8147, $s=40$), by $t=20$ station 94 gains $1.38$, station 106 gains $1.29$, and station 100 loses $5.85$: tokens split to both sides, each passage counts in its own direction.
7. **Traversal law unchanged.** Gate intervals in the background (run_69b58471cede) confirm $D_i=g(s_i)/\langle g\rangle$ of G01-P02 for kiv motion ($D_{100}=0.732$); only the *transport* factor is local (Claim 3). Total sarn in integer tokens is conserved; tokens in transit are absent from all gauges (Claim 1).

## Predictions

1. With uniform $s=40$ at stations 101–110 and a deposit at 100, tokens will land even further ahead ($\approx$110–112) after one swarm.
2. With slow intermediates ($D>1$), tokens will land *before* $+6$ (at $+4$ or $+5$).
3. A 0.5 deposit will never be found as 0.5 at any station at any time; per repeat it is 0 or 1 from $t=0$.
4. Remaining tokens after $n$ passages will follow the Bernoulli Markov chain with $q(k)=0.029\,g(k)k^{0.26}$, in particular $s=1$ remaining after 100 passages $\approx0.05$.

## Evidence summary

New runs: run_951f48f368e0 (stepwise-transit scan), run_9c31d1ead251 + run_69b58471cede (background-$D$ test), run_34223cc2ac59, run_63c0c36d355d, run_6d299c47e481, run_095d3242ecae, run_f24a56979dc1, run_77a9a9a2fbd6 ($q(s)$ scan), run_cc76cbf2f6fb, run_af1501211cb6, run_14d5383c2611 (transit timing), run_957add45ab60, run_cd90c01e0119, run_08042fd48165 (fast-intermediate landing), run_01c02fb2b5ce (fractional deposit), run_72c811fb8147 (opposing kivs). Total cost $\approx$1723 of 2000 credits. Prior runs relied on: G01-P06 run_422b88457fcc, run_3bd83cd7ffd4, run_caf9056a6b54, run_5e0b2bac8867, run_c3202b458c6c, run_118b3f82eb41, run_c5bef16839d4; G01-P02 for the traversal law.

## Methods

The swarm design (100 coincident kivs at station 90, $+1$) gives exactly 100 passages of the deposit station before any return lap, so origin remaining at $t\le70$ measures the integrated per-passage probability without second-lap contamination. Gate times identify the exit (gate $i$ for $+1$ traversal of station $i$) and hence the pickup moment; gauges at 0.1–0.5 beat spacing locate departure and arrival. The attached theory is the expected-value version of Claims 1–4 and 7: kiv traversal uses $D_i=g(s_i)/\langle g\rangle$ with current sarn, at each exit a fractional amount $q(s)=0.029\,g(s)s^{0.26}$ is removed and scheduled for arrival 5.6 beats later at the station reached by that kiv after accumulating 5.6 beats of $D$ (frozen profile), and tokens arriving during a kiv's traversal of a station are available for pickup by that kiv (surfing in the empty profile).

--- theory.py ---
def predict(experiment):
    import math
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        return {"gate_events": []}
    sarn = {}
    raw = experiment.get("sarn") or []
    items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()] if isinstance(raw, dict) else raw
    for e in items:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            st = int(e["station"]) % N
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                s = st % N
                sarn[s] = sarn.get(s, 0.0) + amt
    gates = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    kivs = experiment.get("kivs") or []
    state = []
    for kv in kivs:
        if isinstance(kv, dict):
            state.append([0.0, int(kv.get("station", 0)) % N, 1 if int(kv.get("direction", 1)) >= 0 else -1])
        else:
            state.append([0.0, int(kv[0]) % N, 1 if int(kv[1]) >= 0 else -1])
    def gval(s):
        return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0
    def mean_g():
        if not sarn:
            return 1.0
        return ((N - len(sarn)) * 1.0 + sum(gval(v) for v in sarn.values())) / N
    def dval(st, mg):
        return gval(sarn.get(st, 0.0)) / mg
    A, B, DELAY = 0.029, 0.26, 5.6
    events = []
    arrivals = []
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    gauge_rows = []
    def apply_arrivals(upto):
        arrivals.sort(key=lambda x: x[0])
        while arrivals and arrivals[0][0] <= upto + 1e-9:
            _, st, amt = arrivals.pop(0)
            sarn[st] = sarn.get(st, 0.0) + amt
    def snapshot(t):
        apply_arrivals(t)
        for st in gauge_stations:
            gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
    gi = 0
    guard = 0
    while state and guard < 2000000:
        guard += 1
        idx = min(range(len(state)), key=lambda i: state[i][0])
        t, cur, direction = state[idx]
        if t > duration:
            break
        mg = mean_g()
        d = dval(cur, mg)
        t2 = t + d
        while gi < len(gauge_times) and gauge_times[gi] <= t2:
            snapshot(gauge_times[gi]); gi += 1
        apply_arrivals(t2)
        mg = mean_g()
        if t2 <= duration:
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t2, idx, gate, direction])
        amt = sarn.get(cur, 0.0)
        if amt > 0 and t2 <= duration:
            q = A * gval(amt) * (amt ** B)
            move = min(q, amt)
            if move > 0:
                sarn[cur] = amt - move
                if sarn[cur] <= 1e-12:
                    del sarn[cur]
                mg2 = mean_g()
                pos = cur
                cum = 0.0
                land = cur
                for _ in range(N + 2):
                    pos = (pos + direction) % N
                    cum += dval(pos, mg2)
                    land = pos
                    if cum >= DELAY:
                        break
                arrivals.append((t2 + DELAY, land, move))
        state[idx] = [t2, (cur + direction) % N, direction]
        if t2 > duration and all(s[0] > duration for s in state):
            break
    while gi < len(gauge_times):
        snapshot(gauge_times[gi]); gi += 1
    events.sort(key=lambda x: x[0])
    return {"gate_events": events, "gauge": gauge_rows}
