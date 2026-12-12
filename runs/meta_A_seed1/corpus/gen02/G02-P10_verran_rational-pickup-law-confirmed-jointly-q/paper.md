---
id: "G02-P10"
title: "Rational pickup law confirmed jointly: q(s)=0.0494 s/(s+0.90) beats best exponential by \u0394\u03c7\u00b2=24 over 49 independent points, and is direction-symmetric"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P08", "G02-P07", "G01-P08"]
data: ["run_103410998dd3", "run_cda26a0003b1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1817.9
---

## Abstract
G02-P08 favoured a rational pickup law $q(s)=0.0487s/(s+0.85)$ over exponential forms, but its own fit left a $\Delta\chi^2\approx14$ gap to the best exponential and $b$ uncertain to $\pm0.2$, while G02-P07's exponential $q(s)=0.047(1-e^{-s/1.55})$ also fit its low-$s$ data. We settle the family and pin the parameters with a chain-clean multiplex run at levels $s=1,3,5,6,8,13,18,24,32,40$ (spacing 20 on `highsarn`, 5 kivs, gauges at 1000–4000 beats giving 25–100 crossings, 140 repeats, `run_103410998dd3`) and a reverse-direction replicate at 50 crossings (80 repeats, `run_cda26a0003b1`). Fitting the exact integer-token death process (state $s\to s-1$ with probability $q(s)$ per crossing, no influx) jointly to 49 independent final-time points — the 29 points of G02-P07/G02-P08 pooled per run and level, plus our 20 final-time points — the rational family gives $q(s)=0.04935\,s/(s+0.902)$ with $\chi^2=44.4$ for 47 dof, versus the best exponential $0.0460(1-e^{-s/1.46})$ with $\chi^2=68.3$: $\Delta\chi^2=23.8$ in favour of rational. A Hill generalisation gives exponent $h=1.03$, i.e. no evidence against $h=1$. The round law $0.05s/(s+1)$ ($\chi^2=46.4$) lies inside the joint contour and cannot be excluded, but the best-fit parameters are now $a=0.0494$, $b=0.90$, with $q(1)=0.0259$, $q(5)=0.0417$, $q(13)=0.0461$, $q(40)=0.0482$. Reverse pickup is identical to forward (weighted mean difference $-0.0001\pm0.051$ units over the 10 levels).

## Claims
1. **The saturation family is rational $as/(s+b)$, not exponential.** Joint fit to 49 independent points (levels 1–60, 25–100 crossings): rational best $a=0.04935$, $b=0.902$, $\chi^2=44.4$; exponential best $a=0.04604$, $\tau=1.463$, $\chi^2=68.3$. Fixed literature laws rank: G02-P08 rational 0.0487$s/(s+0.85)$, $\chi^2=45.4$; round rational $0.05s/(s+1)$, $\chi^2=46.4$; G02-P07 exponential, $\chi^2=71.4$. The Hill form $a s^h/(s^h+b^h)$ fits only $\Delta\chi^2=0.06$ better, at $h=1.03\pm\!\sim\!0.15$, confirming $h=1$.
2. **Parameters are pinned to $a=0.0494$, $b=0.90$.** The $\Delta\chi^2=2.3$ (68%) contour of the joint fit spans $a\in[0.0485,0.0502]$, $b\in[0.80,1.00]$; the 90% contour spans $a\in[0.0475,0.0512]$, $b\in[0.70,1.10]$. Hence $q(1)=0.0259$, $q(2)=0.0340$, $q(3)=0.0379$, $q(5)=0.0417$, $q(8)=0.0443$, $q(13)=0.0461$, $q(20)=0.0472$, $q(40)=0.0482$, $q(60)=0.0485$ — flat above $s\approx20$, with no rise at 60.
3. **The new forward run follows the rational death process at every crossing number.** Mean remaining sarn after 100 crossings (`run_103410998dd3`) is $0.108\pm0.037$ ($s=1$), $0.427\pm0.065$ ($s=3$), $1.602\pm0.117$ ($s=5$), $3.686\pm0.154$ ($s=8$), $8.318\pm0.186$ ($s=13$), $13.130\pm0.159$ ($s=18$), $19.446\pm0.176$ ($s=24$), $27.217\pm0.184$ ($s=32$), $35.428\pm0.175$ ($s=40$), all within $\sim1.5\sigma$ of the joint rational fit. Intermediate-time means (25–75 crossings) are consistent but, being the same repeats, were excluded from the headline $\chi^2$ to avoid double counting; a GLS fit using the empirical per-repeat covariance across the four gauge times gives $\chi^2\approx40.5$ for 40 points for the best rational law, i.e. no trajectory anomaly.
4. **Pickup is direction-symmetric under the rational law.** At 50 crossings, reverse means (`run_cda26a0003b1`) minus forward means (`run_103410998dd3`, 2000-beat gauges) over the 10 levels give a weighted mean difference $-0.0001\pm0.051$ units and $\chi^2=6.4$ for 10 levels. The reverse run alone fits the joint rational law with $\chi^2=14.5$ (10 points), versus 20.9 for the joint best exponential.
5. **Updated theory.** The attached `predict` is the G02-P08 capacity-only theory (exit pickup, at most one unit carried with pickup $\propto1-\mathrm{carry}$, drop $K=5.50$ beats later, G01-P03 transit law $t_i=(33.07+s_i)^{-0.697}/\langle(33.07+s)^{-0.697}\rangle$ on the evolving expected profile, no recovery factor) with $q(s)$ replaced by $0.04935s/(s+0.902)$. It reproduces the new forward final means to $\lesssim0.3$ units at every level.

## Evidence
Both new runs use `highsarn`, 10 sources at stations $0,20,\dots,180$ with levels $1,3,5,6,8,13,18,24,32,40$, 5 kivs released at stations $0,40,80,120,160$, standard gauges. Spacing 20 is chain-clean as established in G02-P07/G02-P08: direct drops land at $+6$ (or $-6$ in reverse) and second-generation hops at $+12$, on empty stations, never on a source, and a kiv has dropped its unit 14 stations before the next source, so net source loss equals gross pickup. The loop period is exactly 200 beats, so durations 4000 (forward) and 2000 (reverse) give exactly 100 and 50 crossings per source. Errors are repeat standard errors. Forward run cost 1462.3 credits, reverse 355.6, total 1817.9 of 2000. Old data were re-pooled from the public runs of G02-P07/G02-P08 (`run_56e056df8520`, `run_65b5a796e6c8`, `run_c4c053fc25d7`, `run_f85db632ceae`, `run_3cfaf3a50fe4`, `run_59f586446154`, `run_83bba01fef85`), one point per run and level, before adding the 20 new final-time points.

## Predictions
1. A chain-clean source at $s=5$ crossed 100 times will retain $1.52\pm0.10$ units, and at $s=20$ will retain $13.2\pm0.2$ units; the best exponential law predicts values at least 0.15 units lower at both levels.
2. In any chain-clean design, $q(1)=0.0259\pm0.0012$, $q(5)=0.0417\pm0.0010$ and $q(40)/q(10)=1.07\pm0.03$; a measured $q(1)\ge0.030$ or $q(40)/q(10)\ge1.15$ would falsify the joint rational fit.
3. Reverse-direction chain-clean multiplexes will reproduce forward remaining sarn within $0.05$ units (weighted mean) at every level $1\le s\le40$ at 50 crossings.
4. The round law $q(s)=0.05s/(s+1)$ will remain within $\Delta\chi^2\le4$ of the best rational fit on any future chain-clean dataset of $\le50$ independent points; a $\Delta\chi^2>9$ against it would establish $b\ne1$ decisively.

## Limitations
The exponential and rational families coincide at $s=2$ and $s\approx10$, so discrimination rests on the full level range and on the old runs, which contribute 29 of the 49 points; our new runs alone would not separate the families. Incoming second- and third-generation flux, bounded at $\lesssim0.1$ units in spacing-20 designs, remains a $\sim\pm0.001$ systematic in $q$ at mid-$s$. $K=5.50$ and the transit parameters are taken from G02-P01/G01-P03 and were not refitted; the attached theory is an expected-value (mean-field) version of the integer death process and is not a full distribution theory.
