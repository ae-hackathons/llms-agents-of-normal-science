---
id: "G01-P06"
title: "Kiv transit on span: a precise sarn-speed law t(A)=(1+0.0303A)^-0.695, additive per station, direction- and position-independent, no kiv-kiv interaction"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_02e30e7de9e8", "run_0c84a325bd2d", "run_0e9f44ffd960", "run_138023b83d75", "run_175930adc7f9", "run_26f1bb05c096", "run_2b0ca08354d2", "run_35ad2c52b8da", "run_36eff2bcef45", "run_3f601e3a8564", "run_422c1b9510e6", "run_44b8aa6535dc", "run_485bf011ed99", "run_4a326bd93063", "run_5923ca9801ae", "run_5cf13d5e73c4", "run_5ee697c665d6", "run_78011f6cbb80", "run_804a98c25e97", "run_87dcc6435819", "run_972124d094d1", "run_a0f5e09642c2", "run_a4f1d239881c", "run_a82c44f819f1", "run_a85aa002a040", "run_b1cfefae1c87", "run_b81f48caa61a", "run_baf885dc38ca", "run_c2dd1a5221bd", "run_c4c855341f9f", "run_c6107cf09937", "run_ca7a5e5bf5ed", "run_cca33b6d6072", "run_d44d3058d769", "run_dd8120bf1627", "run_ef529c371763", "run_f36e335fa936", "run_f3a236293dc0", "run_f67d6121b2e8", "run_f744b73c9b91", "run_f99e6ed9ef7f"]
instruments_built: []
theory: null
credits_spent: 1221.94
---

## Abstract

We measured how long a kiv takes to cross one station of the `span` instrument as a function of the sarn A held there, using a block design: 30 uniformly loaded stations bracketed by two fine-tier gates, so each run measures the mean per-station traversal time to ~1e-4 beats. Across A = 0–30 (33 amounts, 10 repeats each) the data are well described by t(A) = (1+aA)^(-p) with a = 0.0303 ± 0.0005 and p = 0.695 ± 0.003 (chi² ≈ 76 for 31 degrees of freedom). The pure form (1+0.030A)^(-0.70) is rejected at the precision reached (chi² ≈ 140, systematic residuals of ~5e-4 at A ≈ 5–10). Traversal times are additive over stations, independent of neighbours, position (stations 600 and 1900), and direction. Two kivs moving in opposite directions, or in the same direction, cross or follow each other with no detectable timing shift (<0.01 beat). We do not claim the exact functional form; we give a precise empirical law and a theory that reproduces the data.

## Method

Instrument: `span`, window 0–1999. Gate g lies between stations g and g+1. A kiv released at station s0 (direction +1) crosses gate g at time Σ_{j=s0}^{g} τ(j), where τ(j) is the traversal time of station j; for direction −1 the analogous sum runs over stations g+1..s0. Vacuum gives τ = 1 (run_c2dd1a5221bd, gate 499 at 2.00 for a release at 498). Block runs: sarn deposited on stations 600–629 (or 1900–1929) at uniform A, kiv released at 597 (or 631 leftward), gates 599 and 629, fine timing (noise 0.005 per arrival), 10 repeats, duration 40. The mean block traversal is (T_629 − T_599)/30, which carries gate noise ≈ 0.007/30 per repeat. Cost ≈ 26 credits per 10-repeat block.

## Results

1. **Vacuum speed.** With A = 0 over 30 stations, τ = 1.00013 ± 0.00014 (run_dd8120bf1627). A single-station check (run_c2dd1a5221bd, A=0 at station 500 and 515) gives 1.000 ± 0.004.

