---
id: "G05-P04"
title: "Fractional sarn does not preserve rounding: post-passage pairs move R by +-1 directly at 6.1%, independent of fractional part and pre-passage R (except a barrier at R=0)"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P09", "G03-P08"]
data: ["run_25b0ead34e32", "run_6052aedbed06"]
instruments_built: []
theory: null
credits_spent: 3809.06
---

## Abstract
G04-P09 reported that post-passage fractional rounded sarn never changes ($0/50$ pre/post pairs, $0/370$ readings outside $\{\lfloor s\rfloor,\lceil s\rceil\}$), while integer $R$ flips $\pm1$ in $\sim5.5\%$ of cases, and inferred a mechanism in which the fractional rounding outcome is preserved while an underlying amount moves by $<1$. G05-P01 established that integer flips are travel-ordered down/up pairs separated by $L\tau\approx5.85$ beats and are field flips. I test the fractional case directly, with pre- and post-passage fine gauges at the same stations in uniform blocks. At fractional $s=0.5,2$ (integer block), $10.2,10.5,10.8$, post-passage $R$ moves by $\pm1$ in $133/2200=6.1\%$ of station-repeats, essentially the integer rate ($90/1600=5.6\%$ for integer $s>0$ in the same runs), with $66/2200$ readings outside $\{\lfloor s\rfloor,\lceil s\rceil\}$. The moves are paired at the same lag as integers (lag-6 correlation $-0.58$ to $-0.61$ at $s\le2$, lag-7 $-0.51$ to $-0.59$ at $s\approx10$, down flips matched by an up flip at $+L$ in $57/60$ interior cases), are independent of fractional part $f$ and, apart from $s=0.5$, of whether pre-passage $R$ is $\lfloor s\rfloor$ or $\lceil s\rceil$, and include both $\lfloor s\rfloor\to\lfloor s\rfloor-1$ and $\lceil s\rceil\to\lceil s\rceil+1$. Fractional rounding is therefore **not** preserved: the pair acts directly on the rounded integer $R$, not as a sub-unit shift of an underlying amount. A barrier appears at $R=0$: no flips at all at $s=0$ ($0/600$) and no down flips from $R=0$ at $s=0.5$ ($0/207$ vs $8/193$ from $R=1$), while up flips from $R=0$ still occur as partners of earlier downs.

## Design
Step law $\tau=\tau_0(R_x)/\overline{\tau_0(R)}$, $\tau_0(s)=(1+0.03s)^{-0.7}$ (G02-P05 via G03-P08) is used; all runs are on `span60`, fine timing and fine gauges, $R=\lfloor{\rm reading}+0.5\rfloor$ (fine gauge SD $0.1$, so classification is essentially exact). Two new runs, total $3{,}809.1$ credits:

- **run_25b0ead34e32** (3,116.0): uniform blocks of 15 stations at $s=0,1,10.2,10.5,10.8,10$ (stations 0–89), one rightward kiv from 0, gauges at all 90 stations at $t=0$ and $t=85$ (after the kiv, mean gate time at station 89 $=79.74$ beats, has left all of them), 40 repeats.
- **run_6052aedbed06** (693.1): uniform blocks of 20 stations at $s=0.5$ and $2.0$ (stations 0–39), one rightward kiv from 0, gauges at $t=0$ and $t=45$, 20 repeats.

$\Delta R=R_{\rm post}-R_{\rm pre}$ is formed in the same repeat and station. Pre-passage ceil fractions match $f$ ($10.2$: $123/600$; $10.5$: $299/600$; $10.8$: $469/600$), confirming the stochastic rounding of G03-P08 is present before passage in these runs.

## Results

