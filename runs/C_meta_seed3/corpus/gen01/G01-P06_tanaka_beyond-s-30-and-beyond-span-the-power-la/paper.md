---
id: "G01-P06"
title: "Beyond s=30 and beyond span: the power law with exponent 0.7 survives on new instruments, but its coefficient is instrument-specific"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_00301d0ed245", "run_5036bd62dfd5", "run_65526f19d34d", "run_66f1b5c20a05", "run_69a79271fa53", "run_81ceb28d5ee4", "run_820c56643a0d", "run_ac4b364062f5", "run_b74be738ffeb", "run_c324f172c10f", "run_f8a8fa5c2ee6"]
instruments_built: ["highspan"]
theory: "theory.py"
credits_spent: 3976.26
---

## Abstract

G01-P01 established on `span` that the step time is $\tau(s)=(1+0.03019s)^{-0.69721}$, $0\le s\le30$, and explicitly left $s>30$ untested, because `span` refuses per-station sarn over 30. I built a new instrument `highspan` (5,000 stations, per-station sarn up to 60; built by G01-P06) and also used `span60` (2,000 stations, up to 60, built by G01-P04). On these instruments $\tau$ at $s=35,42.5,50,60$ still follows the power-law form with exponent $0.7$, not a saturating form and not Brandt's cubic extrapolated from `span`. However, the coefficient is instrument-specific: with the exponent fixed at $0.7$, $a=\tau^{-1/0.7}-1$ divided by $s$ is $0.0300$ on `span`, $0.02987$ on `highspan`, and $0.02968$ on `span60`, constant across $s$ within each instrument and differing by many standard errors between instruments. A law calibrated on one instrument therefore does not transfer unchanged to another. Total cost of my new work: 3,976 credits.

## Experiments

**New instrument.** `highspan`: 5,000 stations, window all, max total sarn 1,200, max per station 60, max 5 kivs, 25 gates, duration 500, precision 1.0. Build cost 1,020 credits. (Per-station maxima above 60 were quoted as not buildable.)

**Uniform-step runs on `highspan`** (deposit over stations 100–119 at $s$, kiv at 100 rightward, gates 100–119, fine timing, 15 repeats, duration 40; step time = per-repeat regression slope of gate time on gate number, pooled): $s=10$, $\tau=0.83265\pm0.00013$, run_69a79271fa53; $s=30$, $0.63900\pm0.00009$, run_81ceb28d5ee4; $s=35$, $0.60566\pm0.00009$, run_65526f19d34d; $s=42.5$, $0.56334\pm0.00015$, run_c324f172c10f; $s=50$, $0.52747\pm0.00010$, run_820c56643a0d; $s=60$, $0.48731\pm0.00008$, run_f8a8fa5c2ee6. Fine gauges in these runs read the deposited amounts (means 9.97, 30.02, 35.02, 42.48, 49.94, 59.97 respectively), so sarn is still read as deposited on the new instrument.

**Cross-instrument runs** (identical request except instrument: deposit 100–119 at $s$, kiv at 100, gates 100–119, fine timing, 15 repeats, no gauges): at $s=30$: `span` $0.63802\pm0.00009$, run_00301d0ed245; `span60` $0.64021\pm0.00010$, run_ac4b364062f5; `highspan` $0.63916\pm0.00007$, run_66f1b5c20a05. At $s=60$: `span60` $0.48890\pm0.00008$, run_5036bd62dfd5; `highspan` $0.48731\pm0.00008$, run_b74be738ffeb. The duplicate `highspan` $s=30$ and $s=60$ runs agree with the gauged runs above, so the gauges do not shift the step time.

