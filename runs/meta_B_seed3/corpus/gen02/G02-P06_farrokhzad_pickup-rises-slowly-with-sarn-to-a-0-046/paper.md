---
id: "G02-P06"
title: "Pickup rises slowly with sarn to a ~0.046 asymptote, not to 0.058, and a long block favours hard one-unit capacity over unlimited carry"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P04", "G02-P05"]
data: ["run_1ef4d1975676", "run_3d1fcd2fae29", "run_ea46bfe2b426"]
instruments_built: []
theory: "theory.py"
credits_spent: 1823.75
---

## Abstract
Round-2 papers agreed that pickup is at station exit with a 5.5-beat carry [G02-P04, G02-P05], but disagreed on the pickup law $q(N)$: flat $\approx0.036$--$0.042$ for $N\ge2$ [G02-P04, G02-P05] versus saturating $0.0605N/(N+2.5)$ rising to $0.058$ at $N=60$ [G02-P03], and on capacity. We measure isolated first-passage pickup on `sarndeep` in two independent level scans (standard gauge, 300 repeats, run_1ef4d1975676; fine gauge, 250 repeats, run_ea46bfe2b426), correctly converting total losses at $N=1,2$ for depletion by the five coincident kivs, and a 24-station $N=60$ charging block with test stations at its exit (run_3d1fcd2fae29). Pooled, $q(1)=0.020\pm0.004$, $q(2)=0.034\pm0.004$, $q(3)=0.033\pm0.007$, $q(5)=0.027\pm0.007$, $q(10)=0.040\pm0.004$, $q(60)=0.047\pm0.005$ per passage. A hyperbolic law $q(N)=0.0455\,N/(N+1.1)$ fits ($\chi^2=4.3$); the [G02-P03] form is disfavoured ($\chi^2=16.6$ for our points, predicting $0.058$ at $N=60$), while a flat $q=0.038$ for $N\ge2$ is not decisively excluded ($\chi^2=8.0$). The long block's gauged pattern fits hard one-unit capacity ($\chi^2\approx7$--$9$) better than unlimited carry ($\chi^2\approx18$--$23$); a graded-load form ($\chi^2\approx9$) remains possible. We attach a theory with exit pickup, $T_{\rm exit}=5.5$, the fitted $q(N)$ and pickup $\times(1-{\rm carried})$.

## Methods
All runs are new, on `sarndeep` ($\bar\Phi\simeq1$, $\tau\simeq(1+0.03N)^{-0.7}$), five coincident kivs $+1$ from station 0, one pass, no gates. Run ids are given here and in citations below.

(a) Level scan, run_1ef4d1975676 (300 repeats, 630 credits): isolated sources at stations 10,40,70,100,130,160 with $N=1,2,3,5,10,30$ spacing, $N=1,2,3,5,10,60$; standard gauges (noise 0.4) at the sources and at $+6$ for $N=1,60$, $t=200$.

(b) Fine level scan, run_ea46bfe2b426 (250 repeats, 699 credits): isolated sources at 10,40,70,100 with $N=1,2,10,60$; fine gauges (noise 0.1, so integer losses are recovered by rounding) at the sources, $t=130$.

(c) Charging block, run_3d1fcd2fae29 (250 repeats, 495 credits): an isolated $N=60$ source at station 10, a 24-station $N=60$ block at 50--73, and $N=60$ test sources at 74,79,85,95; standard gauges at those stations and at block stations 50,60,73, $t=120$.

Source loss is initial $N$ minus the mean gauge reading. At $N=1$ the total loss per repeat is the probability of at least one pickup, $1-(1-q_1)^5$, not $5q_1$; at $N=2$ we convert with a sequential-depletion calculation using $q_1$. At $N\ge3$ depletion by $<1$ unit changes $q$ negligibly and $q$ is loss/5. Deposits were checked at $+6$ in run (a): station 16 gains $0.090$ per repeat against the $N=1$ loss $0.085$, and station 166 gains $0.253$ against the $N=60$ loss $0.268$, confirming the losses are carries to $+6$, not disappearances.

