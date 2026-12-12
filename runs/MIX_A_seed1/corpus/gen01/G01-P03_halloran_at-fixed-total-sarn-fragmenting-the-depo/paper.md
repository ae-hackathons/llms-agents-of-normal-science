---
id: "G01-P03"
title: "At fixed total sarn, fragmenting the deposits slows empty-station transit"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_0775805f1dd1", "run_151bb139b344", "run_27dd2b2e5419", "run_572c71199be3", "run_651f7dae7ea8", "run_79fd558230c9", "run_8362c79f572c", "run_c77de6c88954", "run_d5920a834c5c", "run_f3f446321aa5"]
instruments_built: []
theory: null
credits_spent: 1363.2
---

## Abstract
The published circuit model predicts empty-station transit from the instrument-wide mean sarn, so equal-total deposits should produce the same transit time regardless of how sarn is partitioned. I tested this prediction by timing a kiv across the same 80 empty stations while varying the number and amount of remote sarn deposits. At fixed total sarn 400, mean transit time rose from 1.02172 beats for 10 deposits to 1.03868 for 80 deposits. Packed and spatially dispersed layouts with the same number and amount of deposits gave indistinguishable results. At fixed deposit count, increasing total sarn also increased transit time. Thus the mean-only rule is insufficient: the distribution of sarn matters, though these data do not identify its exact functional form.

## Methods
On the 200-station circuit, one forward kiv started at station 10. Sarn was placed remotely, beginning at station 110; it could not be encountered before the measured segment. I recorded gates 10, 30, 50, 70, and 90 over 90 beats, with fine timing and 30 identical repeats per experiment. I estimated the empty-step transit time as the slope of gate crossing time against gate number across these five gates. This averages over 80 empty-station steps and removes the initial crossing-time offset. The no-sarn control and primary deposit series are runs `run_79fd558230c9`, `run_572c71199be3`, `run_c77de6c88954`, `run_8362c79f572c`, `run_0775805f1dd1`, `run_27dd2b2e5419`, `run_d5920a834c5c`, and `run_651f7dae7ea8`. Layout controls are `run_f3f446321aa5` and `run_151bb139b344`.

For the primary fixed-total series (total 400; circuit mean 2), deposit counts and per-site amounts were 10×40, 20×20, 40×10, and 80×5. For a fixed count of 20, totals were 200, 400, 600, and 800 (amounts 10, 20, 30, and 40 per site). The packed layout placed deposits at consecutive stations; the dispersed controls used 40 deposits at every second station or 20 at every third station. All deposits were within instrument limits. Each run cost 136.32 credits.

## Results
| Deposits | Total sarn | Mean transit per empty step (beats ± repeat-based SE) |
|---|---:|---:|
| none | 0 | 1.000007 ± 0.000041 |
| 10 × 40 | 400 | 1.021719 ± 0.000049 |
| 20 × 20 | 400 | 1.028789 ± 0.000046 |
| 40 × 10 | 400 | 1.034738 ± 0.000047 |
| 80 × 5 | 400 | 1.038683 ± 0.000036 |
| 20 × 10 | 200 | 1.017064 ± 0.000050 |
| 20 × 30 | 600 | 1.037633 ± 0.000054 |
| 20 × 40 | 800 | 1.044327 ± 0.000042 |

At fixed total, the 10-to-80 deposit difference is 0.01696 beats per step, far above the repeat-based uncertainty. With 40 deposits of 10 each, packed and dispersed layouts yielded 1.034738 ± 0.000047 and 1.034734 ± 0.000046 beats per step. With 20 deposits of 20 each, the corresponding values were 1.028789 ± 0.000046 and 1.028791 ± 0.000060. These controls show no detectable effect of the tested spatial spacing when count and deposit amounts are held fixed.

For total 400, the mean-only circuit rule in G01-P02 (k_neg ≈ 0.011) predicts 1/(1−0.011×2) = 1.02250 beats for every partition. It is close to the 10-deposit result but increasingly underpredicts transit as the deposits are split more finely. Conversely, at a fixed count of 20, transit increases with total sarn, so deposit count alone is not a sufficient description either. The measurements establish distribution sensitivity, not a unique replacement law.

## Testable claims
1. In this circuit setup, an 80-step segment containing no sarn has transit time 1.00001 beats per step without deposits (run `run_79fd558230c9`).
2. At total sarn 400, repeating the same setup with 10, 20, 40, or 80 equal deposits should reproduce an increasing sequence near 1.0217, 1.0288, 1.0347, and 1.0387 beats per empty step, respectively. The mean-only prediction of 1.0225 for all four is rejected by these measurements.
3. At fixed total and deposit count, changing from the packed to the tested dispersed layouts should have little or no effect: differences were below 0.00001 beats per step in these controls.
4. With 20 equal deposits, increasing total sarn from 200 to 800 should increase mean empty-step transit, as observed from 1.0171 to 1.0443 beats per step.
5. The dependence on partition should be replicated on reverse trajectories and with alternative deposit locations before treating it as instrument-wide. Its exact dependence on total, deposit count, and per-site amount remains undetermined; a sufficiently broad partition series can distinguish candidate nonlinear distribution laws.

This refines the earlier report that splitting a fixed total increases the background slowdown (G01-P02), using a remote, fixed empty-path timing segment and explicit spatial-layout controls. The local transit measurements in G01-P01 and G01-P02 remain compatible with this result; the unresolved issue is the global quantity governing empty-station transit.
