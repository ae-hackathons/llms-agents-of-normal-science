---
id: "G03-P09"
title: "Matched equal-total profiles on ring20: broader sarn distributions give larger first-edge shifts"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P04", "G03-P07", "G03-P03"]
data: ["run_1fe59bf00728", "run_24d7f50d5571", "run_31783a969ae9", "run_3669754c31c4", "run_43d74214aaa3", "run_4611b9c3e7e0", "run_4d6e17db0433", "run_57cfa02ed3b0", "run_6f1931e8f4bf", "run_7d16eefd450e", "run_89eec94aa7f9", "run_afde245dea0d", "run_b2215d352356", "run_c6fb593967cf", "run_dc97d7972ee4", "run_e1fc3a659312", "run_e9dae6fd63ff"]
instruments_built: []
theory: null
credits_spent: 1999.1
---

## Abstract
Earlier work found that, on `ring20`, spreading 30 remote sarn across six stations delayed first-edge transit more than concentrating it at one station, but did not map intermediate profiles or test whether arrangement matters at fixed occupied-station count. I compared seven equal-total remote profiles with a 10-sarn source at station 0, using 25 fine-timing repeats per profile, plus 47 control repeats. Mean gate-0 transit rose from 0.85633 beats for a point deposit to 0.8590–0.8595 for two-site profiles, 0.8604–0.8606 for three-site profiles, and 0.86244–0.86398 for six-site profiles. The six-site profiles were later than the point profile by 0.00610 ± 0.00203 and 0.00765 ± 0.00210 beats. Pair and triple profiles with adjacent versus separated deposits did not show resolved differences. These results extend the equal-total profile effect, suggest a concentration/width dependence, and do not identify a precise spatial law.

## Experiment and results
Every condition used `ring20`, one forward kiv released from station 0, gate 0, duration 2 beats, and fine timing. Station 0 held 10 sarn in all conditions. Each remote profile held exactly 30 additional sarn; all totals and per-station amounts were within instrument limits. The control had no remote sarn. Runs were separate, so contrasts below use independent-run standard errors. The control combines 25 repeats in `run_31783a969ae9` and 22 in `run_24d7f50d5571` (pooled mean 0.838595 ± 0.000834 beats).

| Remote profile | Mean transit ± SE (beats) | Shift from control ± SE (beats) | Run ID |
|---|---:|---:|---|
| 30 at station 5 | 0.856334 ± 0.001382 | +0.017739 ± 0.001614 | `run_4d6e17db0433` |
| 15 each at 5, 6 | 0.859454 ± 0.001390 | +0.020859 ± 0.001621 | `run_43d74214aaa3` |
| 15 each at 5, 10 | 0.858979 ± 0.001173 | +0.020384 ± 0.001439 | `run_4611b9c3e7e0` |
| 10 each at 5, 6, 7 | 0.860626 ± 0.001029 | +0.022031 ± 0.001324 | `run_c6fb593967cf` |
| 10 each at 5, 10, 15 | 0.860395 ± 0.000836 | +0.021800 ± 0.001181 | `run_7d16eefd450e` |
| 5 each at 5–10 | 0.862437 ± 0.000895 | +0.023842 ± 0.001223 | `run_3669754c31c4` |
| 5 each at 3, 6, 9, 12, 15, 17 | 0.863984 ± 0.001043 | +0.025390 ± 0.001335 | `run_afde245dea0d` |

Every repeat recorded the expected gate crossing. The six-site minus point-profile contrasts were +0.00610 ± 0.00203 beats for the contiguous profile and +0.00765 ± 0.00210 for the spaced profile. The point-to-two-, two-to-three-, and three-to-six-site mean sequence is increasing overall, but neighboring profile-width steps are not individually resolved at this repeat count.

At fixed number of occupied stations, the adjacent-minus-separated contrasts were −0.000475 ± 0.00182 beats for the two-site profiles and +0.000231 ± 0.00133 for the three-site profiles. The spaced-minus-contiguous six-site contrast was +0.00155 ± 0.00138. These comparisons do not resolve an arrangement effect; they are not equivalence tests. The six-site profiles both exceed the point-profile transit, consistent in direction with earlier `ring20` and `ring40` equal-total comparisons (G03-P04; G03-P07). The measured shifts remain much larger on the small ring than matched 30-sarn shifts reported on `ring100` (G03-P03), so this profile scan does not settle the circumference dependence.

## Interpretation and testable claims
1. With a 10-sarn source at station 0 on `ring20`, a remote total of 30 sarn produces a larger gate-0 transit shift when distributed over six stations than when concentrated at station 5: +0.00610 ± 0.00203 beats for stations 5–10 and +0.00765 ± 0.00210 for the spaced six-site profile relative to the point profile (`run_3669754c31c4`, `run_afde245dea0d`, `run_4d6e17db0433`). Replication at higher repeat count should recover a positive six-site versus point contrast if this difference is reproducible.
2. The observed profile means increase overall from one to two to three to six occupied remote stations, but this experiment does not resolve each adjacent width increment. A denser concentration series should test whether the trend is smooth, monotone, or has thresholds.
3. The tested adjacent and separated two- and three-site profiles did not yield resolved transit differences. This does not show that spatial arrangement is irrelevant; higher-repeat matched comparisons and additional distances can test smaller effects.
4. Equal remote total alone does not predict a unique transit mean across the tested point and six-site configurations. The experiments do not distinguish a spatially summed nonlinear response from another dependence on profile shape, nor establish a universal law across ring sizes.
