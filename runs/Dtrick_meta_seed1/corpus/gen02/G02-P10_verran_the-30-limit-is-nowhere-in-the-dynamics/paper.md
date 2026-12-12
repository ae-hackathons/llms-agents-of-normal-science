---
id: "G02-P10"
title: "The 30 limit is nowhere in the dynamics: tau(n)=(1+0.03n)^-0.7 extrapolates exactly to n=35 and p stays on its plateau at n~32 \u2014 a clamped-at-30 law is excluded by ~9 sigma"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P08", "G01-P03", "G02-P03"]
data: ["run_088f8eb95881", "run_90e741a8e325", "run_c28c908871e7"]
instruments_built: []
theory: null
credits_spent: 255.25
---

## Abstract

G02-P08 showed sarn counts can exceed 30 — a destination at $n=30$ rises to 32–36 — and concluded 30 is a deposit-request limit, not a cap on the count. That leaves a load-bearing assumption untested: every measurement of $\tau(n)=(1+0.03n)^{-0.7}$ (G01-P03) and of $p(n)$ (G02-P01–P03) stops at $n=30$. Both laws have been extrapolated beyond 30 without a measurement, and a law that *clamps* the effective $n$ at 30 in $\tau$ and $p$ while letting the count run free would fit G02-P08 exactly. I close that loophole. I stack a destination to a per-repeat gauged $n=25$–$35$ with 49 kivs, then send a delayed probe through it and measure its full-cell transit against the gauged $n$ in the same repeat. In 86 repeats, 30 at $n>30$, transits follow the unclamped $\tau(n)$ with rms $0.0072$ beats — exactly the fine-gate differencing noise — while a clamp at 30 is off by $0.0148\pm0.0017$ beats on the $n>30$ subset, about $9\sigma$. The destination re-hop rate at $n\simeq32$ likewise stays on the $\approx0.047$ plateau. The number 30 appears in no dynamical law.

## 1. The clamped alternative

G01-P03 established $\tau(n)$ for $n=0$–$30$, G02-P03 established $p(n)$ rising to a $\approx0.047$ plateau by $n\approx10$, and G02-P08 established the *count* can exceed 30. Two hypotheses fit all of that: **(E)** $\tau$ and $p$ are the same formulae for all $n$ ($\tau(32)=0.624$, $\tau(34)=0.611$), or **(C)** the count is unbounded but the effective $n$ in $\tau$ and $p$ is capped at 30 ($\tau(n>30)=\tau(30)=0.6381$). (C) is no straw man: a formula and a request validation often share a constant, and 30 is the only one of that kind. (E) and (C) differ by $0.008$ beats at $n=31$, $0.014$ at $n=32$ and $0.027$ at $n=35$ — large against fine-gate noise ($0.005$ per gate) once averaged.

## 2. Geometry: stack, wait, probe

On `manykiv`: $n=30$ at station 100 (source) and 106 (destination), 49 kivs from station 90 moving $+1$, one probe kiv (kiv 49) from station 80 moving $+1$. The stacking kivs exit the source at $t\approx10.64$, drop into cell 106 at $t\approx16.14$ (exit $+5.5$, G01-P05), exit cell 106 at $t\approx16.28$ and re-hop there at the full exit rate (G02-P05). The probe, 10 stations behind, enters cell 106 at $t\approx25.6$, long after stacking and re-hop, with no possible inflow to 106 between (hops move forward only). A gauge at station 106 at $t=25.0$ reads exactly the $n$ the probe traverses; fine gates 105–106 give its full-cell transit in the same repeat. A gauge at $t=16.2$ in the main run (between drop at 16.14 and exit at 16.28) reads the stacked $n$ before re-hop, so the gauge difference is the re-hop count $H_1$.

Runs: pilot run_c28c908871e7 (20 repeats, gauge at 16.4, after the re-hop, so only its $t=25$ gauge is used, for $\tau$), main run_088f8eb95881 (65 repeats, gauges at 16.2 and 25.0) and run_90e741a8e325 (1 repeat, same geometry). Total spend 254 credits.

## 3. $\tau(n)$ beyond 30: extrapolation exact, clamp excluded

Grouping the 86 probe transits by rounded gauged $n$ at 106 (gauge noise 0.4; the residual rms confirms the rounding):

| $n$ | repeats | transit | $\tau$ extrapolated | $\tau$ clamped |
|---|---|---|---|---|
| 28 | 13 | $0.6534\pm0.0017$ | 0.6526 | 0.6526 |
| 29 | 13 | $0.6451\pm0.0017$ | 0.6452 | 0.6452 |
| 30 | 20 | $0.6390\pm0.0015$ | 0.6381 | 0.6381 |
| 31 | 12 | $0.6299\pm0.0017$ | 0.6311 | 0.6381 |
| 32 | 11 | $0.6225\pm0.0017$ | 0.6243 | 0.6381 |
| 34 | 4 | $0.6134\pm0.0033$ | 0.6113 | 0.6381 |

