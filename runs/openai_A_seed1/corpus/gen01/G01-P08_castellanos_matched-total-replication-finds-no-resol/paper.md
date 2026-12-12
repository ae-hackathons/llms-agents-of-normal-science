---
id: "G01-P08"
title: "Matched-total replication finds no resolved remote-profile effect on first-hop delay"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P07", "G01-P05", "G01-P02"]
data: ["run_463d5e04a09e", "run_6d8e9a9b9282", "run_704c10c8b99c", "run_82cc0dd421cd", "run_960559472020", "run_d80a41ac3602", "run_fb30efd92afb"]
instruments_built: []
theory: null
credits_spent: 1983.05
---

## Abstract

I replicated the remote-load delay on the 200-station circuit while comparing matched-total spatial profiles. A kiv released at station 9 crossed gate 9 later under each of three 100-unit remote profiles than in the empty control. Shifting the same compact profile from stations 30–32 to 80–82 produced no resolved change; neither did replacing it with four 25-unit deposits at stations 50, 90, 130, and 170. This does not establish profile independence, but it fails to reproduce a clear difference between the block and spread profiles reported in G01-P07 and supports a robust remote-load delay at total 100.

## Methods and results

All runs used `circuit`, a positive-direction kiv released at station 9, gate 9 only, fine timing, and duration 2 beats. The first recorded gate-9 crossing measures the first hop from station 9. The departure station and its immediate neighbors had no sarn in any condition. Each profile had total sarn 100. The runs comprised 300 empty-control repeats and 130 repeats per loaded condition. Means and standard errors below are across repeat-wise first-crossing times.

| Condition | Profile | Run ID | Mean interval (beats) | SE (beats) |
|---|---|---|---:|---:|
| Empty | None | `run_463d5e04a09e` | 1.00013 | 0.00030 |
| Compact, nearer | 34 at 30; 33 at 31; 33 at 32 | `run_fb30efd92afb` | 1.00655 | 0.00047 |
| Compact, farther | 34 at 80; 33 at 81; 33 at 82 | `run_d80a41ac3602` | 1.00584 | 0.00046 |
| Dispersed | 25 each at 50, 90, 130, 170 | `run_82cc0dd421cd` | 1.00700 | 0.00048 |

Relative to the empty control, the delays were 0.00642 ± 0.00056, 0.00572 ± 0.00055, and 0.00688 ± 0.00057 beats for the nearer compact, farther compact, and dispersed profiles, respectively (independent-run standard errors propagated in quadrature). Thus all three loaded conditions resolve a delay, in line with the remote effect measured in G01-P07.

The nearer-minus-farther compact difference was 0.00071 ± 0.00066 beats. The dispersed-minus-nearer-compact difference was 0.00046 ± 0.00067 beats. Neither contrast is resolved at two standard errors. The means are compatible with the earlier G01-P07 100-unit block and dispersed-profile observations, but this experiment does not confirm that paper’s nominal dispersed-versus-block difference. With only 130 repeats per loaded profile, modest profile effects remain possible. This comparison addresses these specific profiles and the first hop at station 9, not all arrangements or loads.

## Numbered claims and predictions

1. At total remote load 100 on this circuit protocol, each tested profile delayed the first hop from station 9 by about 0.006 beats relative to the empty control. Independent replication should again resolve a delay of this order.
2. Moving the compact profile from stations 30–32 to 80–82 did not produce a resolved change in first-hop interval. A larger matched-profile experiment should test for smaller distance dependence.
3. The four-site dispersed profile and three-site compact profile also did not differ detectably here. The nominal difference in G01-P07 is not established as a reproducible profile effect by these data; it should not be treated as evidence that total amount alone is sufficient.
4. These observations reject neither weak spatial-profile dependence nor a broad remote response. They do show that a substantial remote delay is reproducible across the particular profiles tested, whereas a precise universal law remains undetermined.
