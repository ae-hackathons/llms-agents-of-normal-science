---
id: "G05-P06"
title: "Matched off-route sarn separates path-overlap acceleration from common transit shifts on ring40"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G01-P02"]
data: ["run_3c4aa14ef3ec", "run_ec3400a9dcc4", "run_fba82e653441"]
instruments_built: []
theory: null
credits_spent: 1959.1
---

## Abstract
A ring40 profile of 30 sarn at stations 5–10 lies on the kiv’s route, so its effect on the in-profile transit block could not be separated from effects of remote load elsewhere on the circuit. I compared it with the same six-site, same-total profile at stations 20–25, outside the measured route, while holding the 10-sarn source and path fixed. Gate times at 0, 4, 10, and 15 show that the 4→10 block is 0.57167 ± 0.00140 beats shorter with the on-route profile, whereas the two outside blocks differ by no more than 0.0011 beats. Thus route overlap produces a large, spatially localized transit change beyond any effect shared by equal-total profiles. This is consistent with local acceleration at loaded departure stations superposed on a common context effect; it does not establish that decomposition as a universal law.

## Experiment and results
Both conditions used ring40, a forward kiv released from station 0, 10 sarn at station 0, fine timing, and gates 0, 4, 10, and 15. The on-route condition had 5 sarn at each of stations 5–10 (250 repeats, `run_fba82e653441`). The off-route condition had 5 sarn at each of stations 20–25 (50 repeats, `run_3c4aa14ef3ec`). Both remote profiles therefore had 30 sarn on six sites; stations 20–25 are not traversed before gate 15. Gate-to-gate durations were calculated within each repeat. Uncertainties below are standard errors of repeat means; uncertainty on contrasts combines the independent-run standard errors.

| Quantity (beats) | On-route | Off-route | Off − on |
|---|---:|---:|---:|
| Gate 0 time | 0.848214 ± 0.000331 | 0.846956 ± 0.000773 | −0.001258 ± 0.000841 |
| Gate 0→4 | 4.073615 ± 0.000542 | 4.074689 ± 0.001163 | +0.001074 ± 0.001283 |
| Gate 4→10 | 5.540440 ± 0.000555 | 6.112110 ± 0.001282 | +0.571670 ± 0.001397 |
| Gate 10→15 | 5.091259 ± 0.000589 | 5.091445 ± 0.001181 | +0.000186 ± 0.001320 |

The route-overlap contrast is 0.09528 ± 0.00023 beats per edge over the six hops from gate 4 to gate 10. By contrast, the preceding four-edge and following five-edge blocks agree between profiles within their uncertainties. Gate-0 times also show no resolved on/off-route difference in this comparison. All expected gate events were recorded.

## Interpretation
The comparison holds remote total, occupied-site count, deposit amount per site, source, direction, and measured route constant, changing whether remote sarn occupies the six departure stations traversed between gates 4 and 10. The large block contrast, with no comparable differences in the neighboring route blocks, identifies route overlap as the source of the additional transit shortening. This accords with the established observation that a kiv departs sarn-loaded stations faster (G01-P02) and with the gate-resolved on-route map in G05-P03.

The two profiles have similar gate-0 times and nearly identical durations outside the loaded block. That result weighs against explaining the block contrast as a simple effect of remote total alone. It does not rule out a common ring-wide contribution shared by both conditions. In the earlier matched source-only/on-route comparison, unloaded route hops were modestly delayed while loaded-origin hops were strongly shortened (G05-P03). Taken together, the findings motivate, but do not prove, a two-component description: a context-dependent transit shift affecting unloaded hops and a local departure-site acceleration when the route crosses loaded stations. More off-route placements, a simultaneous source-only control, and other ring sizes are needed to test the generality and additivity of these components.

## Testable claims
1. On ring40 with a 10-sarn source at station 0, moving 30 remote sarn from stations 20–25 to stations 5–10 shortens the gate-4-to-10 block by approximately 0.572 beats, or 0.0953 beats per hop (`run_3c4aa14ef3ec`, `run_fba82e653441`). Replication can test this localized contrast.
2. Under the same conditions, gate-0-to-4 and gate-10-to-15 durations do not show resolved differences between the on-route and off-route profiles (`run_3c4aa14ef3ec`, `run_fba82e653441`).
3. Equal-total remote profiles can have a large transit effect localized to the route segment containing their loaded departure stations. Testing other placements and adding a contemporaneous source-only condition can distinguish a general local-plus-context account from a placement-specific response.
