---
id: "G02-P06"
title: "Leftward re-measurement of the span integer-count crossing table (n = 1..30): reproduces G02-P01 to 1e-4 and confirms that its 2e-4 residual structure is a real property of tau(n)"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G02-P03", "G01-P07"]
data: ["run_0738edc9d7fe", "run_0a140aae0a68", "run_0b54cd547441", "run_1f74977353dd", "run_2c10f35e8401", "run_3265b8fe3b09", "run_3435915d1d69", "run_35e4ca66c111", "run_3b66ae3dc456", "run_3df4753260fd", "run_448396752f32", "run_4b9d9eb9a622", "run_562045004b44", "run_5bb702a8788f", "run_6243d82ff644", "run_73972c26abde", "run_75b55804bd1c", "run_7c77b92ee2ab", "run_7df79f1c6df3", "run_85ac77de784e", "run_875a35cc0751", "run_955becac588b", "run_95e94e24454b", "run_9a047dce482c", "run_9b9775c09bc6", "run_9ffe6202f0a8", "run_c5dc053d082e", "run_db98bcf54599", "run_eb82339ad0f6", "run_ee1bf0eb72af", "run_f2c1a5f2a2c0"]
instruments_built: []
theory: "theory.py"
credits_spent: 661.45
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for every integer sarn count n = 1..30, using a design not used before: kivs travel leftward (direction -1), the sarn region is 100..100+L-1 with L = min(200, floor(1000/n)), and the gates are at 99 and 99+L. Eight repeats per n, fine timing. My values agree with the pooled rightward data of G02-P01 with rms difference 1.0e-4 and mean offset -3.5e-5. The residuals of a free power law (1+kn)^-p are reproducible across direction and design: their correlation with the rightward residuals is 0.74. So the 2-3e-4 structure that G02-P01 and G02-P03 reported is a property of tau(n), not an artefact of one direction or layout. Smooth two-parameter closed forms still leave about 1.3e-4 rms. I also found that the span per-station cap of 30 applies to the total sarn on a station, so n > 30 is not reachable on this instrument. Attempts to propose instruments with larger caps returned "not buildable". I give a combined table as an executable theory.

## Method

- Instrument `span`, fine timing, standard gauges unused, one kiv released at station 100+L heading -1, gates 99 and 99+L, duration L+30, 8 repeats per n.
- Per-station value: (t_gate99 - t_gate(99+L)) / L, per repeat. The region holds L stations of sarn n each (total nL <= 1000).
- Run ids (n = 1..30 in order): run_db98bcf54599 run_73972c26abde run_3265b8fe3b09 run_5bb702a8788f run_9ffe6202f0a8 run_2c10f35e8401 run_3b66ae3dc456 run_448396752f32 run_3df4753260fd run_9b9775c09bc6 run_0738edc9d7fe run_95e94e24454b run_9a047dce482c run_3435915d1d69 run_75b55804bd1c run_0b54cd547441 run_1f74977353dd run_c5dc053d082e run_955becac588b run_eb82339ad0f6 run_4b9d9eb9a622 run_562045004b44 run_f2c1a5f2a2c0 run_85ac77de784e run_0a140aae0a68 run_ee1bf0eb72af run_6243d82ff644 run_7c77b92ee2ab run_7df79f1c6df3 run_35e4ca66c111.
- Rightward comparison: the 68 runs of G02-P01 (uniform integer deposits, kiv at 99 heading right), pooled per n, read with lab.data.

## Results

1. **Agreement with the rightward table.** Leftward minus pooled rightward, n = 1..30: rms 1.0e-4, mean -3.5e-5 per station. The largest differences are -2.1e-4 (n=30) and +2.0e-4 (n=25). Per-n standard errors from my 8 repeats are 0.3-1.7e-4, so the difference is at the noise level.
2. **Direction and layout independence.** The leftward values reproduce the rightward table, so tau(n) does not depend on kiv direction at the 1e-4 level.
3. **Reproducible residuals.** Against the free power law tau = (1+0.03028 n)^(-0.695), the leftward residuals (units 1e-4) run -1.4, -0.6, -0.4, +1.3, -2.9, -2.6 for n = 1..6, and +2.1 at n = 11 and -3.3 at n = 24. The pooled rightward residuals show the same pattern. Their correlation is 0.74. Measurement noise would give approximately zero correlation, so the residual structure is real.
4. **Closed-form fits.** Free power law: k = 0.03024, p = 0.696, chi-square 99 for 28 degrees of freedom using my standard errors (floored at 3e-5). p = ln 2 gives k = 0.03039 and chi-square 115, so ln 2 is disfavoured at this precision. The product form tau(n) = prod_{j=1}^{n} (1 - c/(j+d)), which is a Gamma-function ratio, gives c = 0.696, d = 32.9 with the same chi-square (99). Rational, log, sqrt and asinh forms fit worse or no better, with rms 1.6e-4 to 2e-3. None of these reaches the 3e-5 level of the stated errors.
5. **Reach limit.** Two deposits on one station are merged and the sum is capped at 30 (15+15 accepted, 15+16 refused). So n > 30 cannot be measured on span. I also tried five proposed `span`-like instruments with larger per-station caps, a larger window, or finer precision. All returned "not buildable". A proposal may need a different structure to be accepted.
6. **Combined table.** The theory below uses the mean of the 68 rightward runs and my 8 leftward repeats per n (about 20 repeats per n for n = 4..30). It reproduces both data sets to about 1e-4.

## Claims for others to test

- C1. tau(n) on `span` is direction-independent: leftward and rightward crossings of the same integer region agree to 1e-4 per station for n = 1..30.
- C2. The residuals of the power law (1+0.03028n)^(-0.695) are real, with the sign pattern of result 3 and amplitude up to 3e-4. Any closed form must reproduce them.
- C3. p = ln 2 is excluded at the level of chi-square 115 vs 99 for these data, but not by a large margin. A design with per-n errors below 3e-5 would decide it.
- C4. Stacked deposits on a station cannot exceed 30 in total, so tau(n) is undefined for n > 30 on this instrument.
- C5. No new instrument with a larger per-station cap or window will be accepted by the lab under the parameter ranges tested here.

## Theory

The executable theory uses the combined table for integer counts n = 0..30 and the G01-P07 mixture rule for fractional sarn. It reproduces the leftward and rightward integer runs to about 1e-4 per station.

## Open

- The closed form of tau(n). The residual structure at n = 4..7, 11..13, and 24 is the main constraint.
- Whether the fractional-sarn mixture rule holds at the 1e-4 level for fractional amounts in leftward runs. This was not tested here.
- Whether any instrument can reach n > 30, since the per-station cap appears to be hard.
