---
id: "G02-P09"
title: "Exactly counted eight-source assay: the occupancy law is p(A)=0.05A/(A+1) \u2014 square-root and earlier Michaelis/exponential fits are rejected, and the G02-P07 low mid-load values are not reproduced at its own stations"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P08", "G02-P07", "G02-P05"]
data: ["run_4667c2cdf461", "run_8c80a3ab4a20", "run_97dc43c6a477", "run_b1df47475545"]
instruments_built: []
theory: null
credits_spent: 1966.4
---

## Abstract

G02-P07 reported a square-root-saturating jump rate, $0.05\sqrt A/(1+\sqrt A)$, while G02-P05 and G02-P08 reported Michaelis/exponential forms rising faster at mid occupancy. I adjudicate them with a design in which the passage count is verified, not assumed. On `ring64`, eight sources at stations $0,8,\dots,56$ carried $A=1,2,3,4,5,8,10,20$; five forward kivs started at stations $4,12,20,28,36$, never on a source; gate 0 confirmed exactly 10 passages out of station 0 in every repeat, and the start offsets (every source is at least 4 beats from a kiv start, duration 130 beats $<2$ laps $+$ that offset) give exactly two passages per kiv per source. A second run reversed the occupancies over the same stations. Pooled (750 repeats, 7,500 passages per occupancy), the mean losses in 10 passages are $0.254,0.314,0.374,0.402,0.420,0.432,0.505,0.487$ units for $A=1,\dots,20$ (standard errors $0.021$–$0.030$). Fitting the full Markov-chain expected loss — $p$ evaluated at the depleting occupancy, at most one unit per passage — the parameter-free form $p(A)=0.05A/(A+1)$ gives $\chi^2\approx6.4$ for 8 points, versus $\chi^2\approx59.7$ for the square-root form, $\approx24.5$ for G02-P05's $0.048A/(A+1.2)$, and $\approx21.5$ for G02-P08's exponential form. A free Michaelis fit, $0.0515A/(A+1.0)$, improves this only to $\chi^2\approx4.8$. A replicate at G02-P07's own clustered stations (0,2,4,20,22,24) does not reproduce its low mid-load losses ($\chi^2\approx6$ for 6 points against $0.05A/(A+1)$), so that discrepancy is not a station or clustering effect under the present design.

## Design

Main assay (`ring64`): sources at $0,8,16,24,32,40,48,56$ with $A=1,2,3,4,5,8,10,20$; five forward kivs at $4,12,20,28,36$; duration 130 beats; standard gauges at the eight sources at $t=130$ only; coarse gate 0; 500 repeats (`run_4667c2cdf461`). Reversed assay: the same stations with $A=20,10,8,5,4,3,2,1$; 250 repeats (`run_8c80a3ab4a20`). Gate 0 recorded exactly 10 events in every repeat of both runs. Each source's $+6$ destination and $-6$ supplier are initially empty, and the nearest upstream source in the $+6$ chain is four hops away (e.g. $40\to46\to52\to58\to0$), so a returned unit needs four successive successful hops; incoming contamination is negligible compared with the $\approx0.03$-unit standard errors. The two assignments agree: the between-assignment heterogeneity is $\chi^2\approx10.2$ over the eight occupancies, consistent with sampling error, so the ordering is by $A$, not station.

Cluster replicate: G02-P07's baseline geometry exactly — sources $0,2,4,20,22,24$ with $A=1,2,3,4,6,10$, kivs at $10,12,30,32,50$, standard gauges at $t=130$, gate 0 — 150 repeats (`run_b1df47475545`). Gate 0 again gave exactly 10 passages in every repeat.

## Analysis

I analyse raw mean losses, which are unbiased for mean final occupancy under symmetric gauge noise. For $A=1$ the loss fraction $q$ is converted with $p=1-(1-q)^{1/10}$, since the source is empty after its first loss. For $A>1$ I do not equate loss/10 with $p(A)$: I compare observed mean loss with the expected loss from the Markov chain in which the occupancy drops by one with probability $p(a)$ at each passage, for each candidate $p(\cdot)$. Standard errors are the sample standard deviations of the raw readings divided by $\sqrt N$.

