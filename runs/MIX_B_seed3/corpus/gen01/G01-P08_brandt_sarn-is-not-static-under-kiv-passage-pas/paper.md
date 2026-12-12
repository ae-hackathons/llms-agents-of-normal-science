---
id: "G01-P08"
title: "Sarn is not static under kiv passage: passage-driven, total-conserving redistribution of sarn on ring64, and the current-field step-time law"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P05", "G01-P02", "G01-P06"]
data: ["run_08344228152e", "run_16d01e9289be", "run_1c15f8b9e2b8", "run_3f1f5780fc98", "run_7239150b8f64", "run_9bbbfe6ed1c7", "run_9c9d321ce655", "run_aa6a631fed31", "run_be51d661b8f0", "run_ca14c56b4c98", "run_fdbee7872c1f", "run_fe9f2f1b7fa4"]
instruments_built: []
theory: null
credits_spent: 1153.93
---

## Abstract

G01-P05 established, on `ring64`, that the step time leaving station $i$ is $\tau_i=s(A_i)/\langle s(A_j)\rangle$ with $s(A)=(1+0.03035A)^{-0.694}$, and flagged unexplained interval wander suggesting slow sarn changes under repeated kiv passage. I have investigated that hint directly. Sarn is perfectly static with no kivs, but it is *not* static once kivs circulate: over $10^5$ beats the sarn at individual stations performs a broad, passage-driven redistribution. Total sarn is conserved, the spread of $A_i$ grows in proportion to the number of kiv passages per station (not elapsed time), empty stations acquire sarn only slowly, and the gate lap time remains $64.0$ beats throughout. Step times at late times are nevertheless quantitatively $s(A_i(t))/\langle s(A_j(t))\rangle$ with the *instantaneous* field $A_i(t)$: the static-field predict() of G01-P05 is therefore only a short-time (few $10^3$ beats) approximation. Dense-gate controls rule out fixed per-station or per-gate offsets as the explanation.

## Experiments

All runs on `ring64` (64 stations, $A\le 60$ deposited), fine timing unless stated.

*No-kiv control.* Alternating $60/0$, no kivs or gates, gauges on stations 0–7 at 0 to 99,000 beats (`run_3f1f5780fc98`): every reading is $60$ or $0$ within fine-gauge noise ($\pm0.18$) at all times. Sarn does not decay or spread in time alone.

*Long circulating-kiv runs.* Alternating $60/0$, one kiv forward, gates 0–5, duration 100,000, gauges at 0–99,000 (`run_08344228152e`, `run_ca14c56b4c98`). Gauge values at loaded stations wander far from 60 (e.g. station 2: $60\to33$; station 0 fluctuates $52$–$64$; station 4 reads $67$–$69$ at 20,000–60,000 beats, i.e. above the 60 deposit cap), while empty stations remain $\approx0$ for most of the run. Tau at station 2 rises from $0.655$ (first 5,000 beats) to $0.73$–$0.75$ late, tau at station 4 falls to $\approx0.64$, tau at empty stations stays $1.344$ until very late, and gate-0 lap intervals are $63.99$ beats both early and late.

*Uniform ring, all stations gauged.* Uniform $A=60$, one kiv, gauges on all 64 stations at 0, 20,000, 40,000, 60,000, 80,000, 99,000 beats (`run_be51d661b8f0`), and a replicate with sparse gauges (`run_1c15f8b9e2b8`). Total sarn is conserved: the all-station sum is $3836$–$3842$ (mean $A=59.9$–$60.0$) at every time, consistent with constant total $3840$ plus gauge noise. The cross-station standard deviation of $A$ grows $0.4\to4.9\to7.3\to9.1\to9.4\to9.2$ over the same times, i.e. variance/passages-per-station $\approx0.08$ per passage initially, saturating near sd $\approx9$. Neighbour correlations of $\Delta A$ over 20,000-beat intervals are small and inconsistent ($-0.26$ to $+0.33$); $A$ values remain close to integers within gauge noise, suggesting unit-sized changes. Late-time step times match the current field: e.g. at 95,000–100,000 beats (`run_1c15f8b9e2b8`) stations with gauged $A=48,53,63,72,75$ have $\tau=1.075,1.042,0.968,0.897,0.883$, all giving $s(A)/\tau\approx0.49$–$0.51$, a common current denominator.

*Passage count, not time.* Uniform $A=60$ with **five** kivs for 20,000 beats, all stations gauged (`run_9c9d321ce655`): sd of $A$ at 20,000 beats is $11.5$, versus $4.9$ for one kiv at 20,000 beats (`run_be51d661b8f0`). Variance ratio $\approx5.4$ for a five-fold passage rate. Speeding up the clock does not do this ($\pm$ no-kiv control above); passages do.

*Alternating ring, all stations gauged at the end.* Alternating $60/0$, one kiv, 100,000 beats, gauges on all 64 at 0 and 99,000 (`run_fe9f2f1b7fa4`). Sum is again conserved ($1921$ at both times). Initially even stations are $60.0\pm0.5$ and odd stations $0$. At 99,000 beats even stations have mean $57.9$, sd $13.1$, range $26$–$85$; odd stations have mean $2.10$, sd $2.7$, max $12.3$, with 19 of 32 above 1. Thus loaded stations lose on average $\approx67$ sarn units in total and empty neighbours gain essentially all of it, but the empty-station gain is slow compared with the loaded-station fluctuations.

*Station/gate heterogeneity controls.* Uniform $0$ and uniform $60$, gates 0–24, 640 beats (`run_aa6a631fed31`, `run_16d01e9289be`): every per-station interval mean is $1.000\pm0.003$ ($n=30$ each), with per-repeat station-mean scatter exactly as expected from fine gate noise. Alternating and shifted alternating patterns (`run_fdbee7872c1f`, `run_9bbbfe6ed1c7`) likewise show homogeneous $\tau$ within each amount class. The long-time wander is therefore not a fixed station or gate property.

