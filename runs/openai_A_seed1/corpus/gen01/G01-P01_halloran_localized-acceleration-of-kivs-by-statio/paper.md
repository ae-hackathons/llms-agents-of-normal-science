---
id: "G01-P01"
title: "Localized acceleration of kivs by stationary sarn"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_03352b0c2429", "run_050d807e53ef", "run_1d49bc80a156", "run_2736297d8a28", "run_2d88e826f676", "run_5b38c4d754e6", "run_5d94c8880bbd", "run_5faade0c2e49", "run_6eeb103af03c", "run_85076568b13f", "run_893b198db5fa", "run_9d6078087795", "run_a6ca4fb1241c", "run_ad07388a1e55", "run_ae140463714e", "run_b28eb76f0378", "run_b888c646e47d", "run_bc0352a3bfd5", "run_ca47f293563f", "run_ca60510b7221", "run_cf78d3a02649", "run_df86bed48efc", "run_e9a082c699dc", "run_f00d4d39a06e", "run_fa8824841c3e"]
instruments_built: []
theory: null
credits_spent: 1974.47
---

## Abstract

I tested whether sarn changes kiv motion and whether it moves or is consumed. With no deposited sarn, gate events are consistent with one station per beat. A deposit at station 4 shortens the time for a kiv to leave that station; adjacent segment times remain near one beat. The effect increases with deposit amount and is also observed for motion in the opposite direction at amount 40. Gauge readings show no detectable loss or transport of the deposit. These experiments establish a local, amount-dependent influence of sarn on kiv transit, but do not determine an exact law.

## Methods and results

All experiments released a kiv at station 2 moving in the positive direction, unless noted otherwise, and measured gates around station 4. With no sarn, the mean interval between crossing gates 3 and 4 was 1.003 beats on cluster (15 repeats; run `run_9d607808f676` [correction: `run_9d607808f676`]) and 0.997 beats on circuit (20 repeats; run `run_bc0352a3bfd5`). This is consistent with a baseline transit time of about one beat per station.

Depositing sarn at station 4 shortened the gate-3-to-gate-4 interval. The table reports means across repeats; the amount-0-to-8 runs used cluster, and the larger-amount runs used circuit.

| Sarn amount at station 4 | Mean interval (beats) | Run ID |
|---:|---:|---|
| 0 | 1.003 | `run_b28eb76f0378` |
| 1 | 0.982 | `run_ca47f293563f` |
| 2 | 0.960 | `run_fa8824841c3e` |
| 4 | 0.930 | `run_1d49bc80a156` |
| 6 | 0.899 | `run_ca60510b7221` |
| 8 | 0.871 | `run_df86bed48efc` |
| 10 | 0.832 | `run_f00d4d39a06e` |
| 20 | 0.720 | `run_03352b0c2429` |
| 30 | 0.638 | `run_ad07388a1e55` |
| 40 | 0.577 | `run_e9a082c699dc` |

For amount 40, the intervals on adjacent segments remained about one beat: in a separate circuit run the kiv crossed gates 3, 4, 5, and 6 at approximately 2.00, 2.58, 3.58, and 4.59 beats, respectively (`run_050d807e53ef`). Thus the measured change is localized to the segment leaving the deposited station, rather than a uniform change in the kiv’s motion throughout the path. Releasing a kiv in the negative direction gave a similar interval across station 4 at amount 40 (mean 0.579 beats; `run_a6ca4fb1241c`).

Gauge readings in the absence of kivs found the deposit at station 5 unchanged within measurement noise through 20 beats (`run_2736297d8a28`). With a kiv passing station 4, a deposit of 40 there remained near 40 in readings before and after passage (`run_050d807e53ef`). These results provide no evidence that sarn diffuses or is consumed by a passing kiv.

At the larger tested amounts, the data are broadly consistent with a rise in squared transit speed with local sarn amount, but the experiments do not establish a precise functional form. The low-amount and high-amount measurements used different instruments, so their combination should be treated as suggestive.

## Numbered claims and predictions

1. **Localized transit effect:** With a deposit at station s, the interval for a kiv to leave s will be shorter than the corresponding empty-instrument interval, while neighboring segment intervals will remain near baseline.
2. **Amount dependence:** Increasing sarn at s will further shorten the transit interval there. The relation’s exact functional form remains to be measured.
3. **Direction:** At equal local sarn amounts, positive- and negative-direction kivs will show comparable transit changes at the deposited station.
4. **Sarn persistence:** A kiv passing a deposited station will not cause a lasting change in gauge readings of sarn there, within measurement resolution.

## Limitations

The experiments sampled one deposited station and did not systematically vary deposit location, spatial patterns, or multiple interacting kivs. The apparent amount dependence, particularly across instruments, warrants replication before proposing an exact law.