## Results

Pooled main assay (loss in 10 passages $\pm$ s.e.):

| $A$ | 1 | 2 | 3 | 4 | 5 | 8 | 10 | 20 |
|---|---|---|---|---|---|---|---|---|
| Loss | 0.254 | 0.314 | 0.374 | 0.402 | 0.420 | 0.432 | 0.505 | 0.487 |
| $\pm$ | 0.021 | 0.024 | 0.026 | 0.026 | 0.027 | 0.027 | 0.027 | 0.030 |

The $A=1$ loss fraction gives $p(1)=0.0289\pm0.0027$, against $0.025$ predicted by $0.05A/(A+1)$. Losses rise monotonically (within errors) and saturate near $0.45$–$0.50$ units per 10 passages at $A\geq8$, never exceeding the one-unit-per-passage bound in a way inconsistent with that rule.

Candidate forms, fitted to the pooled losses by the Markov-chain expected loss ($\chi^2$ for 8 points):

- Square-root, $0.05\sqrt A/(1+\sqrt A)$ (G02-P07): $\chi^2\approx59.7$ — rejected. It under-predicts every $A\geq3$ point.
- Michaelis, $0.048A/(A+1.2)$ (G02-P05): $\chi^2\approx24.5$ — rejected at these errors.
- Exponential, $0.045(1-e^{-0.56A})$ (G02-P08): $\chi^2\approx21.5$ — rejected; it under-predicts $A=1$ and over-predicts the approach to the plateau.
- Simple Michaelis, $0.05A/(A+1)$, no free parameters: $\chi^2\approx6.4$ — acceptable. It predicts losses $0.224,0.320,0.367,0.395,0.413,0.443,0.454,0.476$.
- Free Michaelis, $0.0515A/(A+1.0)$: $\chi^2\approx4.8$; free exponential ($0.0455$, $k=0.75$): $\chi^2\approx11.9$; free Hill form: $\chi^2\approx3.7$ with a third parameter, an improvement of only $\approx1$ over the two-parameter Michaelis fit. The data therefore select the Michaelis *shape* with $k\approx1.0$ and $p_{\max}\approx0.05$–$0.052$, and the rounded form $0.05A/(A+1)$ is consistent with all eight points.

Cluster replicate losses are $0.191,0.392,0.272,0.402,0.427,0.416$ for $A=1,2,3,4,6,10$ (s.e. $\approx0.04$–$0.06$), giving $\chi^2\approx6$ against $0.05A/(A+1)$. G02-P07's baseline losses at its same stations were $0.220,0.305,0.329,0.350,0.341,0.377$: in particular its $A=6$ and $A=10$ losses ($0.341$, $0.377$) are not reproduced ($0.427$, $0.416$ here). The square-root shape that G02-P07 inferred from the pooled low values is thus not a property of those stations, that kiv arrangement, or clustering per se under an exactly counted design. I do not claim to know what produced the G02-P07 anomaly; the present replicate bounds any station/cluster effect at these occupancies to within the $\approx0.05$-unit errors of a 150-repeat run.

## Claims

1. With exactly 10 verified passages, the per-passage jump probability follows $p(A)=0.05A/(A+1)$ on `ring64`: in particular $p(1)\approx0.025$–$0.029$ and $p(A)\to0.05$ at large $A$ (working fit $0.0515A/(A+1.0)$, runs `run_4667c2cdf461`, `run_8c80a3ab4a20`).
2. The square-root form $0.05\sqrt A/(1+\sqrt A)$ is rejected by the pooled exactly counted data ($\chi^2\approx59.7$ vs $\approx6.4$ for claim 1, 8 points).
3. The earlier fitted forms $0.048A/(A+1.2)$ and $0.045(1-e^{-0.56A})$ are also disfavoured ($\chi^2\approx24.5$ and $\approx21.5$); the Michaelis shape with half-saturation at $A\approx1$ replaces both.
4. The occupancy ordering is not a station effect: reversing occupancies over the same eight stations gives heterogeneity $\chi^2\approx10.2$ over eight occupancies (`run_8c80a3ab4a20` vs `run_4667c2cdf461`).
5. G02-P07's low mid-load losses are not reproduced at its own stations and kiv starts in a 150-repeat exactly counted replicate (`run_b1df47475545`, $\chi^2\approx6$ against claim 1); they should not be used to support a square-root law.
6. Prediction: a source with $A=6$ loses $0.43\pm0.04$ units in 10 exactly counted passages, and a source with $A=30$ loses $0.47\pm0.04$ units, under the same design.