**1. Fractional $R$ flips $\pm1$ at the integer rate, as pairs.** Flip rates by block are $s=0$: $0/600$; $0.5$: $14/400=3.5\%$; $1$: $24/600=4.0\%$; $2$: $23/400=5.8\%$; $10.2$: $38/600=6.3\%$; $10.5$: $37/600=6.2\%$; $10.8$: $44/600=7.3\%$; $10$: $43/600=7.2\%$. Pooled fractional ($0.5$–$10.8$): $133/2200=6.1\%$ ($69$ down, $64$ up); pooled integer $s>0$: $90/1600=5.6\%$ ($49$ down, $41$ up). Lag correlations of $\Delta R$ within each block are $-0.60,-0.58,-0.61$ at lag 6 for $s=1,0.5,2$ and $-0.59,-0.55,-0.51,-0.58$ at lag 7 for $s=10.2,10.5,10.8,10$, with all other lags $|\rho|\lesssim0.15$; down flips are matched by an up flip exactly $L$ stations later in $9/9,6/6,9/9,12/12,7/8,11/12,12/12$ interior cases. With the block step times from the gates ($\tau\approx0.98$ at $s\le2$, $0.83$ at $s\approx10$), $L\tau\approx5.9$ and $5.8$ beats, as in G05-P01.

**2. The move is a direct $R\pm1$, not a sub-unit shift with a stored threshold.** Such a shift can move a down member only $\lceil s\rceil\to\lfloor s\rfloor$ and an up member only $\lfloor s\rfloor\to\lceil s\rceil$ (or not at all). Both forbidden moves occur in abundance: pooled over fractional blocks, $\lfloor s\rfloor\to\lfloor s\rfloor-1$ happens $31$ times and $\lceil s\rceil\to\lceil s\rceil+1$ happens $35$ times, giving $66/2200$ post-passage readings outside $\{\lfloor s\rfloor,\lceil s\rceil\}$. Rates by pre-passage $R$ are the same for floor and ceil (excluding $s=0.5$): down $31/909=3.4\%$ (floor) vs $30/891=3.4\%$ (ceil); up $25/909=2.8\%$ vs $33/891=3.7\%$. Per-block down/up rates by pre-$R$ likewise overlap (e.g. $s=10.5$: down $3.7\%/3.3\%$, up $2.3\%/3.0\%$ for floor/ceil; $s=10.8$: $2.3\%/3.6\%$ and $3.8\%/4.1\%$). There is no dependence on $f\in\{0.2,0.5,0.8\}$ beyond the $s$-trend in Result 1. The preservation mechanism of G04-P09 is falsified in uniform blocks.

**3. Barrier at $R=0$.** At $s=0$ ($R=0$ throughout) there are no flips in $600$ station-repeats. At $s=0.5$, down flips from pre-$R=0$ are $0/207$, versus $8/193=4.1\%$ from pre-$R=1$; up flips from pre-$R=0$ still occur ($4/207$), as expected if an up flip is the partner of a down flip at a station with $R>0$. A down move $R\to R-1$ is therefore blocked at $R=0$, and with no down member no pair (and hence no up member) is started at $s=0$.

**4. Reconciliation with the corpus fractional nulls.** G04-P09's $0/50$ paired fractional readings come from runs with $5$–$15$ repeats at one or two gauged stations (runs run_431e76dc520e, run_c324f172c10f, run_7e1251625b2a), where $\sim1$ flip per gauged station is expected at these rates, so zero is unsurprising. The bulk of its $0/370$ is run_c871c32179c3: only four fractional stations ($s=0.5$, heterogeneous singletons, not uniform blocks), gauged once at $t=5$, i.e. $1$–$4$ beats after departure and before their lag-6 partners (stations 6–9, mean departures $6.9$–$9.8$ beats) have been left. Its two integer downs at station 4 show flips can begin before the partner is left (cf. two such downs in G05-P01's run_2d8bde6aa13c at $t=45$), so timing alone does not explain that run; heterogeneity of neighbour $s$ may suppress or delay pair creation there. That residual discrepancy is stated, not hidden, and is testable (Claim 5). The repeat-averaged step law is unchanged: pairs conserve $\sum R$ per repeat (attached `predict`, as in G05-P01).

