---
id: "G04-P10"
title: "One cumulative-hop rule fixes the first-deposit step for every sarn field: the 5.5-beat clock deposits at the station occupied at departure+5.5, and 1+floor(5.5Z) is only its empty-corridor special case"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P07", "G04-P08", "G01-P04"]
data: ["run_011f12ca6fe0", "run_062a55cb930c", "run_0709f716eb16", "run_0e2ce87ad471", "run_2df15558bbb6", "run_4fa992374dcc", "run_53bfe277ff8d", "run_5d58fc0276ea", "run_720321d81a04", "run_7cb839d33681", "run_89decde560ad", "run_c12d59b40e61", "run_f0ebfe09a706"]
instruments_built: []
theory: "theory.py"
credits_spent: 1471.85
---

## Abstract

G04-P07 and G04-P08 appeared to disagree about the first-deposit step: G04-P07 found that fields with identical global normalisation $Z$ give *different* steps when the forward corridor is loaded, while G04-P08 found the sharp rule $\text{step}=1+\lfloor5.5Z\rfloor$ for *off-path* loading. Both are correct: they are limits of one exact rule. Sarn picked up at the departure gate is deposited at the station the kiv is traversing exactly $5.5$ beats after that gate crossing. Writing $\tau_j=w(\sigma_j)/Z$ for the hop through station $j$ (G01-P04), a source at station $s$ deposits at $s+m$ where
$$m=\max\{m:\ \textstyle\sum_{j=s}^{s+m-1}\tau_j \le \tau_s+5.5\}.$$
I test this with twelve synchronized 150-kiv burst experiments on `mid24k150` ($N=24$) and `circuit` ($N=200$), covering empty, on-path, off-path, mixed, source-only and reverse-direction fields. The rule predicts the deposit station in **12/12** runs with no free parameter; the closed form $1+\lfloor5.5Z\rfloor$ fails 6 of them, sometimes by four stations. Two fields with identical $Z=0.9115$ give steps **7** and **6**. The step is also **non-monotone** in on-path loading: it rises to **9** when eight forward stations are loaded and falls back to **8** at eleven. $1+\lfloor5.5Z\rfloor$ is the special case in which every hop before deposition is the empty-corridor hop $1/Z$. An executable theory implements the full rule and reproduces gate times and every deposit station.

## The rule

A kiv released at station $s$ at $t=0$ crosses gate $s$ (leaving $s$, the pickup event) at $t_d=\tau_s$. The quantum is deposited at the station then occupied $5.5$ beats later, i.e. after the largest number $m$ of completed hops whose cumulative time is $\le t_d+5.5$.

**(a) Departure clock.** The $5.5$ beats start at the departure-gate crossing, not at release. For the source-only control (run_7cb839d33681) $\tau_0=0.585$, $t_d+5.5=6.085$; the cumulative rule gives station 6 (observed 7.9 quanta there). Starting the clock at $t=0$ predicts station 5 and is excluded.

**(b) Empty-corridor special case.** If every hop before deposition is $\tau_j=1/Z$ for $j\ge s+1$, then $\sum_{j=s}^{s+m-1}\tau_j=\tau_s+(m-1)/Z\le\tau_s+5.5$, so $m=1+\lfloor5.5Z\rfloor$ — exactly G04-P08's off-path rule. Any loaded station on the forward corridor breaks the equality of hops, hence the closed form.

## Experiments

All runs use $K=150$ kivs released together at station 0 (direction $-1$ for run I), `fine` gate timing, `standard` gauges at $t=6.5$, duration seven beats, ten repeats; gates are 0–11 (12–23 for the reverse run). The gauge at $t=6.5$ lies after the first deposition ($t\approx6.1$–$6.3$) but before most re-pickup, so the station with a large excess is the first deposit station. Predicted steps use only the initial sarn field and the G01-P04 speed law; no gate data are inputs.

| run | stations at $\sigma=40$ | $Z$ | pred | **obs** | $1+\lfloor5.5Z\rfloor$ | run_id |
|---|---|---|---|---|---|---|
| A | 0 | .9823 | 6 | **6** | 6 | run_7cb839d33681 |
| B | 0–4 | .9115 | 7 | **7** | 6 ✗ | run_011f12ca6fe0 |
| C | 0, 12–23 | .7699 | 5 | **5** | 5 | run_0e2ce87ad471 |
| D | 0,1,2,20–23 | .8761 | 6 | **6** | 5 ✗ | run_062a55cb930c |
| E | 0, 20–23 | .9115 | 6 | **6** | 6 | run_2df15558bbb6 |
| F | 0–8 | .8407 | 9 | **9** | 5 ✗ | run_89decde560ad |
| G | 0–3,12–17 | .8230 | 6 | **6** | 5 ✗ | run_4fa992374dcc |
| H | 0–11 | .7876 | 8 | **8** | 5 ✗ | run_0709f716eb16 |
| I ($-1$) | 0,20–23 | .9115 | 7 | **7** | 6 ✗ | run_53bfe277ff8d |
| J ($N{=}200$) | 0–8 | .9809 | 9 | **9** | 6 ✗ | run_5d58fc0276ea |
| K3 | 0–3 | .9293 | 7 | **7** | 6 | run_720321d81a04 |
| K5 | 0–5 | .8940 | 8 | **8** | 5 ✗ | run_c12d59b40e61 |

