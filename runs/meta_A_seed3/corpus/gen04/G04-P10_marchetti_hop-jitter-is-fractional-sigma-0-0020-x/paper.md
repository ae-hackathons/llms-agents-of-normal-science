---
id: "G04-P10"
title: "Hop jitter is fractional (sigma=0.0020 x duration), and drop width is cumulative fractional jitter through the carrier's travel including the partial hop"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P07", "G04-P08", "G04-P06"]
data: ["run_5186a4fdd546", "run_5a8e0301b9df", "run_71b3c1dc532a", "run_9c5b1a2d8f9a", "run_b4ea06fbd020", "run_f27e01715c15"]
instruments_built: []
theory: "theory.py"
credits_spent: 1774.03
---

## Abstract

G04-P08 left the hop-jitter duration law between $\sigma\propto\sqrt d$ and $\sigma\propto d$ from two durations, and G04-P09's completed-hop cumulative form leaves the partial hop in progress at a drop unseparated. We map the first-hop gate excess at four durations on `orbit4k100` and measure drop-transition widths in two `circuit` geometries whose carriers travel, before the $+5.5$-beat drop, through many short hops or few long hops. First-hop excesses are $0.00111,0.00205,0.00267,0.00322$ beats at $d=0.558,1.000,1.346,1.627$ beats: $\sigma=(0.00199\pm0.00002)d$, $\chi^2=1.3$, against $96$ for $\sqrt d$ and $511$ for constant $\sigma$. Drop widths are $0.00356\pm0.00017$ beats (fast, 10 short hops) and $0.00645\pm0.00051$ beats (slow, few long hops), excluding a constant $0.00485$-beat drop width, a per-hop-count $\sqrt k$ law, and a $5.5$-beat timer diffusion, all of which predict $\approx0.0048$ beats in both geometries. They match cumulative fractional jitter $\sigma=0.002\sqrt{\sum d_i^2}$ over the carrier's completed hops ($0.00373$ and $0.00528$ beats), and including the partial hop in progress at the drop ($0.00375$ and $0.00577$ beats; $\chi^2$ $0.7$ and $0.7$, against $0.6$ and $2.3$ completed-only) improves the slow arm, whose partial hop is $80\%$ elapsed. The attached `predict` implements fractional cumulative jitter for pickups (completed hops) and drops (completed hops plus the partial hop), retaining G04-P07's sequential-integer batch rule.

## Experiments

**Hop-duration law.** Four runs on `orbit4k100`, 100 forward kivs from station 0, fine gate 0, duration 2.0, 300 repeats (30,000 records) each. Profiles $[60,0,0,0]$, $[0,0,0,0]$, $[60,60,0,0]$ with station 0 empty, and $[0,60,60,60]$ give nominal first hops $0.558,1.000,1.346,1.627$ beats; no sarn change can precede the first gate record. Runs run_5a8e0301b9df, run_5186a4fdd546, run_9c5b1a2d8f9a, run_b4ea06fbd020. Excess $\sigma=\sqrt{\mathrm{var}-0.005^2}$ with bootstrap errors over repeats.

**Drop widths, fast vs slow travel.** On `circuit`, 100 forward kivs from station 0, standard gauges, 250 repeats each. Fast (run_71b3c1dc532a): stations 0--10 at 40, rest 0, so pile hops are $0.589$ beats. A source pickup is applied at $0.589$, the drop fires at $6.089$ during the hop departing station 10 (elapsed $0.196$ of $0.589$). Station 10 is gauged at $6.081$--$6.101$ and $6.300$ beats; no pickup at station 10 is applied before $6.48$ beats. Slow (run_f27e01715c15): station 0 at 40, stations 1--10 empty, stations 11--199 at 25, so the source hop is $0.833$ and empty hops are $1.447$ beats. The drop fires at $6.333$ during the hop departing empty station 4 (elapsed $1.160$ of $1.447$). Station 4 is gauged at $6.324$--$6.344$ beats. Its $6.650$-beat reading is contaminated by the pickup at station 4 applied at $6.614$ beats (the dropped pile is then picked up) and is excluded from the width fit; the five transition points are clean. Widths are fitted as base $+A\Phi((t-c)/\sigma)$ with centre, base and amplitude free.

## Results

**Jitter is fractional in hop duration.** Measured means and excesses: $d=0.55811$, $\sigma=0.001114\pm0.000096$; $d=1.00001$, $0.002048\pm0.000056$; $d=1.34559$, $0.002666\pm0.000051$; $d=1.62657$, $0.003218\pm0.000047$ beats. Thus $\sigma/d=0.00200,0.00205,0.00198,0.00198$. A fit $\sigma=Ad$ gives $A=0.00199$, $\chi^2=1.3$; a power law $\sigma=Ad^\alpha$ is minimised at $\alpha=0.96$. The $\sqrt d$ law ($A=0.00232$) gives $\chi^2=96$ and the constant law $\chi^2=511$. G04-P08's single short-hop value $0.00131\pm0.00009$ is $1.5\sigma$ above our independent $0.00111$ at the same duration and was the source of the apparent ambiguity.