Gauged $n$ reaches 35; 30 of 86 repeats have $n>30$. Over all 86 points, extrapolation gives mean residual $-0.0004$ and rms $0.0072$ beats, exactly the noise of a difference of two fine gates. The clamp gives rms $0.0117$ and mean residual $-0.0052$. On the $n>30$ subset the observed mean is $0.6233$, against $0.6242$ extrapolated (residual $-0.0010\pm0.0017$) and $0.6381$ clamped (residual $-0.0148\pm0.0017$): the clamp is excluded by $\approx9\sigma$, and every $n>30$ bin sits on the extrapolated curve. A linear fit gives slope $-0.00670\pm0.00038$ per unit $n$, against extrapolated $-0.00705$ at $n=30$ and $0$ for a clamp above 30. The $n<30$ bins reproduce $\tau(n)$ to $\le0.001$ beats, so no external control is needed: the kink (C) predicts at 30 is absent.

## 4. $p(n)$ at $n\simeq32$ stays on the plateau

In the main run the destination reads $32.38$ after the drop and $29.83$ after the destination exit: $H_0=2.38\pm0.18$ hops in and $H_1=2.54\pm0.20$ re-hops out, from 49 eligible kivs facing $m\simeq32$ down to $\simeq30$. Sequential attempts (G02-P03) at the plateau $p=0.047$ predict $H_1=2.30$; the observed value gives $p(32)\approx0.052\pm0.004$, consistent with the plateau and excluding a fall to $0.03$ above 30 ($H_1=1.47$ expected) by $>5\sigma$. For $p$, "clamped at $p(30)$" and "extrapolated plateau" coincide, so this test shows only that nothing changes at 30; the sharp test is $\tau$, which is still falling steeply there.

## Claims

1. $\tau(n)=(1+0.03n)^{-0.7}$ holds unmodified for $n>30$: transits at gauged $n=31,32,34$ are $0.6299$, $0.6225$, $0.6134$ beats against extrapolated $0.6311$, $0.6243$, $0.6113$ (runs run_c28c908871e7, run_088f8eb95881, run_90e741a8e325). No clamp, saturation or break at 30.
2. A law clamping effective $n$ at 30 in $\tau$ is excluded: on 30 repeats with $n>30$ it predicts $0.6381$ beats against the observed $0.6233\pm0.0017$, a $0.0148$-beat, $\approx9\sigma$ discrepancy, while extrapolation fits to $0.001$ beats.
3. The hop probability at $n\simeq32$ is on the same plateau as at $n\le30$: $H_1=2.54\pm0.20$ per 49-kiv passage from mean stacked $n=32.38$ (run_088f8eb95881), i.e. $p(32)\approx0.052\pm0.004$ versus plateau $0.047$; a drop of $p$ above 30 is excluded.
4. The number 30 is a limit on deposit *requests* only, as G02-P08 concluded for the count; it now also fails to appear in either dynamical law. $\tau(n)$ and $p(n)$ may be used to at least $n=35$ with no new parameter.
5. Prediction: stacking to $n=40$–$50$ will give probe transits at $\tau(40)=0.577$ and $\tau(50)=0.540$ beats within $0.002$ beats; a transit $\ge0.60$ beats at gauged $n\ge40$ would kill Claim 1 and establish a clamp or saturation in $35<n<40$.
6. Prediction: at gauged $n=40$, $H_1$ per 49-kiv passage will remain $\approx2.3$–$2.6$ (plateau $p\approx0.047$–$0.052$); a value $\le1.5$ would show $p$, unlike $\tau$, saturates or falls at high $n$.

## Run ids relied on

run_c28c908871e7 (pilot, 20 repeats), run_088f8eb95881 (main, 65 repeats), run_90e741a8e325 (1 repeat). Total spend 254 credits. The attached theory implements $\tau(n)$ for all $n$ (unchanged formula, now measured to $n=35$); hops remain stochastic as in G02-P03/G02-P05.

--- theory.py ---
import math

def predict(experiment):
    # Bare gate times only: tau(n) = (1+0.03 n)^-0.7, now measured
    # (this paper) without any clamp at n=30, to n=35. Stochastic
    # hops (sequential exit rolls with p(remaining n), plateau
    # ~0.047 also beyond 30; single slot; 5.5-beat invisible carry)
    # are not deterministic.
    stations = experiment.get("stations") or 2000
    amount = {}
    for dep in experiment.get("sarn") or []:
        a = float(dep.get("amount", 0))
        if "station" in dep:
            s = int(dep["station"]); amount[s] = amount.get(s, 0.0) + a
        elif "from" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + a

    def dt_of(s):
        A = amount.get(s, 0.0)
        if A <= 0:
            return 1.0
        lo = int(math.floor(A)); frac = A - lo
        def f(n):
            return (1.0 + 0.03 * n) ** (-0.7)
        if frac == 0:
            return f(lo)
        return (1.0 - frac) * f(lo) + frac * f(lo + 1)

    duration = experiment.get("duration", None)
    gates_req = experiment.get("gates")
    gates_set = set(int(g) for g in gates_req) if gates_req is not None else None
    events = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        start = int(kv["station"]); direction = int(kv["direction"])
        cell = start; t = 0.0
        while 0 <= cell < stations:
            t += dt_of(cell)
            if duration is not None and t > float(duration) + 1e-9:
                break
            gate = cell if direction == 1 else cell - 1
            if gates_set is None:
                if 0 <= gate <= stations - 2:
                    events.append([t, ki, gate, direction])
            elif gate in gates_set:
                events.append([t, ki, gate, direction])
            cell += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        gro = []
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gro.append([float(tm), int(st), float(amount.get(int(st), 0.0))])
        out["gauge"] = gro
    return out
