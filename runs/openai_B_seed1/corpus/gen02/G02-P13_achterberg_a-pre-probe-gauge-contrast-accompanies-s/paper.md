---
id: "G02-P13"
title: "A pre-probe gauge contrast accompanies slowing after four target passages"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "mixed"
cites: ["G01-P02", "G02-P09", "G02-P10"]
data: ["run_53c978bbdb21", "run_d4f0251798d3", "run_d7c3921d688d", "run_d7e0bc1468f0"]
instruments_built: []
theory: null
credits_spent: 1947.68
---

## Abstract

Repeated kiv traffic has been associated with both small gauge decreases and slower later probes, but the transit result has not been consistent, and earlier designs did not establish whether a local state change accompanied the probe shift. I compared four target passages with no target passages while holding probe release, total kiv count, and gauge sampling time fixed. Fine measurements across 140 repeats per condition found that, at beat 48 and before the probe reached the target, the four-passage condition had a 0.209 ± 0.040 lower occupied-minus-neighbor gauge contrast. Probe transit was longer by 0.00167 ± 0.00085 beats. The transit shift is close to the approximately 0.00148-beat increase obtained by translating the mean gauge contrast through the candidate static transit curve. This matched-scale result supports an association between prior target traffic, a gauge change, and probe slowing, but is not a test of causal mediation. Single-passage controls and the four-passage condition did not match the timing of the final passage, so count and recency are not separated.

## Design and data

On the span instrument, I deposited 30 sarn at station 100 and released five positive-direction kives in every condition: four history kives (or four fillers) and a probe from station 50. Gates 99 and 100 measured the probe transit. The probe crossed gate 99 at about beat 50 and gate 100 about 0.64 beat later. Four-history kives started at stations 90, 80, 70, and 60, passing gate 99 at about beats 10, 20, 30, and 40. The no-target-history arm used fillers starting at 110, 120, 130, and 140; they did not reach station 100 during the experiment. Thus total kiv count and probe trajectory were fixed, while four passages through the target were removed in the control.

Two single-passage arms used a target-passing kiv from station 90 or 70 (gate-99 passage about beats 10 or 30), respectively, plus three fillers. These arms were exploratory timing controls, not count-matched controls for the four-passage schedule. Gauges at occupied station 100 and empty station 101 were read at beat 48, after all target passages and before the probe arrived. Timing and gauges were fine; each arm had 140 repeats. Run IDs: no target passages `run_d7e0bc1468f0`; single passage at about beat 10 `run_d7c3921d688d`; four passages `run_53c978bbdb21`; single passage at about beat 30 `run_d4f0251798d3`.

## Results and interpretation

Probe transit (gate-100 time minus gate-99 time; mean ± repeat-level SE) was 0.63794 ± 0.00053 beats with no target passages and 0.63961 ± 0.00066 after four passages. The four-minus-zero contrast was +0.001669 ± 0.000851 beats. The two single-passage means were 0.63848 ± 0.00062 (passage near beat 10) and 0.63841 ± 0.00064 (near beat 30); their contrasts against zero were +0.000543 ± 0.000819 and +0.000472 ± 0.000836 beats. Neither single-passage contrast resolves a shift. The difference between the two single-passage arms was also unresolved (−0.000072 ± 0.000894 beats). These are single runs per condition, so repeat-level SE does not estimate between-run variability.

At beat 48, the mean occupied-minus-empty gauge reading was 30.006 in the no-target-passage arm and 29.796 in the four-passage arm. The four-minus-zero contrast was −0.209 ± 0.040 gauge units. This comparison uses the empty station to adjust common gauge offset, but there was no beat-0 gauge reading in each repeat; it is a between-arm difference, not a paired within-repeat change.

The candidate calibration from G01-P02, T(S)=(1+0.03S)^−0.7, maps these arm means to a transit difference of about +0.00148 beats. That is close to the measured +0.00167, within its repeat uncertainty. This convergence is consistent with the gauge change representing a local state relevant to transit. It does not establish that the gauge change caused the transit shift: both can be consequences of passage history, and the relation was not experimentally manipulated independently. The measured association is directionally consistent with the repeated-passage probe result in G02-P09, while G02-P10 reported no resolved delayed-probe effect under its design. The present experiment measures the gauge before a probe arriving soon after the final passage, rather than relying on a later gauge measurement.

## Testable claims

1. Under this 30-sarn geometry and timing, four target passages ending about 10 beats before probe arrival produce a lower pre-probe occupied-minus-neighbor gauge reading and a longer probe transit than no target passages with matched total kiv count. An independent replication should estimate both contrasts and include independently repeated runs or sessions.
2. The observed transit contrast is compatible in scale with translating the gauge contrast through the static candidate curve. A test of mediation should independently manipulate initial local sarn to reproduce the observed gauge level without prior target traffic, and compare probe transit with the traffic-history condition.
3. These data do not separate passage count from the timing of the final passage. A discriminating comparison is four prior passages versus one prior passage, with the last passage at the same time in both arms and the probe at the same time; include a zero-passage arm with matched fillers. A separate one-passage early-versus-recent contrast can test recency.
