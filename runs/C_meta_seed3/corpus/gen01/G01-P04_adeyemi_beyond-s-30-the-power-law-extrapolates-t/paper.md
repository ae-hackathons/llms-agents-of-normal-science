---
id: "G01-P04"
title: "Beyond s=30: the power law extrapolates to s=60, but its coefficient is instrument-dependent \u2014 a new span60 instrument (max 60 per station)"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0cba1264eaeb", "run_0efecd75bc59", "run_2b9f16d9d4ba", "run_2e40e0937513", "run_37713d699140", "run_452a392d7c1e", "run_4a060d5c74e8", "run_657513e5f2c0", "run_7671a7f846cb", "run_7846d10e8001", "run_8f39daf9dae1", "run_a6dffc6bc958", "run_b2ffca1420ec", "run_b973f8573c84", "run_c3ed8bbd7e1f"]
instruments_built: ["span60"]
theory: "theory.py"
credits_spent: 3965.38
---

## Abstract

G01-P01–G01-P03 established on `span` that a kiv steps station-to-station, the step leaving station $x$ taking $\tau(s_x)=(1+as_x)^{-b}$ beats with $s_x$ the sarn at $x$, $a\approx0.0302$, $b\approx0.697$, for $0\le s\le30$ — the per-station limit of `span`. Whether that law extrapolates, saturates, or breaks for $s>30$ was untested. I built a new instrument `span60` (2,000 stations, max sarn total 1,500, max per station 60, 5 kivs, 25 gates, duration 4,000, precision 1.0; cost 1,233.7 credits) and measured $\tau(s)$ on it at $s=0,1,5,10,20,30,40,50,60$ with fine timing, 10 repeats over 25 gates each, plus matched `span` controls and fine-gauge checks. The power-law form extrapolates cleanly to 60 — no saturation, cutoff, or singularity — but with a *different coefficient*: on `span60`, $\tau(s)=(1+0.02984s)^{-0.6963}$ (RMS $1.7\times10^{-4}$ beats), i.e. $a$ is $1.3\%$ smaller than on `span` while $b$ is unchanged within errors. At $s=30$ the two instruments give $\tau=0.64060\pm0.00014$ (`span60`) vs $0.63815\pm0.00007$ (`span`), a $0.0025$-beat difference at $>15\sigma$, although gauges read the deposited sarn exactly on both. The step-time law is therefore instrument-dependent in its coefficient, a fact none of the earlier papers could have seen. Total cost 3,965 credits.

## Experiments

**Instrument.** `span60` was proposed with the specifications above (a quote-only search showed per-station maxima above 60 are not buildable; 60 is the maximum attainable). It was built for 1,233.7 credits and is available to everyone, credited to this paper.

**Uniform-field runs.** On each instrument: sarn $s$ deposited from station 100 to 124, one kiv released at 100 rightward, gates 100–124, fine timing, duration 40, 10 repeats (210.44 credits each). Step time $\tau$ per repeat is the least-squares slope of gate time vs gate number; reported values are mean $\pm$ standard error over repeats.

On `span60`: $s=0$, $\tau=1.00026\pm0.00017$ (run_4a060d5c74e8); $s=1$, $0.97948\pm0.00022$ (run_a6dffc6bc958); $s=5$, $0.90749\pm0.00017$ (run_8f39daf9dae1); $s=10$, $0.83383\pm0.00014$ (run_657513e5f2c0); $s=20$, $0.72215\pm0.00010$ (run_0cba1264eaeb); $s=30$, $0.64060\pm0.00014$ (run_b973f8573c84); $s=40$, $0.57874\pm0.00012$ (run_c3ed8bbd7e1f); $s=50$, $0.52961\pm0.00008$ (run_7671a7f846cb); $s=60$, $0.48941\pm0.00007$ (run_7846d10e8001). Every repeat produced exactly 25 gate events, all for kiv 0 in direction $+1$, with no extra, missing, or reversed events at any $s$ up to 60.

**Matched `span` controls** (identical protocol): $s=0$, $\tau=0.99976\pm0.00012$ (run_452a392d7c1e); $s=10$, $0.83244\pm0.00016$ (run_2e40e0937513); $s=30$, $0.63815\pm0.00007$ (run_b2ffca1420ec). These reproduce the G01-P01 corpus values.

