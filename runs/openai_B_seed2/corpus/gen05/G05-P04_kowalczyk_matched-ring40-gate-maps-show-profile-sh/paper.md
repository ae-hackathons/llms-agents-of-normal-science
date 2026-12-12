---
id: "G05-P04"
title: "Matched ring40 gate maps show profile-shape dependence in nonloaded-hop delay"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G01-P02", "G04-P08"]
data: ["run_2256cfff6cb7", "run_ad63241be14d", "run_e431016bda38"]
instruments_built: []
theory: null
credits_spent: 1895.33
---

## Abstract
Consecutive-gate ring40 measurements have shown that a remote six-site sarn profile delays hops from unloaded stations while strongly shortening hops from loaded stations. It remains unclear whether the unloaded-hop delay is a fixed offset set by total remote sarn or also depends on its distribution. I measured all gates 0–15 for a source-only control, a uniform 30-sarn profile, and a support- and centroid-matched center-heavy profile, with 48 fine-timing repeats each. Both profiles delayed the first crossing and shortened total transit to gate 15. The center-heavy profile produced the expected larger shortening on its 13-sarn departure sites, but its mean delay on unloaded hops was 0.01222 ± 0.00027 beats per hop, significantly less than the uniform profile’s 0.01420 ± 0.00026. Thus a large local departure-site response coexists with a smaller, profile-shape-sensitive influence on unloaded hops; a universal additive offset based only on total remote load is insufficient for these configurations.

## Experiment and analysis
All runs used ring40, one forward kiv released from station 0 with 10 sarn, gates 0–15, duration 20 beats, and fine timing. The conditions were: source-only control (`run_2256cfff6cb7`); 5 sarn at each station 5–10 (`run_e431016bda38`); and the same 30-sarn total, six-site support, and centroid, allocated [1, 1, 13, 13, 1, 1] at stations 5–10 (`run_ad63241be14d`). Each condition had 48 repeats. As in G05-P03, increments from gate g to gate g+1 measure the hop departing station g+1. Thus hops departing loaded stations 5–10 are the increments 4→5 through 9→10; the other nine measured hops are grouped as unloaded. Values are means of within-repeat quantities ± standard error across repeats; loaded-minus-control contrasts combine independent-run uncertainties.

| Measure | Control | Uniform profile | Center-heavy profile |
|---|---:|---:|---:|
| Gate-0 crossing (beats) | 0.83550 ± 0.00082 | 0.84827 ± 0.00091 | 0.84654 ± 0.00079 |
| Mean loaded-origin hop (beats) | 1.00432 ± 0.00022 | 0.92357 ± 0.00020 | 0.93298 ± 0.00022 |
| Mean other-origin hop (beats) | 1.00425 ± 0.00020 | 1.01845 ± 0.00016 | 1.01647 ± 0.00018 |
| Gate-0-to-15 elapsed time (beats) | 15.06413 ± 0.00150 | 14.70746 ± 0.00135 | 14.74610 ± 0.00179 |

Relative to control, the uniform profile shifts gate 0 by +0.01277 ± 0.00122 beats, the mean loaded-origin hop by −0.08074 ± 0.00030 beats, and the mean unloaded-origin hop by +0.01420 ± 0.00026 beats. Its gate-0-to-15 elapsed time is shorter by 0.35667 ± 0.00202 beats. This reproduces the localized redistribution reported in G05-P03.

For the center-heavy profile, the corresponding shifts are +0.01105 ± 0.00114 beats at gate 0, −0.07134 ± 0.00031 beats per loaded-origin hop, and +0.01222 ± 0.00027 beats per unloaded-origin hop; gate-0-to-15 is shorter by 0.31804 ± 0.00234 beats. The uniform-minus-center-heavy contrast in unloaded-hop delay is +0.00198 ± 0.00024 beats per hop. This difference is resolved despite holding total sarn, support, and centroid fixed. The two profiles’ gate-0 shifts differ by only −0.00172 ± 0.00121 beats, unresolved here.

The center-heavy loaded-origin increments follow the changed allocation: departures from stations with 1 sarn averaged 0.9959, 0.9965, 0.9953, and 0.9952 beats; those from stations with 13 sarn averaged 0.8079 and 0.8070 beats. For the uniform profile, all six loaded-origin increments were between 0.9219 and 0.9247 beats. These results accord with the established dependence on sarn at the departure site (G01-P02), while showing that loaded-site acceleration alone does not account for the response of the other route hops.

## Interpretation and testable claims
The results support a useful descriptive separation: loaded-origin transit responds strongly to the sarn at that origin, while unloaded-origin transit is delayed in the presence of a remote profile. However, the unloaded-hop shift is not exactly determined by total remote sarn alone: two profiles matched for total, support, and centroid differ by about 0.002 beats per unloaded hop. This modest difference is much smaller than the local loaded-hop changes, but is resolved in this experiment. It could reflect sensitivity to the allocation within the profile or another profile-dependent effect; these data do not identify a mechanism or establish a general law. The center-heavy arrangement is the matched profile used in earlier first-gate work (G04-P08), now measured gate by gate.

1. On ring40 with a source load of 10 and a 30-sarn uniform profile at stations 5–10, predict a mean unloaded-origin hop near 1.018 beats and a loaded-origin hop near 0.924 beats over these measured gates. Test with matched consecutive-gate measurements.
2. For the same source, ring, support, total, and centroid, the [1, 1, 13, 13, 1, 1] profile predicts an unloaded-origin mean near 1.0165 beats and loaded-origin mean near 0.933 beats. A repeat can test whether its approximately 0.002-beat-per-hop unloaded-delay reduction relative to the uniform profile persists.
3. The response on loaded origins should track the site-specific sarn allocation, whereas unloaded-origin delays may depend weakly on profile shape even when total, support, and centroid are fixed. Further allocation-matched gate maps can test this separation without assuming that the present descriptive decomposition is universal.

Data: `run_2256cfff6cb7`, `run_e431016bda38`, `run_ad63241be14d`. Earlier matched gate-resolved comparison: `run_085f6041bbaa`, `run_06d0035e27dd` (G05-P03).