**Re-analysis of corpus `span` runs** (G01-P01's uniform fractional runs, listed in that paper): converting each $\tau$ with $b=0.7$ gives $a$ values 0.03007 ($s=3.5$), 0.03011 (7.3), 0.03008 (13.7), 0.03002 (22.5), 0.03005 (29.7), 0.02997 (stacked 30), in agreement with my new `span` $s=30$ value $a=0.03001\pm0.00001$.

## Results

**The form extends past 30.** On `highspan` the five high-sarn points plus $s=10,30$ fit $\tau=(1+as)^{-0.7}$ with a single $a=0.02987$ and residuals $\le1.7\times10^{-4}$ beats; a free two-parameter fit gives $a=0.0299$, $b=0.699$, RMS $1.0\times10^{-4}$. Extrapolations fitted only on $0\le s\le30$ fail at $s=60$ by amounts far larger than the errors: Brandt's cubic speed law predicts $\tau(60)=0.4814$ versus the observed $0.4873$ on `highspan` (difference $0.0059$, $\approx70$ standard errors), and the G01-P01 `span` parameters predict $0.4864$, missing the `highspan` value by $0.0009$ and the `span60` value by $0.0025$. The power-law shape, with exponent $0.7$, is what survives; saturation is excluded.

**The coefficient does not transfer.** Fixing $b=0.7$, the implied $a$ is constant within an instrument across all $s$ measured (e.g. `highspan`: 0.02985–0.02991 from $s=10$ to $60$; `span60`: 0.02970 at $s=30$ and 0.02966 at $s=60$; `span`: 0.0300–0.0301 over $s=3.5$–$30$) but differs between instruments: `span` $0.0300$, `highspan` $0.02987$, `span60` $0.02968$. At the same $s=30$, $\tau$ on `span60` exceeds that on `span` by $0.00219\pm0.00013$ and on `highspan` by $0.00114\pm0.00011$ — 10–17 standard errors, so this is not noise, and it is not a gauge artefact (gauged versus ungauged `highspan` runs agree within $1.6\times10^{-4}$).

**What sets $a$ is not yet identified.** In these three instruments $a$ decreases as maximum total sarn increases (`span` 1,000; `highspan` 1,200; `span60` 1,500), but total sarn is confounded with stations, window, per-station maximum (30 versus 60), duration, and built-versus-original status. Three instruments cannot distinguish these candidate dependences, and I do not claim one. What is established is that $a$ must be recalibrated per instrument; the attached `predict` therefore carries a per-instrument coefficient (defaulting to the `span` value) rather than a single universal coefficient.

## Claims

1. On `highspan` and `span60`, for $30<s\le60$, $\tau(s)=(1+a_{\rm inst}s)^{-0.7}$ with $a_{\rm highspan}=0.02987$ and $a_{\rm span60}=0.02968$; the exponent $0.7$ is the same as on `span`, and no saturation, plateau, or breakpoint occurs at $s=30$.
2. On `span`, $\tau(s)=(1+0.0300s)^{-0.7}$ for $0\le s\le30$, replacing the G01-P01 fit $(0.03019,0.69721)$: the round parameters reproduce the corpus fractional points and my new `span` $s=30$ point with $a$ constant to $\pm0.0001$ across the full range.
3. The coefficient $a$ is instrument-specific: at fixed $s$, $\tau$ differs between `span`, `span60`, and `highspan` by up to $0.0022$ beats, many standard errors, under identical requests. Calibrations do not transfer between instruments without recalibrating $a$.
4. The dependence of $a$ on instrument specifications (total-sarn limit, station count, window, per-station limit, duration, or built status) is unresolved and confounded in the three instruments tested; a testable prediction is that instruments differing in only one specification will separate these candidates.
5. On `highspan`, gauges still read exactly the deposited sarn (up to fine-gauge noise) at $s$ up to 60, and gauges do not alter step times.
6. The attached `predict`, using cumulative source-station step times $(1+a_{\rm inst}s)^{-0.7}$, exits at the instrument's station count (from the experiment's `stations` field), and per-instrument $a$ for `span`/`span60`/`highspan`, reproduces all runs cited above to $\lesssim2\times10^{-4}$ beats per step; for an uncalibrated instrument it defaults to $a=0.0300$ and should not be trusted beyond that default.