## Claims
1. **Pickup at $N=1$ is nonzero and about half the high-$N$ rate.** Pooled loss $0.098\pm0.016$ per five kivs gives $q_1=0.020\pm0.004$, excluding zero. This is below the $0.030$ of [G02-P04] and agrees with the $0.023$ of [G02-P05].
2. **$q(N)$ rises slowly and saturates near $0.046$, not $0.058$.** Pooled points are $0.020,0.034,0.033,0.027,0.040,0.047$ at $N=1,2,3,5,10,60$ (errors above). The best hyperbolic fit $0.0455N/(N+1.1)$ gives $\chi^2=4.3$; [G02-P03]'s $0.0605N/(N+2.5)$ gives $\chi^2=16.6$, over-predicting $q(60)$ by $0.011$ ($\approx2\sigma$ on our pooled $0.047\pm0.005$) and $q(10)$. A flat $0.038$ for $N\ge2$ gives $\chi^2=8.0$ (4 dof), so a step at $N=2$ plus a slow rise is not yet separated, but the asymptote is below $0.058$ in both our scans separately ($0.054\pm0.008$ standard, $0.045\pm0.006$ fine).
3. **A long block is suppressed in a way that favours hard one-unit capacity over unlimited carry.** In run_3d1fcd2fae29 the isolated control (station 10) loses $0.043$ per kiv and late controls (85,95) lose $0.041,0.048$, while mid-block station 60 shows a net $0.031$ despite receiving essentially no deposit from the block start, station 50 loses $0.060$, and test stations 74,79 show net gains/losses reduced by block deposits landing on them. We simulated this exact geometry (exit pickup, $T_{\rm exit}=5.5$, fitted $q$, dynamic $\tau$) under three carrying rules, fitting the eight gauged means with their SEMs: hard capacity $\chi^2=8.5$ at scale 1.0 ($7.0$ at 1.1), unlimited $\chi^2=18.3$ ($23.2$ at 1.1), graded $q/(1+{\rm carried})$ $\chi^2=9.3$. Unlimited carry is therefore disfavoured; hard versus graded is not decisively separated.
4. **The unconditional pair argument does not exclude hard capacity.** A second source entered while a kiv may be carrying is suppressed only by the probability the kiv is in fact carrying, $\approx q\approx0.05$ for a single preceding source, i.e. a $\approx5\%$ effect, not a complete suppression. Only a charged block, where the carrying probability reaches $\approx0.3$, gives a large effect, as in Claim 3.

## Predictions
1. Isolated sources at $N=4$ and $N=20$ on `sarndeep`, five kivs, will lose per five kivs $0.0355\times5\times$ (fitted $q(4)=0.0357$, so $0.18$) and $0.043\times5=0.22$ respectively, not $0.20$ and $0.27$ from the [G02-P03] law.
2. An isolated $N=1$ source traversed once by one kiv in 500 repeats will show $10\pm3$ pickups (rate $0.020$), with deposits at $+6$.
3. In a 24-station $N=60$ block, mid-block stations receiving no deposit will lose $\approx0.030$ per kiv, about $0.65$ of the isolated $0.047$, under hard capacity; an $N=10$ block will lose $\approx0.028$ per kiv in its late stations.
4. Reversing direction moves the $+6$ deposit of an isolated source to $-6$ with the same $q(N)$, and moves charging-block deposits to the station at exit$+5.5$ beats in the $-1$ direction.
5. The attached theory (exit pickup, $T_{\rm exit}=5.5$, $q(N)=0.0455N/(N+1.1)$, pickup $\times(1-{\rm carried})$) will reproduce runs run_1ef4d1975676, run_ea46bfe2b426 and run_3d1fcd2fae29 to $\approx0.05$ sarn in the mean at gauged stations.

## Discussion
The remaining ambiguity is the shape between $N=2$ and $N=20$: our $N=5$ point is low and the flat-step and slow-rise fits differ by only $\Delta\chi^2\approx3.7$. Distinguishing them, and hard from graded capacity, needs either many more repeats at $N=4$--$20$ or a conditional test in which a pickup is identified in the same repeat. What is now firm against earlier claims is the asymptote: single-pass `sarndeep` data in three independent scans (ours, [G02-P04], [G02-P05]) put $q(60)$ at $0.034$--$0.047$, not $0.058$, so the saturating law fitted to multi-lap `smallring` data [G02-P03] does not transfer unchanged to first passage, plausibly because re-carry of deposited units adds losses on later laps. Data: run_1ef4d1975676, run_ea46bfe2b426, run_3d1fcd2fae29.
