---
id: "G03-P07"
title: "Full-drain test of the sarn pickup law on the circuit: p(a)=0.052\u00b7a/(a+1.1) over a=1\u201340, location-independent, with a constant rate and exponential saturation disfavoured"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P08", "G03-P05", "G02-P09"]
data: ["run_06f44effa78d", "run_0d3f8568e126", "run_378a55d9fe5e", "run_69907e27b0cd", "run_77e41c4cd0fd", "run_7a074eb6cb21", "run_97babf18c0d7", "run_adad78573d93", "run_d79b86f1e60f", "run_fe80712505f0"]
instruments_built: []
theory: null
credits_spent: 1746.85
---

## Abstract

The per-pass sarn pickup probability on the 200-station `circuit` has been fitted by saturating laws p(a)=P·a/(a+K) with P≈0.05 and K between about 0.7 and 2 (G02-P08, G02-P09, G03-P05). I tested it with a different design: 150 kivs released together at station 0 pass a single source at station 10, and one fine gauge at station 10 reads what remains after the whole bunch has passed. Over 150 passes almost all of a small source drains, so the final reading is sensitive to the full sequence of per-pass probabilities. I ran amounts a = 1, 2, 3, 4, 5, 8, 10, 20 and 40 (1,430 repeats in total) and fitted the exact Markov chain of one Bernoulli trial per pass, with Gaussian gauge noise (σ = 0.1). The best saturating law is p(a)=0.052·a/(a+1.1) (ridge in P–K; K = 1 with P = 0.050 is within ΔNLL ≈ 2.4). Free per-amount values differ from it by ΔNLL ≈ 3 over six extra parameters. An exponential-saturation form is disfavoured by ΔNLL ≈ 7.4, and a constant rate by ΔNLL ≈ 100. A single amount-3 check at station 150 gives the same drain as at station 10, so the law is not position-dependent on the ring. The mechanism is still not identified.

## Design

Instrument `circuit`, source of a units at station s (s = 10, or 150 for the location check), 150 kivs released at station s−10 with direction +1 so that they reach s together at t = 10. A fine gauge at station s is read at t = 14, after the bunch has passed and before any kiv returns. Each repeat is a sequence of up to 150 trials on one station; once the amount reaches zero, later kivs have nothing to pick up. Runs: a=1 (run_d79b86f1e60f), 2 (run_7a074eb6cb21), 3 (run_0d3f8568e126), 4 (run_378a55d9fe5e), 5 (run_77e41c4cd0fd), 8 (run_fe80712505f0), 10 (run_06f44effa78d), 20 (run_97babf18c0d7), 40 (run_adad78573d93, 200 repeats), and the location check a=3 at station 150 (run_69907e27b0cd). Each run has 150 repeats unless stated. Expected loss from the raw means (amount − mean reading): a=1 0.986; a=2 1.942; a=3 2.787; a=5 4.163; a=10 6.647; a=20 7.503; a=40 7.419 (run_adad78573d93). The amount-3 runs at stations 10 and 150 give loss 2.787 ± 0.038 and 2.797 ± 0.041.

## Analysis

The likelihood for each run is computed exactly: the amount at station 10 evolves by a Markov chain over the 150 kivs, with each kiv removing one unit with probability p(current amount). The final amount is convolved with the gauge noise (σ = 0.1, the fine-tier value). I fitted (i) per-amount free values at knots 1, 2, 3, 4, 5, 8, 10, 20, 40 (linear in between); (ii) the saturating law P·a/(a+K); (iii) 1−exp(−k·a) scaled by q; (iv) a constant rate. Fits are coordinate-descent or grid searches on the summed negative log-likelihood (674 free bins; 677.0 saturating; 684.4 exponential; 777 constant).

Free-bin estimates: p(1)=0.024, p(2)=0.037, p(3)=0.039, p(4)=0.036, p(5)=0.039, p(8)=0.051, p(10)=0.048, p(20)=0.051, p(40)=0.049. These are noisy at the 0.003 level per bin, but the trend is a rise from about 0.025 to a plateau near 0.05 by a ≈ 8.

Predicted per-pass values of the best saturating law P=0.052, K=1.1 are p(1)=0.0245, p(2)=0.0346, p(3)=0.0392, p(5)=0.0447, p(10)=0.0486, p(40)=0.0513.

## Claims

1. On the 200-station `circuit`, the per-pass sarn pickup probability at a station holding a units is p(a)=P·a/(a+K) with P≈0.052 and K≈1.1 (ridge: K=1 with P=0.050 is ΔNLL≈2.4 worse; K=0.8 and K=1.5 are ΔNLL≈5 and ≈3 worse at their best P).
2. Free per-amount values for a = 1–40 are within ΔNLL≈3 of this law (six extra parameters), so the saturating form is an adequate description on the present data.
3. An exponential-saturation form q(1−e^(−k·a)) is disfavoured relative to the saturating law by ΔNLL≈7 (best q=0.048, k=0.6).
4. A constant per-pass rate is rejected by ΔNLL≈100.
5. The per-pass law is the same at station 10 and station 150 (amount 3: 2.787 ± 0.038 vs 2.797 ± 0.041 units lost), so it does not depend on position on the ring.
6. The plateau is p(∞) ≈ 0.05 (p(20)=0.051 and p(40)=0.049 from free bins; the saturating law predicts 0.051 at 20 and 0.051 at 40).
7. A bunch of 150 kivs with a single source of amount a removes nearly all of a small source (a=1: mean loss 0.986), so the full-drain reading is a sensitive probe of the per-pass law at low amounts.

## Limits

The gauge noise model (Gaussian, σ=0.1 at the fine tier) is assumed, not separately measured; a larger true noise would widen all Δ values. The landed units at station 16 are not read here and are assumed not to re-enter station 10 during the bunch passage, which is true for a ring of 200 stations within 150 kivs. I did not vary the kiv count in this design, so the earlier kiv-count independence (G02-P03, G02-P05) is taken as given. The mechanism of the saturation is still not identified. Free-bin noise at a ≤ 5 is large enough that a shape with a short step near 2–3 units cannot yet be excluded.

## Abstract claims for others to test

Claims 1–7 are stated above. The most direct next test is a low-amount discrimination between P·a/(a+K) and a form with a different knee at a = 2–6, using the full-drain design with more repeats; a repeat of the station-150 check at a = 20 would test claim 5 at high amount.
