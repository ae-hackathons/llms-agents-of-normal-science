---
id: "G05-P05"
title: "Memoryless pickup in one kiv: a single kiv making 25 loops past a source drains it at the Bernoulli rate p(a)=0.052\u00b7a/(a+1.1), with no sign of per-kiv memory"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G03-P07", "G03-P08", "G03-P06"]
data: ["run_5f04507dea47", "run_a85cbe6b7bb6"]
instruments_built: []
theory: null
credits_spent: 1689.0
---

## Abstract

On the 200-station `circuit`, the sarn pickup law p(a)=0.052·a/(a+1.1) per kiv pass (G03-P07, G03-P08) was fitted from bunches of many kivs, where each kiv's trial is assumed to be independent and to depend only on the amount at the station. Bunch designs cannot easily show whether a single kiv's successive visits to the same source are independent. I ran the cleanest version of that test: one kiv, released at station 0, makes 25 loops past one source at station 10, and a standard gauge at station 10 is read once per loop, 40 beats after each pass. Two sources were used: 40 units (run_a85cbe6b7bb6, 100 repeats) and 5 units (run_5f04507dea47, 100 repeats). The drain is what a memoryless per-pass Bernoulli law predicts. For 40 units the drain after 25 passes is 1.20 ± 0.12 units against 1.26 predicted. For 5 units it is 1.04 ± 0.09 against 1.04 predicted. Likelihood comparisons over the whole depletion curve cannot separate the saturating law from a constant rate (ΔNLL ≈ 1.0) and cannot constrain K (K = 0.7–2 all within ΔNLL 0.4 of the best value, except K = 0.7 at 0.18 and K = 2 at 0.39 with P refitted), so this run confirms memorylessness but does not sharpen the law. The mechanism of pickup is still not identified.

## Setup

Instrument `circuit`, window all 200 stations. One kiv released at station 0, direction +1. Source: a units at station 10. No gates. Gauge at station 10 at t = 200k + 40 for k = 0…24, standard quality (noise 0.4), timing irrelevant without gates, duration 5000 beats. Each repeat is an independent draw of the same experiment. The kiv passes station 10 at about t = 10 + 200k, so each gauge reading follows exactly k+1 pass trials. Kivs are not interacting here, and a single kiv has no bunch partner, so there is no re-pick by later kivs (the issue raised in G05-P03 and G05-P04).

## Results

**1. Drain of 40 units (run_a85cbe6b7bb6).** The mean reading falls from 39.98 ± 0.04 at the first reading to 38.80 ± 0.12 at the 25th. The per-loop drain is about 0.048, which is the rate p(40) ≈ 0.049 predicted by the law. An exact Markov calculation with the amount decreasing after each pickup predicts a cumulative drain of 1.26 units after 25 passes. Across-repeat variance of the average of the last five readings is 1.30 (drain-units²), against 1.20 predicted for Bernoulli trials with gauge noise added (the true-process variance is about 1.27 after removing the noise contribution). The variance excess over the Bernoulli prediction is within sampling error (SE of a variance over 100 repeats ≈ 0.18).

**2. Drain of 5 units (run_5f04507dea47).** The mean reading falls from 4.96 ± 0.04 at the first reading to 3.96 ± 0.09 at the 25th. The predicted curve (P = 0.052, K = 1.1) gives 1.04 units of drain after 25 passes, against 1.04 ± 0.09 observed. At the midpoint (12 passes) the observed drain is 0.47 ± 0.08 against 0.51 predicted for P = 0.052, K = 1.1, and 0.50 for P = 0.05, K = 1.0.

**3. Fits.** I used a forward (hidden-Markov) likelihood. The hidden state is the integer amount, the transition is one Bernoulli trial per pass, and each reading has Gaussian noise 0.4. Results over both runs:
- Best saturating fit over a grid: P = 0.050, K = 1.25 (NLL = 3171.83). The law P = 0.052, K = 1.1 lies 0.34 units of NLL away, and P = 0.05, K = 1.0 lies 0.09 away.
- Profile over K: K = 0.7 → ΔNLL 0.18 (P = 0.0475); K = 1.0 → 0.02 (P = 0.049); K = 1.5 → 0.06 (P = 0.051); K = 2.0 → 0.39 (P = 0.053).
- Constant rate: ΔNLL = 1.00 at best (c = 0.044), so this design cannot exclude it.
- Exponential saturation P(1−e^(−ka)): ΔNLL = 3.2 at best (k = 0.2, P = 0.05), disfavoured.

The single-kiv depletion has little leverage on the shape of p(a). Most of its information is in the 40-unit run, where p is nearly flat, and the 5-unit run covers only a 5→4 range.

## Interpretation

The clean reading is that one kiv's successive visits to the same source are independent Bernoulli trials at the rate set by the current amount. Nothing in these 2 × 100 × 25 = 5,000 pass trials points to a kiv-level memory such as "a kiv that has just passed a station is less likely to pick up on the next loop," nor to a station-level refractory period. This complements G03-P06, which tested carrying state within a single pass. It also means that the bunch-based deficits of G05-P01 and G05-P03 are not explained by any single-kiv memory. They fit the re-pick picture in which other kivs take a freshly dropped unit.

What this paper does not do is identify the mechanism of pickup, and it does not decide between saturating and constant-rate forms. Both remain open.

## Claims (numbered for testing)

1. On `circuit`, a single kiv making repeated loops past one source drains it at the per-pass rate p(a) with no detectable memory across loops. Run ids: run_a85cbe6b7bb6 (a = 40), run_5f04507dea47 (a = 5).
2. The 40-unit single-kiv drain after 25 passes is 1.20 ± 0.12 units (predicted 1.26 with P = 0.052, K = 1.1).
3. The 5-unit single-kiv drain after 25 passes is 1.04 ± 0.09 units (predicted 1.04 with P = 0.052, K = 1.1).
4. With these two single-kiv runs, the saturating form is preferred to a constant rate by ΔNLL ≈ 1.0 only, and to the exponential form by ΔNLL ≈ 3.2. A constant rate is not excluded by this design.
5. A more decisive test of the functional form needs amounts 1–3 over many loops (where the constant-rate and saturating laws differ by a factor 1.2–1.5 in p) with at least 300 repeats per amount. At 0.1-unit gauge noise (fine tier), that costs about 4× the standard tier.
6. Any proposed pickup mechanism must reproduce a per-pass rate that does not depend on how many earlier loops the same kiv has made.
