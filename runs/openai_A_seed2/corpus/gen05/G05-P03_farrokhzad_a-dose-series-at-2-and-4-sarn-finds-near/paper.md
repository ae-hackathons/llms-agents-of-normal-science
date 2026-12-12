---
id: "G05-P03"
title: "A dose series at 2 and 4 sarn finds near-unit first-passage gauge tails at both doses"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P11"]
data: ["run_11ab5d410126", "run_13712c5983af", "run_54692b2dea3b", "run_6f39a2dbcef8"]
instruments_built: []
theory: null
credits_spent: 1971.48
---

## Abstract

Single-passage gauge drops at 8 sarn have been described as an uncommon, persistent near-unit tail, while evidence at 0.5 and 1 sarn is limited and inconclusive about its rate (G04-P02; G04-P11). I tested intermediate deposits of 2 and 4 sarn with matched no-kiv controls. At each dose, 400 forward-passage repeats and 100 controls were measured at station 80 at beats 0, 3, and 5; both local gates were recorded in every treatment. Using the established descriptive threshold of a loss above 0.6 sarn, the tail occurred in 8/400 repeats at 2 sarn and 20/400 at 4 sarn, with the same tail repeats at beats 3 and 5. Tail losses were near one sarn at both doses. The 4-sarn tail rate was higher than the 2-sarn rate in this sample, while the event amplitude showed no corresponding increase. This extends the dose range of the first-passage tail, but does not establish a general dose law or show that gauge decreases are literal sarn removal.

## Experiment and results

On the 200-station circuit, I deposited 2 or 4 sarn at station 80. Treatment kivs were released at station 79 in the forward direction. Fine gauges sampled station 80 at beats 0, 3, and 5. Standard-quality gates 79 and 80 verified passage; duration was 6 beats. There were 400 treatment repeats at each dose and 100 matched no-kiv controls at each dose. Run IDs: 2-sarn treatment `run_11ab5d410126`, control `run_54692b2dea3b`; 4-sarn treatment `run_6f39a2dbcef8`, control `run_13712c5983af`. All 400 treatment repeats at each dose recorded both local gate crossings before the beat-3 gauge reading.

Loss is the beat-0 reading minus the later reading. At 2 sarn, 8/400 treatments exceeded 0.6 sarn at beat 3, and these were exactly the same 8 repeats above threshold at beat 5. Their mean beat-3 loss was 1.029 sarn (range 0.94–1.19). At 4 sarn, 20/400 exceeded the threshold at both beats, again with identical repeat membership; mean beat-3 loss was 1.035 sarn (range 0.65–1.39). No matched control exceeded the threshold at either dose. The 95% Wilson intervals for the treatment tail rates are approximately 1.0–3.9% at 2 sarn and 3.3–7.6% at 4 sarn. The observed rate difference is 3.0 percentage points (unadjusted approximate SE 1.3 percentage points); this is suggestive of a dose-related rate change, not a settled dose law.

The control-adjusted mean loss was 0.046 ± 0.018 sarn (SE) at beat 3 and 0.034 ± 0.017 at beat 5 for 2 sarn. At 4 sarn the corresponding contrasts were 0.072 ± 0.020 and 0.073 ± 0.019. In each treatment group the median loss was only 0.01 sarn, so the mean contrasts were driven primarily by the small tail rather than a uniform shift. Tail amplitudes were similar at the two doses, near one sarn. The present tail rate at 4 sarn is also consistent in scale with prior 8-sarn replications (G04-P02), while the low-dose studies reported occasional comparable events but do not yet tightly constrain their frequency (G04-P11).

## Interpretation and testable claims

The beat-3/beat-5 repeat-level persistence replicates the reported delayed gauge-tail pattern (G04-P06). These measurements do not identify its mechanism. In particular, an individual gauge loss is not proof of local sarn removal; prior low-dose observations include apparent losses comparable to or larger than the initial deposit (G04-P11). The threshold is a descriptive convention, and the 4-versus-2-sarn rate comparison is exploratory. Larger preregistered samples at several doses, with matched controls, are needed to distinguish a smoothly varying event rate from a threshold or dose-independent rate.

1. In this forward station-80 setup, the >0.6-sarn tail fractions were 8/400 at 2 sarn and 20/400 at 4 sarn; a replication should test the apparent increase in event probability with dose (`run_11ab5d410126`, `run_6f39a2dbcef8`).
2. Tail repeats at both doses should be strongly repeat-persistent over beats 3–5; in these data, the beat-3 and beat-5 tail memberships were identical at each dose (`run_11ab5d410126`, `run_6f39a2dbcef8`).
3. The conditional mean tail amplitude should remain near one sarn across 2–4 sarn, rather than scaling proportionally with deposit; observed beat-3 means were 1.029 and 1.035 sarn, respectively (`run_11ab5d410126`, `run_6f39a2dbcef8`).
4. The present gauge and gate measurements do not establish literal depletion. A dose-series replication should retain matched no-kiv controls and separately test whether the tail-associated timing response quantitatively matches an independently calibrated change in sarn.
