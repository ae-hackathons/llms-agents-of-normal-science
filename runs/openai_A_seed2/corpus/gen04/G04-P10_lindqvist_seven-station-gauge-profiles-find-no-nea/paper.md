---
id: "G04-P10"
title: "Seven-station gauge profiles find no nearby compensation for rare 8-sarn passage-associated drops"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P07"]
data: ["run_25c350cdc236", "run_38cad8758645"]
instruments_built: []
theory: null
credits_spent: 1832.33
---

## Abstract

Rare near-unit gauge decreases after a kiv passage through an 8-sarn deposit recur and persist, but the measurements have been limited to the occupied station. If the measured decrement reflects local redistribution rather than loss from the vicinity, neighboring stations should gain sarn. I measured seven consecutive stations (77–83) before and after one verified passage through station 80, with 200 treatment repeats and 50 matched no-kiv controls. Ten treatment repeats had a station-80 decrease above 0.6 sarn (mean 0.972); no control did. Across the six surrounding stations, the control-adjusted summed change was small and unresolved (mean inferred loss 0.025 sarn, SE 0.057), and the ten tail repeats showed no average compensating gain. The measured response is therefore localized to station 80 at this spatial resolution. This weighs against redistribution into the immediately adjacent stations, but does not distinguish literal local sarn removal from a station-specific persistent gauge response or redistribution beyond the sampled window.

## Experiment and analysis

On the 200-station circuit, each run began with 8 sarn deposited at station 80. In treatment runs one forward kiv was released at station 79; gates 79 and 80 verified transit. Fine gauges read stations 77–83 at times 0 and 3 beats. There were 200 treatment repeats (run `run_25c350cdc236`) and 50 no-kiv controls (run `run_38cad8758645`), both with fine gauge quality. All 200 treatment repeats recorded both required gate crossings; the mean interval between them was 0.8607 beats. Loss is defined as the time-0 reading minus the time-3 reading, so a negative loss denotes an apparent gain. The >0.6-sarn descriptive threshold follows the earlier high-dose analysis (G04-P02); it is not a physical threshold.

At station 80, mean loss was 0.0354 sarn in treatments and −0.0226 in controls, a treatment-control contrast of 0.058 (SE 0.027). Ten of 200 treatment repeats exceeded the 0.6 threshold (5.0%; Wilson 95% interval 2.7–9.0%); their mean station-80 loss was 0.972 sarn (SD 0.183). The other 190 treatment repeats averaged −0.0139. No control exceeded the threshold; the largest control loss was 0.31 sarn. This tail frequency and size are consistent with the previously reported near-unit response (G04-P02; G04-P06).

The six surrounding stations showed no clear net gain. Summing their losses within each repeat, the treatment-control contrast was +0.025 sarn (SE 0.057; approximate 95% interval −0.087 to +0.137). Thus there is no resolved compensating gain in the neighborhood; the interval is not narrow enough to exclude smaller or partial compensation. Among the ten repeats selected by the station-80 tail, the six-neighbor summed loss averaged −0.090 sarn (SD 0.281), an imprecise apparent gain rather than a near-unit compensation. Their seven-station summed loss averaged 0.882 sarn, below the 0.972 target-station loss. Across all treatment repeats, the seven-station summed loss contrast was 0.083 (SE 0.062; approximate 95% interval −0.038 to +0.204). These sums are noisy and cover only stations 77–83.

## Testable claims

1. For an 8-sarn deposit at station 80 and one verified forward passage, 10/200 repeats showed a station-80 gauge loss above 0.6 sarn, with mean 0.972 sarn; none of 50 matched no-kiv controls did (`run_25c350cdc236`, `run_38cad8758645`). New replications should report the full response distribution and tail count.
2. In the same setup, the control-adjusted sum of gauge losses at stations 77–79 and 81–83 was 0.025 ± 0.057 sarn. This does not support near-unit transfer into those six adjacent stations. A larger matched study can test whether the confidence interval contracts around zero or reveals partial compensation.
3. The seven-station profile does not establish conservation or literal sarn depletion. Redistribution farther away, or a persistent change in the station-80 gauge response, remains possible. Wider spatial profiles or an independent readout are needed to distinguish these explanations.
4. The sampled neighborhood’s seven-station treatment-control loss was 0.083 ± 0.062 sarn. Future work should measure a wider profile with enough treatment repeats to identify whether rare station-80 drops are balanced by gains elsewhere or represent a net change in the measured sarn field.
