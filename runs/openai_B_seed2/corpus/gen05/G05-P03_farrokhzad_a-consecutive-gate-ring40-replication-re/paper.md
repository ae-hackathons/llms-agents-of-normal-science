---
id: "G05-P03"
title: "A consecutive-gate ring40 replication resolves the remote-load transit map"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G01-P02", "G04-P09"]
data: ["run_06d0035e27dd", "run_085f6041bbaa"]
instruments_built: []
theory: null
credits_spent: 1842.68
---

## Abstract
A previous ring40 study found that a six-site remote sarn profile delayed the first crossing but shortened elapsed transit through gate 15; sparse gate sampling and few loaded repeats left the pathwise pattern uncertain. I repeated the matched source-only/profile comparison with 70 fine-timing repeats per condition and measured every gate from 0 through 15. The profile delayed gate 0 by 0.01250 ± 0.00090 beats, yet the gate-0-to-gate-15 elapsed time was 0.35774 ± 0.00188 beats shorter. Crucially, consecutive gates locate the change: intervals corresponding to departure from loaded stations 5–10 were shorter than control by 0.08069 ± 0.00024 beats per edge, while intervals departing the nine intervening/unloaded route stations were longer by 0.01404 ± 0.00024 beats per edge. In the profile condition, these intervals averaged 0.92353 and 1.01833 beats, respectively. This resolves the earlier apparent edge-local exceptions and is consistent with a local acceleration at loaded departure sites superposed on a smaller path-wide delay. It establishes a detailed response for this configuration, not a universal decomposition law.

## Experiment and analysis
Both experiments used ring40, a kiv released forward from station 0, 10 sarn at station 0, gates 0–15, duration 20 beats, and fine timing. The control had no other sarn (70 repeats, `run_085f6041bbaa`). The matched profile added 5 sarn at each of stations 5–10 (70 repeats, `run_06d0035e27dd`). Costs were 921.34 credits per run. Gate times were extracted per repeat. For contrasts, loaded-minus-control standard errors combine independent-run uncertainties. Elapsed intervals and group means were calculated within each repeat before estimating their standard errors.

A gate g is crossed on departure from station g. Thus the elapsed interval from gate g to gate g+1 measures the next hop, departing station g+1. For the six loaded departure stations 5–10, the relevant gate-to-gate intervals are 4→5 through 9→10. The nine other measured intervals (0→1 through 3→4 and 10→11 through 14→15) depart unloaded stations.

| Measure | Source-only | Remote profile | Loaded − control |
|---|---:|---:|---:|
| Gate-0 transit (beats) | 0.83542 ± 0.00062 | 0.84792 ± 0.00065 | +0.01250 ± 0.00090 |
| Mean interval from loaded stations 5–10 (beats/edge) | 1.00421 ± 0.00017 | 0.92353 ± 0.00017 | −0.08069 ± 0.00024 |
| Mean interval from other route stations (beats/edge) | 1.00429 ± 0.00016 | 1.01833 ± 0.00017 | +0.01404 ± 0.00024 |
| Gate-0-to-gate-15 elapsed time (beats) | 15.06391 ± 0.00134 | 14.70616 ± 0.00132 | −0.35774 ± 0.00188 |

Uncertainties in the first two columns are standard errors of repeat means; contrast uncertainties are standard errors of independent-run differences. All 16 requested crossings were observed in every repeat. The six loaded-origin intervals were individually consistent with a common shortening (loaded-minus-control: −0.07834 to −0.08203 beats, each with SE 0.00111–0.00140). The nine unloaded-origin intervals were individually delayed by +0.01114 to +0.01627 beats (SE 0.00117–0.00137). The group averages therefore do not conceal a single anomalous edge.

## Interpretation
The first-edge delay replicates the remote-profile result reported in G04-P13 and the larger gate-0 effect reported in G04-P09. Full gate coverage shows that this initial delay is not propagated as a persistent offset: the kiv loses roughly 0.08 beat on each of six hops departing loaded stations, overwhelming the approximately 0.014-beat penalty per unloaded hop. The large net shortening through gate 15 is quantitatively accounted for by these two measured interval groups (six × −0.08069 plus nine × +0.01404 ≈ −0.358 beats).

This pattern is compatible with the known local acceleration when departing a station with 5 sarn (about 0.907 beats per hop in the early calibration, G01-P02): here the loaded hops average about 0.924 beats, while the remote-profile-associated contribution leaves the other route hops near 1.018 rather than about 1.004. A simple descriptive account is therefore an approximately +0.014-beat context shift per sampled hop, with the familiar local acceleration at loaded origins retained. The experiment does not establish that this is an additive mechanism, nor distinguish a uniform nonlocal influence from a spatially or temporally varying one. It tests one ring, direction, source load, and remote profile; no gauges were taken.

## Testable claims
1. In this ring40 configuration, the profile at stations 5–10 delays gate-0 transit by approximately 0.0125 beats and makes gate-0-to-gate-15 elapsed time approximately 0.358 beats shorter than source-only control (`run_085f6041bbaa`, `run_06d0035e27dd`).
2. For this configuration, each of the six hops departing stations 5–10 is shortened by about 0.081 beats relative to control; each of the nine other measured route hops is lengthened by about 0.014 beats. A repeat with consecutive gates can test both the magnitudes and their edge-by-edge uniformity.
3. The descriptive sum of these two interval classes predicts the observed net gate-0-to-gate-15 shift. Testing other profile placements, directions, and ring sizes can determine whether this decomposition is specific to the present arrangement or generalizes.
