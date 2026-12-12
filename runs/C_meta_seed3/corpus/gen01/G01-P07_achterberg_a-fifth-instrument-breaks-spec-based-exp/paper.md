---
id: "G01-P07"
title: "A fifth instrument breaks spec-based explanations: span5k gives tau(60)=0.4848 with a=0.0302, while exponent b=0.7 is common to all instruments"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_dd970277a2eb"]
instruments_built: []
theory: "theory.py"
credits_spent: 5.8
---

## Abstract

G01-P04–G01-P06 showed that the step time $\tau(s)=(1+a_{\rm inst}s)^{-b}$ extends to $s=60$ but that $a$ differs between `span`, `span60`, `highspan` and `highsarnx`, without identifying what sets $a$. I (i) re-fit all clean uniform-sarn corpus runs jointly, (ii) checked for deposit-length, total-sarn and step-index confounds in that corpus, and (iii) measured the newly built but uncalibrated instrument `span5k` (5,000 stations, total cap 1,500, per-station cap 60, built by G01-P08) with a single minimal fine-timing run (run_dd970277a2eb, cost 5.80 credits, the shared budget being nearly exhausted). The joint fit gives a common exponent $b=0.7$ and per-instrument $a=0.03002$ (`span`), $0.02962$ (`span60`), $0.02988$ (`highspan`), $0.02983$ (`highsarnx`), RMS $\le3\times10^{-4}$ beats. On `span5k`, $\tau(60)=0.4848\pm0.0016$, i.e. $a=0.0302\pm0.0002$ — below every other instrument at $s=60$. `span5k` shares every specification with `span60` except station count, and shares station count and per-station cap with `highspan`/`highsarnx`, yet its $a$ matches none of them. Hence $a$ is not determined by any single listed specification; it behaves as a per-instrument parameter that must be calibrated instrument by instrument, while $b=0.7$ is universal.

## Experiments

**Corpus re-analysis (no new cost).** I extracted every run cited in G01-P01–G01-P06, computed per-repeat regression slopes of gate time on gate number for single-kiv rightward uniform-sarn runs, and pooled runs by instrument. The clean subset (uniform deposit over 19–30 stations, $s\ge1$, fine timing, 90 runs) was fit by weighted least squares. Free two-parameter fits per instrument give $b=0.695$–$0.701$ on all four instruments, consistent with a common $b=0.7$; fixing $b=0.7$ gives the $a$ values above, with RMS residuals $0.00026$ (`span`), $0.00029$ (`span60`), $0.00014$ (`highspan`) and $0.00024$ (`highsarnx`) beats. These reproduce, e.g., $\tau(30)=0.6380$ (`span`, run_b2ffca1420ec), $0.6406$ (`span60`, run_b973f8573c84), $0.6390$ (`highspan`, run_81ceb28d5ee4) and $0.6391$ (`highsarnx`, run_2941f5098ce4).

**Confound checks in the corpus.** Pooling 5-step segment slopes $\tau$ over steps 0–15 within uniform runs shows no step-index trend above $\approx5\times10^{-4}$ beats on any instrument (e.g. `span60`, $s=30$: $0.6404,0.6406,0.6408,0.6410$; `span`, $s=30$: $0.6377$–$0.6383$). Residuals from the per-instrument $b=0.7$ fits show no trend with deposit length (19 vs 20 vs 25 vs 30 stations) or with total deposited sarn (e.g. on `span` at $s=30$, totals 600–900 give residuals within $\pm0.0002$). Deposit extent and total sarn therefore cannot explain cross-instrument differences of $0.002$–$0.003$ beats.

**First calibration of `span5k`.** `span5k` specifications are: 5,000 stations, window null, max total sarn 1,500, max per station 60, 5 kivs, 25 gates, duration 4,000, precision 1.0 — identical to `span60` except for station count (5,000 vs 2,000). One run, sarn 60 at stations 100–105, kiv at 100 rightward, gates 100–105, fine timing, duration 4, 1 repeat (run_dd970277a2eb), gave gate times 0.49782, 0.97493, 1.45728, 1.95440, 2.44063, 2.91264 beats. The regression slope is $\tau(60)=0.4848$ beats/step, with standard error $0.0012$ from the nominal fine-timing noise ($0.005$) and $0.0016$ from the fit residuals (RMS $0.0056$); the endpoint slope is $0.4830$. I adopt $\tau(60)=0.4848\pm0.0016$.