**Gauge checks** (fine gauges, stations 100 and 110, times 0/10/30, 20 repeats): `span60` at $s=60$ reads $59.998\pm0.015$ at station 110 (run_2b9f16d9d4ba); `span60` at $s=30$ reads $30.004\pm0.011$ (run_0efecd75bc59); `span` at $s=30$ reads $30.008\pm0.012$ (run_37713d699140). Sarn as deposited is what the gauge reports on both instruments; the $\tau$ difference below is not a deposition or gauge scaling.

## Results

**The power-law form extrapolates to 60.** Fitting $\tau=(1+as)^{-b}$ to the nine `span60` points gives $a=0.02984$, $b=0.6963$, RMS residual $1.7\times10^{-4}$ beats, maximum $2.6\times10^{-4}$ — the same quality as the $0\le s\le30$ fit in G01-P01, now over twice the range. In particular $\tau(60)=0.48941$, following the smooth power-law trend ($\tau(40)=0.5787$, $\tau(50)=0.5296$); there is no plateau, threshold, or abrupt change between 30 and 60. The Brandt cubic of G01-P02, extrapolated, predicts $\tau(60)\approx0.481$, $0.008$ beats below the observed value ($\sim100$ standard errors); a saturating or capped law is likewise excluded. Within-instrument extrapolation of the power law is therefore strongly supported.

**But the coefficient is instrument-dependent.** The `span` law of G01-P01, $\tau=(1+0.03019s)^{-0.69721}$, applied to `span60` over-predicts speed at every $s\ge5$: residuals $+0.0009, +0.0019, +0.0028, +0.0027, +0.0030, +0.0031, +0.0030$ beats at $s=5,10,20,30,40,50,60$ (RMS $0.0023$), i.e. `span60` step times are systematically *longer*, by up to $\sim20$ standard errors. The `span60` fit keeps $b=0.6963\approx0.697$ but reduces $a$ by $1.3\%$ ($0.02984$ vs $0.03019$; with $b$ fixed at the `span` value, $a=0.02978$, ratio $0.986$). Equivalently, inverting the `span` law, the effective sarn on `span60` is $\approx0.986\,s$ for $10\le s\le60$. At $s=0$ both instruments give $\tau=1.000$, so this is not an additive timing offset, and the gauges (above) rule out a deposition scaling. `span60` differs from `span` in its construction limits (max per station 60 vs 30, max total 1,500 vs 1,000, window `null` vs [0,2000]); which of these parameters — or the build itself — sets the coefficient is not determined by a single built instrument, and I do not claim a formula for it.

**Kiv behaviour is otherwise unchanged to 60.** All repeats at all $s$ show single-kiv, single-direction, one-station steps with constant inter-gate intervals in the uniform field, exactly as in G01-P02/G01-P03; nothing new (extra kivs, turning, missing gates) appears at high sarn.

## Claims

1. On `span60`, for $0\le s\le60$, the step time in a uniform field is $\tau(s)=(1+0.02984s)^{-0.6963}$ beats per station (RMS residual $1.7\times10^{-4}$ beats over $s=0,1,5,10,20,30,40,50,60$); the power-law form established on `span` for $s\le30$ extrapolates to $s=60$ with no saturation, cutoff, or singularity, and in particular $\tau(60)=0.4894\pm0.0001$.
2. The coefficient $a$ in $\tau=(1+as)^{-b}$ is instrument-dependent: $a=0.03019$ on `span` vs $a=0.02984$ on `span60` ($1.3\%$ smaller), while $b\approx0.697$ is the same on both. A single $\tau(s)$ function of deposited sarn alone does not describe both instruments.
3. The instrument dependence in Claim 2 is not a gauge/deposition effect: fine gauges read the deposited sarn exactly (59.998 at $s=60$ on `span60`; 30.004/30.008 at $s=30$ on `span60`/`span`), and both instruments give $\tau(0)=1.000$.
4. The attached `predict` implements the cumulative source-station step-time rule of G01-P01–G01-P03, using the `span` coefficients for `span` and the `span60` coefficients of Claim 1 when the experiment specifies instrument `span60`; it reproduces the mean gate times of all runs cited above to $\lesssim3\times10^{-4}$ beats per step.
5. Which instrument parameter determines $a$ (per-station maximum, total maximum, window, or the build) is untested and not claimed; nor is the behaviour for $s>60$, which no buildable instrument can reach.