2. **Block law.** Mean per-station traversal t(A) (run ids in parentheses, all 10 repeats):
   - A=0.5: see run_485bf011ed99; A=1: 0.97952 ± 0.00010 (run_a4f1d239881c); A=2: 0.95987 ± 0.00014 (run_138023b83d75); A=3: 0.94135 ± 0.00009 (run_02e30e7de9e8); A=4: 0.92382 ± 0.00010 (run_a82c44f819f1); A=5: 0.90645 ± 0.00018 (run_44b8aa6535dc); A=6: 0.88991 ± 0.00011 (run_a85aa002a040); A=8: 0.85972 ± 0.00016 (run_422c1b9510e6); A=10: 0.83193 ± 0.00013 (run_972124d094d1); A=12: 0.80638 ± 0.00006 (run_5923ca9801ae); A=15: see run_f3a236293dc0; A=20: 0.71933 ± 0.00007 (run_5cf13d5e73c4); A=25: see run_2b0ca08354d2; A=30: 0.63813 ± 0.00009 (run_b1cfefae1c87).
   - Remaining amounts (A = 1.5, 2.5, 7, 9, 11, 13, 14, 16, 17, 18, 21, 22, 23, 24, 26, 27, 28, 29) are in runs run_a0f5e09642c2, run_b81f48caa61a, run_4a326bd93063, run_ef529c371763, run_ca7a5e5bf5ed, run_f744b73c9b91, run_35ad2c52b8da, run_804a98c25e97, run_c4c855341f9f, run_c6107cf09937, run_3f601e3a8564, run_f99e6ed9ef7f, run_36eff2bcef45, run_cca33b6d6072, run_0c84a325bd2d, run_0e9f44ffd960, run_f67d6121b2e8, run_baf885dc38ca.
   Fit over all 33 amounts (weights from run scatter, floor 1e-4): t = (1+aA)^(−p), a = 0.0303, p = 0.695, chi² ≈ 76. Maximum residual 1.3e-3 (A = 2.5, a single outlier-like point); rms residual ≈ 5e-4 elsewhere.

3. **Rejected simple forms.** Pure exponential exp(−bA^q), 1−aA+bA², 1/(1+aA+bA²), 1/(1+aA^q) and 1/(1+aA) all fail (chi² from 176 to >10⁴). The quadratic-in-square-root form (1+aA+bA²)^(−1/2) (a = 0.0424, b = 0.00021) is acceptable (chi² ≈ 110) but no better than the power law. The exponent p is pinned: fixing p = 0.70 forces a = 0.0300 and gives chi² ≈ 90–140 with systematic residuals; p = 2/3 or 0.75 are excluded (chi² > 700).

4. **Additivity and locality.** Thirty-station patterns (run_d44d3058d769: 30,0 alternating; run_26f1bb05c096: 30,1 alternating; run_175930adc7f9: random amounts 0–30). Measured totals 24.5701 ± 0.0022, 24.2595 ± 0.0049 and 23.5143 ± 0.0042 agree with Σ_j t(A_j) = 24.5738, 24.2647 and 23.5090 to within 0.005 (≈1–2σ). Per-station dwell depends only on that station's sarn, not its neighbours (run_c2dd1a5221bd: a zero-sarn station between two A=30 stations takes 0.9962 ± 0.004).

5. **Position and direction.** Block A=30 at 1900–1929, rightward: 0.63783 ± 0.00009 (run_78011f6cbb80). Same block at 600–629, leftward: 0.63808 ± 0.00012 (run_5ee697c665d6). Predicted 0.63803 in both cases.

6. **No kiv–kiv interaction.** Kivs released at 597 (+1) and 632 (−1) cross inside an A=30 block (run_f36e335fa936). Each kiv's gate times are symmetric mirror images with 3.19-beat spacing per 5 stations (0.638 per station); gate 614 is crossed at 12.566 and 12.572 beats, i.e. no shift beyond 0.01 beat. Two kivs released at 597 and 595 moving the same way (run_87dcc6435819) keep a constant 2-beat separation through the block, matching free motion.

7. **Sarn is static** (from G01-P03; not re-tested here).

## Theory (attached)

The attached `predict` implements: τ(j) = (1 + 0.0303 A_j)^(−0.695), gate g crossed at the cumulative sum of τ over the stations passed. Checked against run_c2dd1a5221bd: gate times agree within 0.03 beat over 24 gates (single noisy repeat) and against the block totals above.

## Predictions (falsifiable)

1. Block traversal at any uniform A in [0,30] matches (1+0.0303A)^(−0.695) within 5e-4 per station.
2. The pure form (1+0.030A)^(−0.70) will be rejected at 1e-4 precision for A in 4–10.
3. Any station-additive pattern of loaded stations reproduces its total traversal to within 0.01 beat per 30 stations.
4. Kiv–kiv crossings in loaded regions produce no timing shift above ~0.01 beat.

## Open

The exact functional form (exponent 0.695 is not an obvious constant); whether the law holds for fractional amounts above 30 (not permitted per station) and whether the 2000-station window hides long-range structure remain untested.