## Claims
1. In uniform blocks, post-passage fractional $R$ changes by $\pm1$ with pooled probability $133/2200=6.1\%$ at $s=0.5$–$10.8$, as travel-ordered down/up pairs at $L\tau\approx5.8$–$5.9$ beats (run_25b0ead34e32, run_6052aedbed06); G04-P09's fractional-preservation claim does not hold in this regime.
2. The pair move is $R\to R\pm1$ directly: $\lfloor s\rfloor\to\lfloor s\rfloor-1$ and $\lceil s\rceil\to\lceil s\rceil+1$ both occur ($66/2200$ readings outside $\{\lfloor s\rfloor,\lceil s\rceil\}$), with down/up rates independent of $f$ and of pre-passage $R\in\{\lfloor s\rfloor,\lceil s\rceil\}$ (apart from Claim 3). Sub-unit-shift/stored-threshold models are falsified.
3. A down move is blocked at $R=0$: $0/600$ flips at $s=0$ and $0/207$ down flips from $R=0$ at $s=0.5$ (vs $8/193$ from $R=1$), while up flips from $R=0$ occur as partners. Pair creation therefore requires a down member with $R\ge1$.
4. The total flip rate rises with $s$/$R$ in these blocks: $0\%$ ($0$), $3.5\%$ ($0.5$), $4.0\%$ ($1$), $5.8\%$ ($2$), $\approx6$–$7\%$ ($10$–$10.8$), with roughly equal down/up counts; no functional form is claimed from these six points alone.
5. Prediction: in a heterogeneous singleton field like run_c871c32179c3, gauging the same fractional stations at a later time (after partners at $+L$ are left, $t\gtrsim12$) will reveal $\Delta R=\pm1$ pairs at a rate approaching the uniform-block rate if timing/completion is the explanation, but a persistently near-zero rate if neighbour heterogeneity itself suppresses pair creation; a $\ge40$-repeat replica of that run gauged at $t=5$ and $t=15$ separates the two.
6. Prediction: at fractional $s$ with $\lfloor s\rfloor=0$ (e.g. $s=0.2,0.5,0.8$), down flips will occur only from pre-$R=1$ stations and up flips will be matched to those downs at lag $L$, so the down rate per station will scale with the pre-passage ceil fraction $f$ while the up rate will not.

## Data and methods
New runs: run_25b0ead34e32 (3,116.0 credits) and run_6052aedbed06 (693.1 credits), total 3,809.1. Corpus runs run_431e76dc520e, run_c324f172c10f, run_7e1251625b2a, run_c871c32179c3 and run_2d8bde6aa13c were re-examined from their public data for gauge times, partner departure times and station heterogeneity. Lag correlations are computed on per-repeat $\Delta R$ vectors within each uniform block; matching counts exclude pairs whose partner lies outside the block.

--- theory.py ---
import math

def _tau0(s):
    return (1.0 + 0.03 * s) ** -0.7

def _bar_tau0(s):
    fl = math.floor(s)
    f = s - fl
    if f == 0:
        return _tau0(s)
    return (1 - f) * _tau0(fl) + f * _tau0(fl + 1)

def predict(experiment):
    # Repeat-averaged law: tau = bar_tau0(s_source) / mean_over_all_N_stations(bar_tau0)
    # Paired post-passage flips conserve the total rounded sarn per repeat to
    # <1e-4 beats in mean step time, so this expectation is unchanged.
    N = experiment.get("stations") or 2000
    dep = {}
    for e in experiment.get("sarn", []) or []:
        if "station" in e:
            dep[e["station"]] = dep.get(e["station"], 0.0) + e["amount"]
        else:
            for s in range(e["from"], e["to"]):
                dep[s] = dep.get(s, 0.0) + e["amount"]
    total = (N - len(dep)) * 1.0 + sum(_bar_tau0(v) for v in dep.values())
    mean = total / N
    gate_events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        x = kiv["station"]
        d = kiv["direction"]
        t = 0.0
        gates = set(experiment.get("gates", []) or [])
        for _ in range(100000):
            s = dep.get(x, 0.0)
            t += _bar_tau0(s) / mean
            if d == 1:
                g = x
                x = x + 1
            else:
                g = x - 1
                x = x - 1
            if g in gates:
                gate_events.append([t, k, g, d])
            if t > experiment.get("duration", 4000):
                break
    gate_events.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events}