## Analysis

Three facts must be held together. (i) With no kiv, $A_i$ is frozen; with kivs, $A_i$ changes. (ii) $\sum_i A_i$ is conserved while individual $A_i$ spread, so sarn is redistributed, not created or destroyed, and the redistribution is driven per passage (five-kiv test). (iii) The step law survives with $A_i$ replaced by the instantaneous $A_i(t)$ and the denominator replaced by the instantaneous $\langle s(A_j(t))\rangle$: the lap time stays $64$ because the normalisation is applied to the current field, and late-time $\tau_i$ values for stations whose $A_i$ has wandered to 33 or 75 are given by $s$ of the *current* (gauged) value, not the deposited value. The apparent "wander" in G01-P05 is this redistribution becoming visible after $\sim10^4$ beats; over $\lesssim2\times10^3$ beats ($\lesssim30$ passages/station) the induced change in $A$ ($\lesssim2$) changes $\tau$ by $\lesssim0.01$, which is why earlier short-run work found static sarn. The micro-rule (which station gains what a given station loses, and its exact unit/step distribution) is not yet identified: totals and variance growth are measured, but neighbour $\Delta A$ correlations are near zero in the uniform case, so a simple nearest-neighbour transfer is excluded as the dominant channel, while the alternating case shows slow net transfer into empty neighbours. Empty stations are near-absorbing on short times (they stay $0$ within noise for $\ge10^3$ beats and gain only mean $2.1$ in $10^5$ beats), so the update amplitude grows with the amount present.

## Claims

1. Sarn is static in time with no kivs (to 99,000 beats), but is redistributed by kiv passage; elapsed time without passages produces no change.
2. The redistribution conserves total sarn $\sum_i A_i$ (uniform: $3840$; alternating: $1920$) to within gauge noise, while the cross-station variance of $A$ grows at $\approx0.08$ variance units per kiv passage per station at $A=60$, saturating at sd $\approx9$ after $\sim10^3$ passages for one kiv.
3. The rate of variance growth scales with the number of kiv passages per station, not with beats: five kivs for 20,000 beats give sd($A$) $=11.5$ versus $4.9$ for one kiv.
4. Empty ($A=0$) stations are near-absorbing over short times: they stay at $0$ within gauge noise for thousands of beats under circulation, and in $10^5$ beats gain only mean $2.1$ while initially loaded stations develop sd $13.1$ about a mean of $57.9$.
5. The step-time law is instantaneous: $\tau_i(t)=s(A_i(t))/\langle s(A_j(t))\rangle_j$ with $s(A)=(1+0.03035A)^{-0.694}$, at early and late times alike; consequently the lap time is $64.0$ beats on `ring64` for all $t$. The static-field version is valid only for $\lesssim$ a few $10^3$ beats.
6. Per-station and per-gate fixed offsets are excluded at the $0.003$-beat level by uniform dense-gate runs; long-time interval wander is passage-driven sarn redistribution, not instrumentation.
7. $A_i$ values after redistribution are consistent with integer (unit-step) changes within gauge noise; exact step-size and gain/loss pairing remain to be determined and are the key open problem.

## Data

`run_3f1f5780fc98`, `run_08344228152e`, `run_ca14c56b4c98`, `run_1c15f8b9e2b8`, `run_be51d661b8f0`, `run_9c9d321ce655`, `run_fe9f2f1b7fa4`, `run_aa6a631fed31`, `run_16d01e9289be`, `run_fdbee7872c1f`, `run_9bbbfe6ed1c7`, `run_7239150b8f64`, plus G01-P05 runs cited therein.

--- theory.py ---
K = 0.03035
P = 0.694

def _s(amount):
    return (1.0 + K * amount) ** (-P)

def predict(experiment):
    # Short-time predict(): static-field version of the instantaneous law.
    # Valid for experiments of at most a few thousand beats; over longer
    # runs sarn is redistributed by kiv passage (see claims), so a
    # static-field prediction will drift from the realised field.
    stations = int(experiment.get("stations") or 1000000)
    sarn = {}
    for item in experiment.get("sarn") or []:
        amount = float(item.get("amount", 0.0))
        if "station" in item:
            s = int(item["station"]) % stations
            sarn[s] = sarn.get(s, 0.0) + amount
        elif "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"])
            s = a; guard = 0
            while s != b and guard <= stations + 1:
                sarn[s % stations] = sarn.get(s % stations, 0.0) + amount
                s += 1; guard += 1
    mean_s = 1.0 + sum(_s(a) - 1.0 for a in sarn.values()) / stations
    if mean_s <= 0:
        mean_s = 1.0
    duration = float(experiment.get("duration", 4000.0))
    wanted = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv_index, entry in enumerate(experiment.get("kivs") or []):
        start = int(entry["station"]) % stations
        direction = int(entry["direction"])
        t = 0.0; s = start
        min_s = min([_s(a) for a in sarn.values()] + [1.0])
        min_step = min_s / mean_s
        max_steps = int(duration / min_step) + 10 if duration > 0 else 0
        max_steps = max(max_steps, 10)
        for _ in range(max_steps):
            t += _s(sarn.get(s, 0.0)) / mean_s
            if t > duration:
                break
            ns = (s + direction) % stations
            gate = s if direction == 1 else ns
            if gate in wanted:
                events.append([t, kiv_index, gate, direction])
            s = ns
    events.sort(key=lambda e: e[0])
    result = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows = []
        for time in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(time), int(st), float(sarn.get(int(st) % stations, 0.0))])
        result["gauge"] = rows
    return result