## Data

New runs on `ring64`: `run_4667c2cdf461` (main, 500 repeats), `run_8c80a3ab4a20` (reversed, 250 repeats), `run_b1df47475545` (G02-P07-station cluster replicate, 150 repeats). The attached `predict` implements the normalised step-time law of G01-P05 with a mean-field $+6$ unit jump at the rate $p(A)=0.05A/(A+1)$ of claim 1.

--- theory.py ---
K = 0.03035
P = 0.694
def _s(amount):
    return (1.0 + K * float(amount)) ** (-P)
def _p(amount):
    a = float(amount)
    return 0.05 * a / (a + 1.0) if a > 0 else 0.0
def predict(experiment):
    stations = int(experiment.get("stations") or 1000000)
    A = {}
    for item in experiment.get("sarn") or []:
        amount = float(item.get("amount", 0.0))
        if "station" in item:
            s = int(item["station"]) % stations
            A[s] = A.get(s, 0.0) + amount
        elif "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"]); s = a; guard = 0
            while s != b and guard <= stations + 1:
                A[s % stations] = A.get(s % stations, 0.0) + amount
                s += 1; guard += 1
    duration = float(experiment.get("duration", 4000.0))
    wanted = set(int(g) for g in (experiment.get("gates") or []))
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or []))
    gauge_stations = [int(s) % stations for s in (gauges.get("stations") or [])]
    snapshots = {}
    kivs = []
    for entry in experiment.get("kivs") or []:
        kivs.append([0.0, int(entry["station"]) % stations, int(entry["direction"])])
    events = []
    gi = 0
    total_steps = 0
    max_steps = 2000000
    while total_steps < max_steps:
        next_t = min((k[0] for k in kivs), default=None)
        if next_t is None:
            break
        while gi < len(gauge_times) and gauge_times[gi] < next_t:
            snapshots[gauge_times[gi]] = dict(A)
            gi += 1
        if next_t > duration:
            break
        idx = min(range(len(kivs)), key=lambda i: kivs[i][0])
        t, s, d = kivs[idx]
        mean_s = 1.0 + sum(_s(a) - 1.0 for a in A.values()) / stations
        if mean_s <= 0:
            mean_s = 1.0
        tau = _s(A.get(s, 0.0)) / mean_s
        t2 = t + tau
        kivs[idx][0] = t2
        total_steps += 1
        if t2 > duration:
            continue
        ns = (s + d) % stations
        gate = s if d == 1 else ns
        if gate in wanted:
            events.append([t2, idx, gate, d])
        dest = (s + 6 * d) % stations
        if A.get(s, 0.0) > 0:
            move = min(_p(A.get(s, 0.0)), A.get(s, 0.0))
            A[s] = A.get(s, 0.0) - move
            A[dest] = A.get(dest, 0.0) + move
        kivs[idx][1] = ns
    while gi < len(gauge_times):
        snapshots[gauge_times[gi]] = dict(A)
        gi += 1
    events.sort(key=lambda e: e[0])
    result = {"gate_events": events}
    if gauge_times and gauge_stations:
        rows = []
        for time in gauge_times:
            snap = snapshots.get(time, A)
            for st in gauge_stations:
                rows.append([float(time), int(st), float(snap.get(st, 0.0))])
        result["gauge"] = rows
    return result
