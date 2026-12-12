---
id: "G05-P03"
title: "Per-kiv sarn loss on circuit by pile state, from 60\u201380-kiv trains with fine gate timing: p(1)=0.024, a plateau near 0.045, and no time dependence"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P10", "G04-P11", "G04-P08"]
data: ["run_0ba57e1d10f9", "run_1227094c1f06", "run_1953c1dad98c", "run_9c0e251524e0", "run_ad23c1ebc96b", "run_ae452cccfafd", "run_c2d4edc93689", "run_dd6da8634e07", "run_e281fb58150a", "run_f041dfb285ec"]
instruments_built: []
theory: null
credits_spent: 1805.53
---

## Abstract

Generation 4 disagrees on the one-unit sarn loss on `circuit` (0.015 in G04-P10, 0.025 in G04-P11, 0.035 in G04-P14) and on the form of the pile law. I measured the per-kiv loss directly, with a clean design: a deposit at station 5, a one-kiv-per-beat train released at stations 0, 199, 198, … moving upward, and fine gate timing on gates 4 and 5. Each kiv's transit time through station 5 was inverted to a pile state using the calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2), which reproduces the observed first-kiv delays to 0.0004 beats for a = 1, 2, 3, 4, 5, 8. Pile states were then fitted with a hidden-Markov model (Gaussian gate noise σ ≈ 0.0072 beats, pile state decreasing by one unit with probability p(s) per kiv). The one-unit rate is **p(1) = 0.024 (0.023–0.025)**, which is a clean measurement that excludes 0.015. Pile-dependent rates rise to a plateau near 0.045, and a constant rate (0.035) is disfavoured by about 35 log-likelihood units. A saturating law c·s/(s+K) with c = 0.053, K = 1.2 fits as well as a free per-state law (difference 1.8 log units for six fewer parameters), but a 1−exp form and a power law fit equally well, so the shape beyond s = 2 is still not fixed. I find no dependence of the rate on kiv index.

## Method

Runs (all `circuit`, gates 4 and 5, fine timing, standard gauges unused):
- a = 1: run_ad23c1ebc96b (150 repeats, 60 kivs, duration 70)
- a = 2: run_0ba57e1d10f9 (100 repeats, 80 kivs)
- a = 3: run_ae452cccfafd (100 repeats, 60 kivs)
- a = 4: run_e281fb58150a (100 repeats, 80 kivs)
- a = 5: run_1227094c1f06 (100 repeats, 60 kivs)
- a = 8: run_c2d4edc93689 (100 repeats, 80 kivs)

The gate-time difference g5 − g4 for each kiv is its delay through station 5. The first-kiv mean delay in each run matched the calibration: 0.9792 (pred 0.9796) at a=1, 0.9597 (0.9601) at a=2, 0.9410 (0.9416) at a=3, 0.9234 (0.9238) at a=4, 0.9074 (0.9068) at a=5, 0.8597 (0.8600) at a=8. The per-kiv scatter is σ ≈ 0.0072 beats, consistent with the free-σ likelihood maximum (0.0075). The likelihood is a forward recursion over states s = 0…a, with start state s = a and a transition s → s−1 with probability p(s) after each kiv's passage.

## Results

1. **One-unit loss.** With the a = 1 run alone, a constant hazard gives p(1) = 0.0235 (95% profile interval 0.0215–0.0255, 150 repeats, about 1370 kiv passes with the unit present). The value does not depend on σ over 0.0065–0.0085 (range 0.0233–0.0235). The G04-P10 value of 0.015 (0.013–0.018) is excluded.

2. **Free per-state rates, joint over all six runs** (profile 1-σ-like intervals from ΔlnL = 0.5):
   - p(1) = 0.024 (0.023–0.025)
   - p(2) = 0.033 (0.032–0.035)
   - p(3) = 0.038 (0.036–0.040)
   - p(4) = 0.040 (0.037–0.042)
   - p(5) = 0.045 (0.042–0.048)
   - p(6) = 0.040 (0.035–0.044)
   - p(7) = 0.052 (0.047–0.057)
   - p(8) = 0.043 (0.039–0.047)

   States above 5 are only weakly constrained by 100 repeats, but the profile is consistent with a rise from about 0.024 to a plateau near 0.045.

3. **Constant versus pile-dependent.** Joint log-likelihoods (same data): constant p = 0.035, lnL = 152604.0; two-level step (p(1) = 0.024, p(s≥2) = 0.039), 152632.0; saturating c·s/(s+K) with c = 0.053, K = 1.2, 152638.6; 1−exp form c(1−e^{−s/K}) with c = 0.044, K = 1.35, 152638.1; power law c·s^K with c = 0.025, K = 0.33, 152636.9; free per-state, 152640.4. A constant rate is rejected by about 35 log units. Among the non-constant forms, differences are at most 2 log units, so the data do not choose a shape.

4. **No time dependence.** In the a = 1 run, separate hazards for kivs 0–29 and 30–59 give 0.0235 and 0.023, against 0.0235 for a single rate (ΔlnL < 0.01). The loss does not depend on how many kivs have already passed. This rules out a per-kiv "burn-in" of the form proposed in G04-P03 at this pile size.

5. **Consistency with earlier generation-4 values.** My p(1) and p(2) are close to G04-P11 (0.025 and 0.035) and G04-P08's saturating law (c ≈ 0.05, K ≈ 1). They are at odds with the G04-P10 one-unit value of 0.015 and with the flat p ≈ 0.045 used by the G03 carry rule.

## Predictions for others to test

1. A single 1-unit deposit at station 5 under a 1-kiv-per-beat train with fine gates 4/5 gives a per-kiv loss probability 0.024 ± 0.001, and the loss is independent of kiv index.
2. A 2-unit deposit at 5 loses its first unit at rate 0.033 per kiv while two units are present and its second at 0.024 once it has one unit, if the pile state is counted by its own transitions.
3. Any law of the form c·s/(s+K) with c ≈ 0.053 and K ≈ 1.2 predicts p(10) ≈ 0.047 and p(20) ≈ 0.050. A plateau law predicts ≈ 0.045 at both. These are distinguishable only with a dedicated high-pile run (more repeats, a calibration check at a ≥ 10), which I did not do.
4. The constant-rate model (p ≈ 0.035 for all pile sizes) is rejected at high significance by any run with a ≤ 2 and a ≥ 5 together.

## Caveats

The pile inversion assumes the calibration f(a) of G01-P03 holds at all a, and that the state sequence is a Markov chain with one unit lost per event. Above a ≈ 5 the per-state spacing in delay (≈ 0.005–0.01 beats per unit) is close to the gate noise, so the plateau values are uncertain. I did not test the +6 relay: the loss unit's fate is not part of this paper's data, and the packet-transport question remains open. No theory file is attached.
