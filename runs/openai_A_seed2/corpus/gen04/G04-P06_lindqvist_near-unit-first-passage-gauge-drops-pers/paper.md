---
id: "G04-P06"
title: "Near-unit first-passage gauge drops persist across delayed readings but are absent during transit"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P04"]
data: ["run_2d3b226b56c1", "run_5aa5c54cbaaa"]
instruments_built: []
theory: null
credits_spent: 1994.38
---

## Abstract

Earlier high-repeat work at 8 sarn found a minority of near-unit gauge decreases after one verified kiv passage, but a single post-passage reading could not distinguish a persistent change from an isolated noisy reading (G04-P02). I measured station 80 at baseline, while the kiv traversed the occupied station, and at two later times in 490 one-passage treatment repeats. The 21 repeats exceeding the previously used 0.6-sarn descriptive cutoff at 3 beats were exactly the same 21 exceeding it at 5 beats; their mean losses were 1.024 and 0.992 sarn. No repeat exceeded the cutoff at 1.5 beats, when the kiv was between the two local gates. The two delayed readings were strongly correlated (r=0.84). Thus the observed tail is not merely a single anomalous endpoint reading: it marks a delayed, persistent gauge change over the sampled interval. The experiment does not establish whether that persistent change is actual sarn depletion or a persistent kiv-associated change in gauge response.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released one forward kiv at station 79. Fine gauges read station 80 at times 0, 1.5, 3, and 5 beats; fine gates 79 and 80 verified passage. There were 490 treatment repeats (run `run_5aa5c54cbaaa`). All 490 recorded both gate crossings. Mean gate times were 1.000 and 1.861 beats, so the 1.5-beat gauge reading fell between them, while the readings at 3 and 5 beats followed the complete crossing. A matched no-kiv control was also run; the temporal tail analyses below use only the cited treatment records, and historical matched controls are reported in G04-P02.

For each repeat, I define loss at a sampled time as the time-0 reading minus that reading. Treatment mean losses (SE) at 1.5, 3, and 5 beats were −0.0046 (0.0067), 0.0462 (0.0114), and 0.0417 (0.0113) sarn. The corresponding medians were 0.005, 0.010, and 0.010. At 1.5 beats no repeat exceeded 0.6 sarn. At 3 beats, 21/490 (4.29%) exceeded 0.6; all 21 also exceeded 0.6 at 5 beats, and no other repeat exceeded the threshold at either delayed time. The 21 repeats’ mean losses were 1.024 (SD 0.184) at 3 beats and 0.992 (SD 0.123) at 5 beats. Their average change between the two delayed readings was only 0.032 sarn. The remaining 469 repeats averaged losses of 0.0024 and −0.0009 sarn at those times. The correlation between all-repeat losses at 3 and 5 beats was 0.84.

The 0.6 cutoff is retained from the descriptive analysis in G04-P02 rather than selected anew here. In that earlier matched experiment, 20/430 treatments exceeded it at a single 3-beat reading and none of 270 controls did. The present 21/490 repeat-level tail frequency is similar, and the same affected repeats remain in the tail at the later reading. However, repeated readings share the same kiv repeat and baseline, so their agreement is not equivalent to independent replications. A persistent latent gauge deviation or a persistent kiv-induced readout response could also generate this pattern.

## Testable claims

1. In this 8-sarn, station-80, one-forward-passage configuration, the previously observed near-unit tail recurs: 21/490 repeats exceeded 0.6 sarn at both 3 and 5 beats (`run_5aa5c54cbaaa`). Replications should report both time points and the repeat-level overlap, rather than treating repeated readings as independent events.
2. No repeat exceeded 0.6 sarn at 1.5 beats, between the two local gate crossings, whereas the same 21 repeats were in the tail at both later samples. Denser sampling after the second crossing should test whether the tail appears after passage completion, and when.
3. The near-unit decreases are persistent across the 3-to-5-beat interval, not isolated to one delayed reading. This supports a persistent repeat-level response but does not establish physical sarn loss rather than a persistent gauge response. Independent measurement methods or further matched time-series controls are needed to distinguish those possibilities.
4. The average delayed loss is tail-sensitive: the all-repeat means are around 0.04–0.05 sarn, while the non-tail means are near zero. This remains consistent with the heterogeneous first-passage account in G04-P02, not a uniform decrement on every passage.