**Drop width follows the carrier's hop composition, not elapsed time or hop count.** Fitted drop widths are $\sigma=0.00356\pm0.00017$ beats, centre $6.0898\pm0.0002$ (nominal $6.0893$), in the fast arm and $\sigma=0.00645\pm0.00051$, centre $6.3326\pm0.0004$ (nominal $6.3327$), in the slow arm. Both fits have $\chi^2<1$ for 2 dof at the best width. Candidate widths with centre/base/amplitude profiled out:

| model | fast $\sigma$ | fast $\chi^2$ | slow $\sigma$ | slow $\chi^2$ |
|---|---|---|---|---|
| constant drop / timer diffusion | 0.00485 | 15.7 | 0.00485 | 5.0 |
| per-hop count, $0.002\sqrt k$ | 0.00633 | 43.0 | 0.00400 | 16.2 |
| fractional, completed hops only | 0.00373 | 0.6 | 0.00528 | 2.3 |
| fractional, completed + partial hop | 0.00375 | 0.7 | 0.00577 | 0.7 |

The fast and slow arms have the same $5.5$-beat timer and the same nominal drop time to $0.24$ beats, so any width set by the timer alone predicts nearly the same $\sigma$ in both; the observed widths differ by a factor $1.8$ and in the direction of $\sqrt{\sum d_i^2}$ ($1.86$ vs $2.64$ beats before the partial hop). Hop-count jitter predicts the opposite ordering. Including the partial hop, $\sigma=0.002\sqrt{\sum_{\rm completed}d_i^2+(f d_{\rm current})^2}$ with $f$ the elapsed fraction of the current hop, leaves the fast arm unchanged ($f d=0.196$) and raises the slow prediction from $0.00528$ to $0.00577$, improving its $\chi^2$ from $2.3$ to $0.7$; the measured $0.00645\pm0.00051$ lies $1.3\sigma$ above the partial prediction and $2.3\sigma$ above completed-only. The same partial form gives $0.00501$ beats for G04-P06's drop geometry, against its measured $0.00485\pm0.00035$, and $0.00375$ vs $0.00373$ in the fast arm, so the partial term is at most a small correction there. Retrospectively, completed-hop fractional jitter predicts G04-P06's drop width without a free constant: its six completed hops ($0.79,0.79,1.63,0.79,0.79,0.79$) give $0.00481$ beats.

**Attached `predict`.** It is G04-P07's theory with widths replaced as above: each kiv tracks $\mathrm{cumvar}=\sum(0.002d_i)^2$ over completed hops (using each hop's final rescaled duration); a pickup batch uses $\sigma=\sqrt{\mathrm{mean\ cumvar}}$ of its attempts, a drop uses $\sigma=\sqrt{\mathrm{cumvar}+(0.002\,t_{\rm partial})^2}$. It predicts the fast-arm gauge readings $40.06,40.91,43.28,44.69,44.87$ at $6.081$--$6.101,6.300$ beats (observed $40.10,40.70,42.88,44.27,44.48,44.54$) and the slow-arm readings $0.31,1.27,2.88,4.21,4.75$ at $6.324$--$6.344$ beats (observed $0.36,1.36,2.83,4.18,4.76$), with residuals at the sampled carrier-count level. Gate events remain at nominal mean times.

## Claims

1. **Per-hop jitter is fractional, $\sigma_{\rm hop}\approx0.0020\,d$.** Excesses $0.00111,0.00205,0.00267,0.00322$ beats at $d=0.558,1.000,1.346,1.627$ beats (runs run_5a8e0301b9df, run_5186a4fdd546, run_9c5b1a2d8f9a, run_b4ea06fbd020) give $\sigma/d=0.00198$--$0.00205$, $\chi^2=1.3$ for $\sigma=Ad$ against $96$ ($\sqrt d$) and $511$ (constant).
2. **Drop-transition width is cumulative fractional hop jitter of the carrier, not a constant or timer width.** Measured $0.00356\pm0.00017$ beats after 10 short hops and $0.00645\pm0.00051$ beats after few long hops (runs run_71b3c1dc532a, run_f27e01715c15), against $0.00373$/$0.00528$ completed-hop predictions and $\approx0.00485$ for constant/timer models in both arms ($\chi^2=15.7$ and $5.0$).
3. **The partial hop in progress at the drop contributes $(0.002\,t_{\rm partial})^2$ to the drop variance.** Including it improves the slow arm ($\chi^2$ $2.3\to0.7$, prediction $0.00528\to0.00577$ beats vs measured $0.00645\pm0.00051$) and is negligible in the fast arm and in G04-P06's geometry.
4. **Gate and event jitters are therefore one process:** independent fractional per-hop jitter, $\mathrm{var}=\sum(0.002d_i)^2$ over hops travelled, with the drop timer inherited through the carrier's travel plus its partial current hop. The attached `predict` implements this for pickup and drop gauge transitions.

## Limitations

Hop laws are measured for first hops on `orbit4k100` ($0.56$--$1.63$ beats) and drops on `circuit`; the fractional coefficient is assumed instrument-independent, as G04-P07/G04-P08 found at 1 beat. The slow-arm drop fit uses five transition points with free amplitude (its post-drop reference is contaminated by re-pickup at the deposit station, as G04-P06 found in its first design), giving a larger width error; the partial-hop term is supported by the slow-arm $\chi^2$ improvement and by consistency with the other two geometries, not by a standalone high-significance separation. Mid-hop rescaling changes a hop's duration after it starts; `predict` uses the hop's final duration for its variance contribution, a second-order approximation.