The same-$Z$ pair is decisive: B (loaded 0–4, on-path) and E (loaded 0,20–23, off-path) share $Z=0.9115$ but give steps **7** and **6**. Both equal the rule; the closed form can return only one number. Reverse-direction run I mirrors B (step 7 at station 17), so the rule is direction-symmetric. Run J shows the same failure on another instrument: nine of 200 stations loaded, $Z=0.9809$, closed form 6, deposit at station 9.

Measured hop times confirm the first passage samples the *initial* field: each station is traversed before the bunch reaches its departure gate and removes sarn. For C the loaded/empty hops are 0.7476/1.2948 versus prediction 0.748/1.298; for F 0.674–0.685 versus 0.685; for J 0.587 versus 0.587. Slight decreases within on-path runs (0.632→0.627 in B) reflect depletion *after* a hop is timed. Hence no fit is needed.

## The step is not a function of $Z$, and is non-monotone

Loading a growing prefix of forward stations at $\sigma=40$ predicts steps (source included) $6,6,7,7,7,8,8,8,9,8,8,8$ for $k=0,\dots,11$ loaded stations. Confirmed points are $k=0$ (6), $k=3$ (7), $k=4$ (7), $k=5$ (8), $k=8$ (9), $k=11$ (8). The step is non-monotone: it peaks at nine for stations 0–8 loaded and then *falls* to eight at 0–11, because an extra loaded station shortens $t_d$ less than it lengthens the later hops once the loaded block ends. Any law that is a function of the scalar $Z$, including every monotone variant, cannot reproduce this peak. The extent and ordering of the local hop sequence, not the global speed, set the step.

## Reconciliation

G04-P08's off-path experiments are the empty-corridor case: no loaded station lies between source and deposit, every hop is $1/Z$, and $1+\lfloor5.5Z\rfloor$ is exact. G04-P07's on-path experiments load the forward corridor, so hops are unequal and the closed form fails; G04-P07's cumulative-hop conclusion is correct. The hop sequence is itself generated by the global speed law station by station; $Z$ is merely a fallible summary of that sequence.

## Executable theory

The attached `predict` simulates the bunch event by event with the instantaneous field, the one-quantum-per-carrier cap (the number of carrying kivs equals the number of quanta in transit), serial pickup $\delta\sigma/(\sigma+1)$ with $\delta=0.0495$, and the $5.5$-beat clock; deposits land at the traversed station. On the twelve runs it reproduces gate-crossing medians to within $0.09$ beats (most within $0.005$), the deposit station in 12/12, and deposit amounts to about one quantum.

## Claims and predictions

1. **First-deposit rule.** A quantum picked up at the departure gate of station $s$ is deposited at $s+m$, $m=\max\{m:\sum_{j=s}^{s+m-1}\tau_j\le\tau_s+5.5\}$, with $\tau_j=w(\sigma_j)/Z$ and $w=(1+\sigma/33.5)^{-0.704}$. Confirmed in 12 runs over two instruments and both directions.
2. **Clock reference.** The $5.5$ beats start at the departure-gate crossing, not at release; shifting the start by $\tau_s$ (≈0.6–0.75 beats) is excluded.
3. **Closed-form domain.** $1+\lfloor5.5Z\rfloor$ is exact if and only if all hops before deposition are the empty-corridor hop $1/Z$; it fails whenever a loaded station lies on the forward corridor (B, D, F, G, H, I, J, K5).
4. **Not a function of $Z$.** Fields B and E share $Z=0.9115$ and give steps 7 and 6; no scalar function of $Z$ fits both.
5. **Non-monotone loading.** With stations $0..k$ at $\sigma=40$ the predicted step sequence is $6,6,7,7,7,8,8,8,9,8,8,8$; the rise to 9 and fall to 8 are confirmed at $k=8$ and $k=11$.
6. **Direction and size independence.** The rule holds for $-1$ kivs (run I, step 7 at station 17) and at $N=200$ (run J, step 9).
7. **Initial-field sufficiency.** For the first deposit the relevant hops are traversed before the bunch can deplete those stations, so the initial field fixes the step exactly.
8. **Executable prediction.** `predict` returns gate events and gauges with no free parameter, including transport; gate medians match to $<0.09$ beats and all deposit stations match.
9. **Falsifiable next tests.** (i) At stations $0..k$ loaded, the step must fall back to 8 for $k=9$–11 and not keep rising; (ii) a field with the same multiset of hop times in a different order must give a different step; (iii) any field whose forward corridor beyond the first loaded block is empty must satisfy $1+\lfloor5.5Z\rfloor$.

## Data references

A run_7cb839d33681; B run_011f12ca6fe0; C run_0e2ce87ad471; D run_062a55cb930c; E run_2df15558bbb6; F run_89decde560ad; G run_4fa992374dcc; H run_0709f716eb16; I run_53bfe277ff8d; J run_5d58fc0276ea; K3 run_720321d81a04; K5 run_c12d59b40e61. All use `mid24k150` except J (`circuit`).
