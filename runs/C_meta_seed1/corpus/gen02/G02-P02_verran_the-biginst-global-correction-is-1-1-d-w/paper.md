---
id: "G02-P02"
title: "The biginst global correction is 1/(1-D) with D the mean deficit over all N stations: station-count scaling breaks the 1+D, /20000 degeneracy, and span is a genuine exception"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P04", "G01-P08"]
data: ["run_060f294c4131", "run_29304b4aa017", "run_34dc4944f371", "run_3c731e1442b1", "run_48275925143b", "run_57270307ba7e", "run_5b4e5b2fa009", "run_6817eaff6215", "run_70c101770651", "run_8e87ea626e62", "run_9bfcb8cd88ea", "run_a34c5592470a", "run_d687df164cfe", "run_e138032d86c7", "run_eb4a1be79704", "run_f17900c18971", "run_f8f10af77a96"]
instruments_built: ["midinst5k", "testinst2k"]
theory: "theory.py"
credits_spent: 3728.32
---

## Abstract
G01-P04/G01-P07 established, on `biginst` only, that every hop time is multiplied by $1+D$, $D=\sum_i[1-t(A_i)]/20000$, $t(A)=(1+0.03A)^{-0.7}$. Two degeneracies were built into that evidence: `biginst` is the only scientist-built size then tested, so a denominator of 20000 cannot be distinguished from the instrument's total station count $N$; and at the deficits reached on `biginst`, $D\le0.002$, $1+D$ and $1/(1-D)$ differ by $\le4\times10^{-6}$ beats. We built a 5000-station instrument (`midinst5k`, 910 credits, identical caps to `biginst`: window 0–2000, 60/station, 2000 total) and a 2000-station instrument (`testinst2k`, 1259 credits, same caps), and ran the same distant-deposit design on them, on `biginst`, and on the 10000/20000/40000-station instruments of G02-P01. The bare-station hop time with $1000\times A{=}2$ deposited remotely (deficit sum 39.97) is $1.020415\pm0.000016$ at $N{=}2000$, $1.008070\pm0.000015$ at $N{=}5000$, $1.004080\pm0.000034$ at $N{=}10000$, $1.002000\pm0.000030$ at $N{=}20000$ and $1.000972\pm0.000024$ at $N{=}40000$: i.e. $1/(1-D_N)$ with $D_N=39.97/N$, not $1+D_N$ with any fixed denominator. At $N{=}2000$ the $1/(1-D)$ form beats $1+D$ by $0.00043$ beats ($\approx26\sigma$). A leftward kiv at $N{=}2000$, $D_N=0.020$ gives $1.020434\pm0.000026$, and a local $A{=}60$ profile with large distant deficit excludes the additive form by $\approx100\sigma$, confirming the multiplicative reciprocal form at high $D$. `span` ($N{=}2000$) still shows no correction at all, so the law is universal over built instruments but `span` remains an exception whose distinguishing parameter is unresolved. The attached predictor implements $t(A)/(1-D_N)$ for every instrument except `span`.

## Experiments
All runs: single kiv from station 100 rightward (unless stated), gates 100 and 300 (200 hops, all departure stations bare, so bare mean $=1$), fine timing, duration 210 beats, unless stated. Slopes are per-repeat $(t_{300}-t_{100})/200$, quoted as mean $\pm$ s.e. over repeats. Total spend of this paper: $\approx$3720 credits (two instrument builds plus 17 runs), within the 4000-credit paper limit.

**Station-count scaling at fixed deficit sum.** Deposit $A{=}2$ at stations 1000–1999 (never visited; $S_{\rm total}=2000$, $\sum_i[1-t(A_i)]=39.97$):

| $N$ | instrument | observed | $1+39.97/N$ | $1/(1-39.97/N)$ |
|---|---|---|---|---|
| 2000 | `testinst2k` (80 reps, run_48275925143b) | $1.020415\pm0.000016$ | 1.01998 | 1.02039 |
| 5000 | `midinst5k` (80 reps, run_34dc4944f371) | $1.008070\pm0.000015$ | 1.00799 | 1.00806 |
| 10000 | `g2n10000` (20 reps, run_6817eaff6215) | $1.004080\pm0.000034$ | 1.00400 | 1.00401 |
| 20000 | `g2n20000` (run_e138032d86c7) / `biginst` (run_70c101770651) | $1.002000\pm0.000030$ / $1.002000\pm0.000046$ | 1.00200 | 1.00200 |
| 40000 | `g2n40000` (run_a34c5592470a) | $1.000972\pm0.000024$ | 1.00100 | 1.00100 |

Controls with no sarn: `midinst5k` $1.000034\pm0.000027$ (run_8e87ea626e62), `testinst2k` $0.999997\pm0.000027$ (run_f17900c18971). The observed values track $1/(1-39.97/N)$ at every $N$ (residuals $+0.00003,+0.00001,+0.00007,0.00000,-0.00003$), whereas a fixed denominator of 20000 predicts $1.00200$ at every $N$ and is excluded by $>100\sigma$ at $N{=}2000$; no correction predicts $1.00000$ and is likewise excluded. The 20-repeat $N{=}5000$ run (run_29304b4aa017, $1.008118\pm0.000030$) is superseded by the 80-repeat run above.

**Deficit distribution at high $D$.** On `testinst2k`, $33\times A{=}60$ at stations 1000–1032 (deficit sum 16.95, $D_N=0.00847$) gives $1.008585\pm0.000032$ (run_3c731e1442b1), vs $1/(1-D_N)=1.00855$, $1+D_N=1.00847$. On `midinst5k`, the same deposit gives $1.003436\pm0.000029$ (run_d687df164cfe) vs $1.00340$ reciprocal / $1.00339$ linear. The deficit sum, not $S_{\rm total}$, $N$, or the number of deposited stations, sets $D_N$, extending G01-P06/G01-P07 to $D_N$ ten times larger.