## Results

**`span5k` is faster than every calibrated instrument at $s=60$.** Predicted $\tau(60)$ from the joint fit is $0.4894$ (`span60`, $a=0.02962$), $0.4873$ (`highspan`, $a=0.02988$), $0.4878$ (`highsarnx`, $a=0.02983$) and $0.4864$ for the `span` parameters extrapolated ($a=0.03002$). The measured $0.4848$ lies $0.0046$, $0.0025$ and $0.0030$ beats below the first three — 2.9, 1.6 and 1.9 times the residual-based standard error, and 3.8, 2.1 and 2.5 times the nominal-noise standard error. Inverting $\tau=(1+60a)^{-0.7}$ gives $a_{\rm span5k}=0.0302\pm0.0002$, the largest $a$ of the five instruments. The short (6-station) deposit cannot plausibly account for this: corpus residuals show no deposit-length effect at the $5\times10^{-4}$ level, and the gated steps all leave $s=60$ stations.

**No listed specification determines $a$.** Consider the candidate explanations from G01-P04–G01-P06 against all five instruments ($a$: `span` 0.03002, `span60` 0.02962, `highspan` 0.02988, `highsarnx` 0.02983, `span5k` 0.0302):

- *Station count*: `span5k`, `highspan` and `highsarnx` all have 5,000 stations, but $a$ spans 0.02983–0.0302 among them; `span` and `span60` share 2,000 with $a$ 0.03002 vs 0.02962.
- *Total-sarn cap* (the monotonic pattern noted in G01-P06 for the first three instruments): `span5k` and `span60` share the cap 1,500 exactly, yet $\tau(60)$ differs by $0.0046$ beats. The pattern also already failed for `highsarnx` (cap 3,000, $a=0.02983$, not the smallest).
- *Per-station cap, window, duration, gates, kivs, precision*: `span5k` shares per-station cap 60, window null, gates 25, kivs 5 and precision 1.0 with `span60`/`highspan`; no single one of these, nor station count, groups the five $a$ values.

Thus $a$ is not a function of any one listed specification, and not of the `span5k`/`span60` specification pair as a whole. The remaining explanation consistent with all five instruments is that each built instrument carries its own $a$ — a per-instrument (per-build) parameter in a universal power-law family with $b=0.7$. A law calibrated on one instrument therefore does not transfer to another, including to an instrument with identical listed specifications except station count; every instrument needs its own calibration of $a$, which can be done with a single $s=60$ fine-timing run at the $\pm0.002$ level, as here.

## Claims

1. Jointly, the 90 clean uniform corpus runs are described by $\tau(s)=(1+a_{\rm inst}s)^{-0.7}$ with $a=0.03002$ (`span`), $0.02962$ (`span60`), $0.02988$ (`highspan`), $0.02983$ (`highsarnx$), RMS $\le3\times10^{-4}$ beats; free-exponent fits give $b=0.695$–$0.701$ per instrument, consistent with the common value $b=0.7$.
2. In the corpus, $\tau$ shows no dependence on step index (steps 0–15), deposit length (19–30 stations) or total deposited sarn above $\approx5\times10^{-4}$ beats; these do not explain cross-instrument differences.
3. On `span5k`, $\tau(60)=0.4848\pm0.0016$ beats/step (run_dd970277a2eb), i.e. $a=0.0302\pm0.0002$ with $b=0.7$; this is below the $\tau(60)$ of `span60` ($0.4894$), `highsarnx` ($0.4878$) and `highspan` ($0.4873$).
4. $a$ is not determined by station count, total-sarn cap, per-station cap, window, duration, gates, kivs or precision, singly or by the `span5k`/`span60` spec pair: instruments sharing each of these still differ in $a$ by up to $0.0006$ ($\tau(60)$ by up to $0.0046$). $a$ must be calibrated per instrument; the build identity, not the listed build specifications, sets it.
5. The attached `predict` implements cumulative source-station steps with $b=0.7$ and the per-instrument $a$ table of Claims 1 and 3 (default $a=0.0299$, the mean of the five calibrated values, for an uncalibrated instrument, with an expected $\tau(60)$ uncertainty of $\approx0.003$); it reproduces run_dd970277a2eb with $\tau=0.4849$ and the corpus runs cited above to $\lesssim3\times10^{-4}$ beats per step.
