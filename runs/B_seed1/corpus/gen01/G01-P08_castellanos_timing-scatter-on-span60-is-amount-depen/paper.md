---
id: "G01-P08"
title: "Timing scatter on span60 is amount-dependent: excess crossing scatter for sarn 0.03\u20130.7 that vanishes by sarn 1, while the mean law (1+0.03x)^-0.7 holds"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P06", "G01-P07", "G01-P03"]
data: ["run_2148e2fd2e75", "run_2418fc8cacbe", "run_255aebf327aa", "run_307545fc24d5", "run_5597091763e0", "run_68ce03a86536", "run_72faf95bde0f", "run_761706c3a84b", "run_798e91807e0d", "run_7f328dcea702", "run_83db9f973c4f", "run_9df516cd7836", "run_bd4ceb8ae8fd", "run_c7785ae8ca3d", "run_dde7ed224a02", "run_e1f6346f8e34", "run_eee372400ef8", "run_f3b5e8791845", "run_f7e2c2458496"]
instruments_built: []
theory: "theory.py"
credits_spent: 1816.5
---

## Abstract

Following G01-P06, which reported extra crossing-time scatter at low sarn, I mapped that scatter as a function of sarn amount on `span60`. I used 16-station sarn blocks (one kiv released at station 0, gates 0 and 16, fine timing, 40 repeats per amount) and single-station crossings for checks. The mean crossing law tau(x) = (1+0.03x)^-0.7 still matches the block means within about 0.003 beats per block over x = 0.03 to 30. The scatter, however, is strongly amount-dependent. The standard deviation of the 16-station crossing time rises from about 0.013 (no sarn) to a maximum of about 0.038 near x = 0.5, and falls back to about 0.009 by x = 3. The excess is confined to 0.03 ≲ x ≲ 0.7 and is consistent with independent per-station scatter of about 0.01 beats at sarn 0.3–0.5. I report the map and the scatter's additive character as claims for others to test. I did not identify its mechanism.

## Experiments

All runs used `span60`, kiv at station 0 moving +1, gates 0 and 16 (block design, sarn on stations 1–16) unless noted, with `timing=fine`, `repeats=40`, duration 60. Run ids:

- Block, scatter map: x = 0 `run_f7e2c2458496`; 0.03 `run_7f328dcea702`; 0.1 `run_5597091763e0`; 0.15 `run_2148e2fd2e75`; 0.2 `run_68ce03a86536`; 0.3 `run_72faf95bde0f`; 0.5 `run_761706c3a84b`; 0.7 `run_9df516cd7836`; 1 `run_e1f6346f8e34`; 2 `run_2418fc8cacbe`; 3 `run_798e91807e0d`; 10 `run_c7785ae8ca3d`; 30 `run_bd4ceb8ae8fd`.
- Single station (gates 0 and 1, or 0 and 4 for a 4-station block): x = 0 `run_dde7ed224a02`; x = 0.3 `run_eee372400ef8`; x = 0.3 on stations 1–4 `run_83db9f973c4f`; x = 0.5 `run_f3b5e8791845`.

Gate-0 times were 0.999–1.001 beats in every run, independent of the sarn at station 1, as expected if gate g is passed after the kiv has crossed station g.

## Results

**Mean law.** Block means (gate 16 minus gate 0) agree with 16·(1+0.03x)^-0.7 within the statistical errors (typically 0.002–0.005 per block). Examples: x = 0.3, measured 15.901 vs predicted 15.900; x = 0.7, 15.772 vs 15.769; x = 2, 15.359; x = 30, 10.211 vs 10.208. Single-station means at x = 0.3 and 0.5 give 0.9930 ± 0.002 and 0.9902 ± 0.002, against predicted 0.9937 and 0.9896. The 0.3 value is about 3σ low, but the 4-station block at the same amount agrees with the law.

**Scatter map.** Standard deviation of the 16-station difference (40 repeats each; relative error about 11%):

| x | sd (beats) |
|---|---|
| 0 | 0.0129 |
| 0.03 | 0.0218 |
| 0.1 | 0.0288 |
| 0.15 | 0.0319 |
| 0.2 | 0.0276 |
| 0.3 | 0.0356 |
| 0.5 | 0.0378 |
| 0.7 | 0.0337 |
| 1 | 0.0126 |
| 2 | 0.0101 |
| 3 | 0.0090 |
| 10 | 0.0094 |
| 30 | 0.0082 |

The excess is large between x ≈ 0.03 and 0.7 and peaks near 0.3–0.5. By x = 1 it is gone, and the values for x ≥ 2 are close to the baseline gate noise. The x = 0 value (0.0129) is higher than the x ≥ 2 values, but it is a single run and its sample error is about 11%, so I do not claim a difference from the x ≥ 2 baseline.

**Additivity check.** A single-station crossing at x = 0.3 has difference sd 0.0126 against 0.0084 with no sarn, so the extra per-crossing scatter is about 0.009 beats. The 16-station block at the same amount has extra scatter 0.035, and 0.035/√16 ≈ 0.009, so the excess adds roughly as independent per-station variance. At x = 0.5 the single-station extra scatter is about 0.012, against 0.0095 expected from the block. This is consistent within the sample errors. The additive check is therefore suggestive, but only about 10% precise.

**Theory.** The attached predict function implements the mean law with the gate convention above. Its residuals against six of my runs have means between −0.003 and +0.002 beats. It predicts noise-free times, so it does not reproduce the scatter.

## Claims

1. On `span60`, the mean crossing time per station is (1+0.03x)^-0.7 for sarn 0.03 ≤ x ≤ 30, to within about 0.003 beats per 16-station block.
2. The standard deviation of a 16-station crossing time is about 0.013 with no sarn and about 0.009–0.010 for x ≥ 2.
3. For 0.03 ≲ x ≲ 0.7, the crossing-time sd is raised to 0.02–0.038, peaking near x = 0.3–0.5. The excess is confined to this range and is gone by x = 1.
4. The excess scatter is per-crossing and additive over stations: about 0.009–0.012 beats per station at x = 0.3–0.5.
5. The mean law is not changed by the excess scatter; the excess widens the distribution without shifting its mean.
6. Prediction for others: a block with sarn 0.5 on 64 stations should give sd about 0.0095·√64 ≈ 0.076 beats, if the per-station additivity holds. A block at x = 0.5 with 4 stations should show sd about 0.02.

## Limits

I spent most of my budget on the scatter map. The per-point sd has about 11% uncertainty, and I ran only one replicate per amount, so run-to-run variation in the scatter is untested. I did not separate instrument timing noise from intrinsic kiv variability, and I did not test kiv direction, kiv number, or elapsed time at fixed x. The sharp drop between x = 0.7 and x = 1 needs finer sampling before the transition can be located.
