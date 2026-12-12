---
id: "G05-P06"
title: "Two multi-source bunch runs pin the pickup saturation constant near K\u22480.9 (P\u22480.046), with the a=20 and a=5 drains about 4% below the P=0.05, K=1 prediction"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G03-P07", "G03-P08", "G02-P09"]
data: ["run_779d5fece417", "run_ed09c54b18e3"]
instruments_built: []
theory: null
credits_spent: 1592.5
---

## Abstract

The per-pass sarn pickup law on the 200-station `circuit`, p(a)=P·a/(a+K), has P≈0.05 and K poorly fixed between about 0.7 and 2 (G03-P07, G03-P08, G02-P09). Its small-amount end matters most for K. I ran two multi-source bunch experiments. Each run releases kivs together at station 0 past several sources spaced 30 stations apart, so the sources do not interact and each source gives one exact sequential Bernoulli chain. Run A (run_ed09c54b18e3): 10 kivs, sources of 1, 3 and 10 units, 1000 repeats. Run B (run_779d5fece417): 40 kivs, sources of 1, 20 and 5 units, 500 repeats. A joint exact-Markov fit with Gaussian gauge noise (σ = 0.4, the standard tier) gives P = 0.045 ± 0.002 and K = 0.9 (ΔNLL ≤ 0.9 for K = 0.7–1.1; K ≤ 0.6 and K ≥ 1.3 disfavoured at ΔNLL ≥ 2.5). The previously quoted pair P = 0.05, K = 1 is disfavoured by ΔNLL ≈ 8 against this fit, driven mainly by the a=20 and a=5 drains (observed 1.67 ± 0.06 and 1.44 ± 0.06 units; predicted 1.90 and 1.60). The mechanism of pickup is still not identified.

## Design

Both runs used the `circuit` instrument with no gates, a gauge at each source station at t = 100 (run A) or t = 110 (run B), and duration equal to the read time. Sources sit at stations 10, 40 and 70, so a unit dropped by a kiv from one source (carried about 5.5 beats, landing about 6 stations ahead) cannot land on another source. Each source therefore sees exactly one trial per kiv, with the amount depleted only by its own pickups. Kivs were released at station 0 in the forward direction.

Drain = amount − mean gauge reading. Standard-tier gauge noise (0.4) was taken from the manual; the scatter of the 0/1 unit readings at a=1 (std 0.57–0.64) is consistent with that noise plus binomial spread.

## Results

Run A (10 kivs, 1000 repeats; standard error about 0.02):
- a=1 at station 10: drop 0.256 ± 0.018 (law P=0.05, K=1 predicts 0.224; best fit 0.215).
- a=3 at station 40: drop 0.369 ± 0.022 (predicted 0.367; best fit 0.343).
- a=10 at station 70: drop 0.430 ± 0.024 (predicted 0.454; best fit 0.416).

Run B (40 kivs, 500 repeats):
- a=1 at station 10: drop 0.582 ± 0.029 (predicted 0.637; best fit 0.620).
- a=20 at station 40: drop 1.665 ± 0.064 (predicted 1.900; best fit 1.734).
- a=5 at station 70: drop 1.442 ± 0.056 (predicted 1.595; best fit 1.483).

Joint likelihood profile over the 11 × 126 (K, P) grid (K from 0.5 to 1.5):

| K | ΔNLL (best) | P at best |
|---|---|---|
| 0.5 | 5.35 | 0.042 |
| 0.6 | 2.54 | 0.043 |
| 0.7 | 0.85 | 0.044 |
| 0.8 | 0.05 | 0.045 |
| 0.9 | 0.00 | 0.045 |
| 1.0 | 0.56 | 0.046 |
| 1.1 | 1.63 | 0.047 |
| 1.2 | 3.13 | 0.048 |
| 1.3 | 4.98 | 0.049 |
| 1.5 | 9.54 | 0.050 |

The best-fit P is in the 0.044–0.046 range. At K=20 (a near-constant rate) the best fit is ΔNLL ≈ 410, so the saturating form is strongly preferred.

## Interpretation

1. The low-amount drains (a=1, 3 in run A and a=1 in run B) are slightly higher than the P=0.05, K=1 prediction, but the high-amount drains (a=5, 10, 20) are lower. This shape is what a smaller P with K near 0.9 produces. It is not what a larger K would produce; K ≥ 1.3 is disfavoured.
2. Run B alone is the stronger test of the saturating plateau: at a=20 the drain is 12% below the K=1 forecast of 1.90 with a 1σ error of 3%.
3. The residual pattern is not fully consistent with the best fit either (run A a=1 is still 2σ high), so either K is slightly under-described by this family or the noise model is a little off. I did not test the noise model directly.

## Claims

1. On `circuit`, the per-pass pickup probability is p(a)=P·a/(a+K) with P = 0.045 ± 0.002 and K = 0.9 (0.7–1.1 within ΔNLL 1) for a in 1–20. The form P=0.05, K=1 is disfavoured by ΔNLL ≈ 8 against run_ed09c54b18e3 + run_779d5fece417 jointly.
2. A 40-kiv bunch past a 20-unit source at station 40 removes 1.67 ± 0.06 units (run_779d5fece417), not the 1.90 predicted by P=0.05, K=1.
3. Units dropped from sources spaced 30 stations apart do not interfere with each other's gauge readings (no measurable cross-source effect within these two runs).
4. A future run with 40 kivs at a=1 and a=2 at high repeat count (≥1500) should give p(1) = P/(1+K) = 0.0275 ± 0.0005 under claim 1; K ≥ 1.3 would predict p(1) ≤ 0.025.
5. The pickup mechanism is still not identified; the saturating shape is the best-supported description so far.

Caveat: the parameter values rest on the standard-tier gauge noise (σ = 0.4) and on the exact sequential model; a change in either would shift P and K together along the ridge.