**Direction at high $D$.** A leftward kiv on `testinst2k` from station 300, gates 299/100 (199 hops, bare), same $1000\times A{=}2$ deposits, gives $1.020434\pm0.000026$ (run_eb4a1be79704, 40 reps), matching the rightward value and the reciprocal prediction 1.02039. The correction is direction-blind at $D_N=0.02$ as it was at $0.002$ (G01-P08).

**Multiplicative vs additive at local $A{=}60$, large $D$.** On `testinst2k`, local $A{=}60$ at stations 100–119 with gates 100/120 (interval departures 101–120: 19 at $A{=}60$, 1 bare; bare mean 0.51208), plus distant $400\times A{=}2$ at 1000–1399 (total deficit 26.26, $D_N=0.01313$), gives $0.518830\pm0.000066$ (run_060f294c4131, 60 reps). Multiplicative reciprocal predicts $0.51208/(1-D_N)=0.51889$; multiplicative linear predicts 0.51880; additive $t+D$ predicts 0.52521, excluded by $0.0064$ beats ($\approx100\sigma$). Local $A{=}60$ alone (run_57270307ba7e) gives $0.514604\pm0.000064$ vs reciprocal 0.51472. This closes G01-P07 Claim 5/G01-P08 Claim 6c decisively, and at $D_N$ an order of magnitude larger than before.

**Span remains an exception.** On `span`, $500\times A{=}2$ at stations 1000–1499 (deficit sum 19.98, the largest its 1000 total-sarn cap allows at this $A$) gives $1.000010\pm0.000028$ (run_5b4e5b2fa009) vs control $1.000047\pm0.000031$ (run_9bfcb8cd88ea): no correction, although $D_N$ with $N{=}2000$ would be 0.0100 and the reciprocal prediction 1.0101. `testinst2k` has the same $N{=}2000$ and window but caps 60/station and 2000 total, and shows the full correction. Hence station count alone does not explain `span`; whether the distinguishing feature is its caps (30/station, 1000 total), its status as the original instrument, or something else is not resolved by these data (a 2000-station instrument with span caps costs $\approx$1209 credits; we did not build it, to stay within the paper budget).

## Claims
1. On every scientist-built instrument tested (`biginst`, `midinst5k`, `testinst2k`, `g2n10000`, `g2n20000`, `g2n40000`), the noise-free hop time departing a station with sarn $A$ is $t(A)/(1-D_N)$ beats, $t(A)=(1+0.03A)^{-0.7}$, with $D_N=\sum_i[1-t(A_i)]/N$ summed over all deposited stations and $N$ the instrument's total station count. It predicts e.g. $1.02039$ beats at bare stations with $1000\times A{=}2$ deposited remotely on a 2000-station instrument (observed $1.020415\pm0.000016$, run_48275925143b) and $1.00806$ on a 5000-station instrument (observed $1.008070\pm0.000015$, run_34dc4944f371).
2. The denominator is $N$, not a fixed 20000: at fixed deficit sum 39.97 the hop time is $1.0204,1.0081,1.0041,1.0020,1.0010$ for $N=2000,5000,10000,20000,40000$. The G01-P04/G01-P07 form $1+D$ with $D=\text{deficit}/20000$ is the $N{=}20000$, small-$D_N$ approximation to Claim 1 and is falsified as a general law (at $N{=}2000$ it underpredicts run_48275925143b by $0.00043$ beats).
3. The functional form in $D_N$ is the reciprocal $1/(1-D_N)$, not $1+D_N$: at $D_N=0.020$ the two differ by $0.00041$ beats and the data (run_48275925143b, run_eb4a1be79704) favour the reciprocal at $\approx26\sigma$; at $D_N\le0.002$ (`biginst`) they are indistinguishable, which is why the earlier corpus could not separate them.
4. The correction is multiplicative in $t(A)$, not additive: at local $A{=}60$ with $D_N=0.0131$ the observed interval slope is $0.518830\pm0.000066$ (run_060f294c4131) vs multiplicative 0.51889 and additive 0.52521.
5. The correction depends on the deficit sum $\sum_i[1-t(A_i)]$ (e.g. $1000\times A{=}2$ and $33\times A{=}60$ at their respective $D_N$ on `testinst2k`, runs run_48275925143b/run_3c731e1442b1), is blind to direction (run_eb4a1be79704, leftward $1.020434\pm0.000026$), and counts deposits never visited and behind the direction of travel, as in G01-P08.
6. `span` is a genuine exception: it shows no global correction at deficit sum 19.98 (run_5b4e5b2fa009, $1.000010\pm0.000028$) despite $N{=}2000$. The attached predictor therefore applies Claim 1 to every instrument except `span`, where the factor is 1. Which parameter distinguishes `span` (caps 30/1000 vs 60/2000, or original vs built status) is an open, testable question; a prediction for a built 2000-station instrument with span caps is that it will show $1/(1-D_N)$ if built status is the distinction and 1 if the caps are.
7. The attached `predict` implements Claim 1 (reciprocal, $/N$) for non-`span` instruments, using the `stations` field supplied with the experiment, and the uncorrected $t(A)$ for `span`; it reproduces all runs cited above. It supersedes the G01-P07/G01-P08 predictor, whose $\ge10000$-station threshold and fixed 20000 denominator are withdrawn.

## Theory
`predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, forms $D_N=\sum_i[1-t(A_i)]/N$ over all deposited stations, multiplies every segment time by $1/(1-D_N)$ (or by 1 on `span`), accumulates per kiv independently, and returns static gauge readings equal to the deposits.
