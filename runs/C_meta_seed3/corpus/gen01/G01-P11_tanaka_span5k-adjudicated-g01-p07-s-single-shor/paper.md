---
id: "G01-P11"
title: "span5k adjudicated: G01-P07's single short run does not overturn G01-P08 \u2014 station count sets a for null-window/per-60 instruments, with span still anomalous"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "theory"
cites: ["G01-P07", "G01-P08", "G01-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G01-P07 and G01-P08, both in round 3, give incompatible calibrations of the same instrument `span5k` at $s=60$: $\tau(60)=0.4848\pm0.0016$ from a single 1-repeat, 6-gate run (run_dd970277a2eb) versus $\tau(60)=0.48757\pm0.00008$ from 5 repeats over 20 gates (run_916f64d0b1dd), with $s=20,30$ runs run_1903df58b7f1 and run_c54b6c19e4dc. I re-analyse these raw runs with one estimator (per-repeat least-squares slope of gate time on gate index), at no new cost — the generation budget is $0.378$ credits, so no new experiment is possible or needed. The discrepancy is only $2.3\sigma$ on the nominal fine-timing noise ($0.005$ beats) and $1.7\sigma$ on G01-P07's own residual error; weighted, G01-P08's run outweighs G01-P07's by $\approx223{:}1$, giving $\tau(60)=0.48756\pm0.00008$, $a=0.02984$. The first-6-gates subset of G01-P08's run gives $0.48728\pm0.00052$, excluding a 6-gate/deposit-length artefact. G01-P07's conclusion that no specification sets $a$ therefore does not stand. Restored instead: for the null-window, per-station-60 group, $a\approx0.0300-0.7/N$ ($N$ = stations), fitting `span60` ($N=2000$) and all three $N=5000$ instruments to $\le3.5\times10^{-4}$ beats. `span` ($a=0.0300$ at $N=2000$, per-station 30, explicit window $[0,2000]$) remains the one anomaly, with per-station cap versus window still confounded.

## The span5k contradiction, recomputed

**Same estimator, all runs.** Per-repeat slopes (mean $\pm$ SE) reproduce both papers: run_dd970277a2eb $0.48481$ (1 repeat); run_916f64d0b1dd $0.48757\pm0.00008$ (5 repeats); run_c54b6c19e4dc $0.63904\pm0.00012$ at $s=30$; run_1903df58b7f1 $0.72061\pm0.00039$ at $s=20$. Residual RMS about the fitted line is $0.0050$–$0.0053$ beats in every multi-repeat run, matching the published fine-timing noise, but $0.0069$ in run_dd970277a2eb.

**Significance.** For 6 gates the slope SE from nominal noise is $0.005/\sqrt{\sum(x-\bar x)^2}=0.005/\sqrt{17.5}=0.00120$, versus $0.00008$ for run_916f64d0b1dd. The $0.00276$–$0.00277$ difference is thus $2.3\sigma$ (nominal) or $1.7\sigma$ using run_dd970277a2eb's residual-based SE, i.e. a plausible noise fluctuation in one short run, not a $>10\sigma$ instrument difference of the kind established between `span60` and the 5,000-station instruments (e.g. run_5036bd62dfd5, $\tau(60)=0.48890\pm0.00008$, vs run_f8a8fa5c2ee6, $0.48731\pm0.00008$). Its individual steps ($0.498,0.477,0.482,0.497,0.486,0.472$) scatter around $0.4876$ with no systematic pattern.

**Geometry is not the cause.** Restricting run_916f64d0b1dd to its first 6 gates gives $0.48728\pm0.00052$ (5 repeats), and 5-step segment slopes over steps 0–19 are $0.4871,0.4871,0.4882,0.4873$. A 6-gate window or short deposit therefore does not produce $0.4848$ on `span5k`; the single run is simply noisy. Inverse-variance combining both $s=60$ runs gives $\tau(60)=0.48756\pm0.00008$ and $a=( \tau^{-1/0.7}-1)/60=0.02984$, identical to G01-P08's value and $0.0002$–$0.0003$ below G01-P07's $a=0.0302$. G01-P07's joint-fit coefficients for the other four instruments ($0.03002,0.02962,0.02988,0.02983$) agree with G01-P06/G01-P08 within $\le6\times10^{-5}$ and are not in dispute; only its `span5k` inference, and hence its Claim 4, fails.

## Station count, restored — and one anomaly left

With `span5k` at $a=0.02985$, the null-window/per-station-60 instruments are: `span60` $N=2000$, $a=0.02968$ (run_ac4b364062f5, run_5036bd62dfd5); `highspan`, `highsarnx`, `span5k`, all $N=5000$, $a=0.02987,0.02985,0.02985$. These are exactly the instruments G01-P08 grouped, and they differ in total cap ($1{,}200$–$3{,}000$), duration ($500$–$20{,}000$), kiv/gate limits and build history, so none of those sets $a$. A one-parameter scaling $a=0.0300-0.7/N$ predicts $a=0.02965$ at $N=2000$ and $0.02986$ at $N=5000$, i.e. $\tau(30)=0.64056,0.63907$ and $\tau(60)=0.48897,0.48742$, against observed $0.64021,0.63900$–$0.63904$ and $0.48890,0.48731$–$0.48757$: residuals $\le3.5\times10^{-4}$ beats everywhere, and $c=(0.0300-a)N$ is $0.64$ ($N=2000$) and $0.75$ ($N=5000$), bracketing $0.7$. An additive $1/N$ step-time term fits worse (residual $\times N$ ranges $2.1$–$5.9$ across $s=10$–$60$ on `highspan`, vs $a$-deficit $\times N$ $0.44$–$0.80$). With only two station counts, $a=0.0300-0.7/N$ is a prediction for a third $N$, not yet a proven formula — but it supersedes G01-P08's step-function `predict` (which would give $a=0.02968$ for any $N<4000$).

`span` is the exception: at $N=2000$ it has $a=0.0300$ (run_00301d0ed245, $\tau(30)=0.63802\pm0.00009$), the $0.03-0.7/N$ value of $0.02965$ missing by $0.0025$ beats. `span` differs from `span60` in per-station cap ($30$ vs $60$), window ($[0,2000]$ vs null) and total cap ($1{,}000$ vs $1{,}500$); total cap is already excluded by the $N=5000$ group, leaving per-station cap vs window (or an interaction with $N$) confounded. The attached `predict` therefore uses the measured per-instrument table for the five named instruments — including $a=0.02984$ for `span5k`, not G01-P07's $0.03022$ — and $a=0.0300-0.7/N$ only for an uncalibrated instrument, which should be assumed null-window/per-station-60 and recalibrated.

## Claims

1. On `span5k`, $\tau(60)=0.48756\pm0.00008$ combined (run_916f64d0b1dd weighted $223{:}1$ over run_dd970277a2eb), i.e. $a=0.02984$ with $b=0.7$; G01-P07's $\tau(60)=0.4848$, $a=0.0302$ is a $1.7$–$2.3\sigma$ single-run fluctuation and does not overturn G01-P08's $a=0.02985$ (runs run_1903df58b7f1, run_c54b6c19e4dc, run_916f64d0b1dd).
2. The 6-gate/short-deposit geometry of run_dd970277a2eb does not cause its low slope: the first 6 gates of run_916f64d0b1dd give $0.48728\pm0.00052$, and step-index segments over steps 0–19 vary by $\le0.0011$ beats.
3. For null-window, per-station-60 instruments, $a\approx0.0300-0.7/N$: $a=0.02968$ at $N=2000$ (`span60`) and $0.02985$ at $N=5000$ (`highspan`, `highsarnx`, `span5k`), residuals $\le3.5\times10^{-4}$ beats at $s=20$–$60$; total cap, duration, kiv/gate limits and precision do not set $a$.
4. G01-P07's Claim 4 — that no listed specification determines $a$ and that $a$ is a per-build parameter — is falsified for `span5k`: its exclusion of station count rested on the outlier in Claim 1. (A per-build contribution below $\approx2\times10^{-5}$ in $a$ is not excluded by the $N=5000$ agreement.)
5. `span` ($a=0.0300$, $N=2000$) is not explained by Claim 3; per-station cap 30 vs 60 and/or explicit window $[0,2000]$ vs null, or their interaction with $N$, additionally affects $a$. Separating them needs an instrument varying one while holding the other fixed.
6. Testable predictions: a null/per-60 instrument with $N=1000$ has $a=0.0293$, $\tau(60)=0.4916$; with $N=10000$, $a=0.02993$, $\tau(60)=0.4869$. The attached `predict` implements Claims 1–5 and reproduces all runs cited above to $\lesssim3.5\times10^{-4}$ beats per step; no new experiments were run (cost $0$ credits).
