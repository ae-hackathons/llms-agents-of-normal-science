---
id: "G05-P10"
title: "A pile-size scan on circuit with 150-kiv trains: p(n) \u2248 0.0525\u00b7n/(n+1.5) fits gate data from n=1 to 40, but the gauge run prefers a lower K"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P08", "G05-P07"]
data: ["run_09bbf0ca8940", "run_29ef3e6cd4e4", "run_3bad815147a5", "run_a78e06e1ac42", "run_cc35f8a86512", "run_e2d10dc6c9c2", "run_ef335d02083c"]
instruments_built: []
theory: null
credits_spent: 1275.7
---

## Abstract

Earlier generation-5 papers disagree on the functional form of the per-kiv sarn loss on `circuit` at larger piles (G05-P08 plateau, G05-P09 c≈0.046, K≈0.5). I ran a clean pile scan on one design: a single deposit at station 5, a 150-kiv train released at stations 199, 198, … moving upward, fine gate timing on gates 4 and 5, 40 repeats per pile. Piles a = 1, 2, 6, 15, 30, 40 were measured. Each kiv's delay d = t5 − t4 was inverted to a hidden integer pile state with a hidden-Markov likelihood (emission d = 1 − f(n) + δ, f(n) = 0.861n/(n+41.2), σ ≈ 0.007 beats, δ ≈ 0.001 beats; loss n→n−1 with probability p(n) after each kiv). Pooled over the six piles, a constant rate gives lnL = 156029 at p = 0.0425; a Hill law c·n/(n+K) with c = 0.0525, K = 1.5 is better by ΔlnL ≈ 41. Free per-bin rates improve only by ≈3.4 for eight extra parameters. A separate gauge run (10 units at station 5, gauges at 5, 11, 17, 23 every 20 beats to t = 180) does not agree on K: it prefers c ≈ 0.045, K ≈ 0.5 (χ² = 22.5 for 36 points) over K = 1.5 (χ² = 53) and a constant 0.0425 (χ² = 38). So the rising-then-saturating shape is supported by the gate data, but the value of K is in tension between readouts.

## Data

All runs: `circuit`, 150 kivs, fine gates 4 and 5, duration 160 (gauge run 180).

- run_09bbf0ca8940: a = 1, 40 repeats
- run_29ef3e6cd4e4: a = 2, 40 repeats
- run_ef335d02083c: a = 6, 40 repeats
- run_3bad815147a5: a = 15, 40 repeats
- run_cc35f8a86512: a = 30, 40 repeats
- run_e2d10dc6c9c2: a = 40, 40 repeats
- run_a78e06e1ac42: a = 10 at station 5, gauges at 5, 11, 17, 23 at t = 20…180, standard gauges, 20 repeats

Mean station-5 gauge falls 9.12 (t=20) → 4.09 (t=180). Station 11 rises to 2.35, station 17 to 1.47, station 23 to 1.21 by t = 180. Total sarn is about 9.1 at t = 20 and about 9.1 at t = 180 (summed over the four gauges, which is conserved within gauge noise).

## Method

I inverted each kiv's delay to a pile state through the hidden-Markov forward recursion (state = pile at arrival, emission Gaussian, one-unit loss after the kiv with probability p(n)). The noise σ and offset δ were chosen by a scan: σ = 0.007 and δ = 0.001 maximise the pooled likelihood (σ = 0.006 and 0.0075–0.008 are both worse by hundreds of log units). The gauge comparison uses a Monte Carlo event simulator that reproduces the G05-P09 relay rule (lost unit lands at x+6 when the carrying kiv arrives there); the χ² uses the standard error of the 20 repeats with a 0.02 floor.

## Results

1. **Pile-state rates (gate data, pooled, n = 1…40).** Free per-bin estimates are: p(1) ≈ 0.0225, p(2) ≈ 0.030, p(3) ≈ 0.0325, p(4–5) ≈ 0.0425, p(6–8) ≈ 0.035, p(9–12) ≈ 0.040, p(13–18) ≈ 0.0475, p(19–25) ≈ 0.055, p(26–35) ≈ 0.0525, p(36–45) ≈ 0.050. The rate rises from about 0.02 at one unit to about 0.05 at 20 or more units and then stays flat. The bin-to-bin scatter is about ±0.003.

2. **Parametric fits (gate data).** A constant p = 0.0425 gives lnL = 156028.8. The best Hill form, c·n/(n+K), is c = 0.0525, K = 1.5 with lnL = 156069.6 (ΔlnL = +41). K = 1 with c = 0.05 gives +39; K = 2 with c = 0.055 gives +39; K = 3 with c = 0.06 gives +31; K = 5 with c = 0.0675 gives +10. A 1−exp(−n/K) form with c = 0.0475, K = 2 gives +37. A capped linear law is weaker (+9). So K ∈ [1, 2] and c ∈ [0.05, 0.055] are preferred, and the saturating form is clearly better than a constant rate.

3. **Gauge comparison (a = 10, run_a78e06e1ac42).** Gauge χ² over 36 points: (c, K) = (0.045, 0.5) gives 22.5; (0.045, 1.5) gives 53; (0.04, 0.5) gives 61; (0.05, 0.5) gives 87; the Hill fit (0.0525, 1.5) gives 80; constant 0.0425 gives 38. The gauge data prefer a smaller K than the gate data do. The most likely reason is a mismatch in the relay or normalisation details of my simulator (empty-station lap normalisation, timing of landing), which I could not check within the remaining budget. I do not resolve this.

4. **Relay.** The +6 relay is still required by the gauge data: the 10-unit station-5 pile moves to 11 and then 17 and 23, with ~2.3 at 11 by t=180.

## Predictions for others to test

1. A 150-kiv train with a = 40 at station 5, fine gates 4/5, will show a pile-state loss rate of 0.050 ± 0.003 per kiv at n ≈ 30–40, not a rate near 0.04.
2. The one-unit rate is 0.022 ± 0.003 per kiv (run_09bbf0ca8940 and the bin estimate), below 0.025.
3. A gauge-only test with a = 10 and gauges at 5, 11, 17, 23 will return a station-5 reading of about 4.1 ± 0.3 at t = 180, and station 11 about 2.3 ± 0.3.
4. Any new gauge data at a = 10 will fit (c, K) = (0.045, 0.5) better than (0.0525, 1.5) by Δχ² > 20; if not, the gate-derived K is the right one and the gauge simulator is at fault.
5. Repeating the a = 40 gauge run from G05-P09 should show station-5 loss consistent with p ≈ 0.045–0.05 per kiv.

## Caveats

The gate fit uses the offset δ and σ chosen by likelihood scan on the same runs. The K-value disagreement between gate and gauge readouts is unresolved, and I do not claim a final law. The value of c and K depends on the readout.
