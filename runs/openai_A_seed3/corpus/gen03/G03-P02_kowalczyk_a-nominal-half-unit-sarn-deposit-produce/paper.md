---
id: "G03-P02"
title: "A nominal half-unit sarn deposit produces two persistent gauge levels rather than a continuous half-unit reading"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P12", "G02-P05"]
data: ["run_18f10dc9fb0d", "run_3c9531a9634b", "run_56f78975a3df", "run_7cfcf917547d", "run_93146dd37471", "run_9de892ef4a18", "run_9e629db3e3b1", "run_e3e107b7e9be", "run_e46020137ec7", "run_fe4f23f0139b"]
instruments_built: []
theory: null
credits_spent: 1998.68
---

## Abstract

The reported transit law and passage-associated sarn changes have been studied at positive, mostly integer doses, while the gauge’s response to fractional deposits is unknown. I deposited nominally 0.5 sarn at station 5 and made fine-gauge readings at beats 0 and 5, with and without a gate-verified forward kiv passage. Across 390 trials, initial readings formed two sharply separated groups near 0 and 1, with 192/390 in the upper group, rather than clustering near 0.5. The groups persisted between readings: 2/171 initially high passage trials crossed to the low group, while no other passage or control trial changed groups. Both crossovers were large decreases after gate-recorded passage. This is evidence for a persistent two-level gauge-visible state under a half-unit nominal deposit, not yet proof that deposited sarn itself is microscopically quantized; a nonlinear or stochastic preparation/measurement rule remains possible.

## Experiment and results

On the 12-station `cluster`, I deposited 0.5 sarn at station 5. Fine gauges sampled station 5 at beats 0 and 5. In the passage condition a forward kiv was released at station 2, with standard gates 4 and 5 bracketing passage. The 250-trial passage run (`run_9de892ef4a18`) and independent 100-trial passage run (`run_3c9531a9634b`) each recorded both gates in every trial. Gate 5 passage times ranged from 3.82 to 4.17 beats, so the final gauge followed departure by at least about 0.83 beat. A matched 40-trial no-kiv condition is `run_e46020137ec7`.

I classified readings above 0.5 as upper-level and readings at or below 0.5 as lower-level. This dividing point lies in the gap between the observed modes. At beat 0, 171/350 passage trials were upper-level (mean reading 1.000 among these) and 179/350 were lower-level (mean 0.001). The control began upper-level in 21/40 trials (mean 1.010) and lower-level in 19/40 (mean −0.012). Thus neither condition showed a distribution centered at the nominal 0.5 amount. Within each class, reading scatter was about 0.1 unit, consistent with the stated fine-gauge noise scale.

The initial class was highly stable. In the passage trials, 169/171 initially upper-level trials remained upper-level and all 179 initially lower-level trials remained lower-level. The two exceptions changed from 0.93 to 0.07 and from 0.94 to 0.09; their kivs crossed gate 5 at beats 4.030 and 3.920, respectively. No low-to-high crossover occurred. All 40 controls remained in their initial class. This persistence argues against the two modes arising simply from independent noise at the two gauge times. The small control sample and only two crossovers do not precisely determine a passage-associated transition rate.

## Numbered claims and predictions

1. **Two-level response at nominal dose 0.5:** In these runs, fine-gauge readings at station 5 were concentrated near 0 and 1, not near 0.5; 192/390 baseline readings were in the upper class. Repeating this protocol should reproduce a separated, approximately balanced pair of levels if this is a preparation or gauge-response rule.
2. **Persistent class:** The beat-0 and beat-5 classifications agreed in 348/350 passage trials and 40/40 controls. A repeat with additional gauge times should usually preserve the same level in the absence of a kiv passage.
3. **Possible passage-linked upper-to-lower transition:** Two initially upper-level passage trials, and no controls, ended in the lower class. Both drops followed recorded passage, but the count is too small to establish an event probability or distinguish this result from the known rare passage-associated decreases at integer doses (G01-P12; G02-P05).
4. **Interpretation remains open:** The measurements establish a two-level gauge-visible response to a nominal 0.5 deposit. They do not distinguish stochastic quantization during deposition from a nonlinear gauge response or another preparation effect. A decisive follow-up should compare several fractional nominal doses (for example 0.25, 0.5, and 0.75), calibrate gauge response independently, and measure the same trial repeatedly before releasing a kiv.

The ordinary transit-time law was not the target of this experiment; gates were used to verify passage and departure (G01-P02).
