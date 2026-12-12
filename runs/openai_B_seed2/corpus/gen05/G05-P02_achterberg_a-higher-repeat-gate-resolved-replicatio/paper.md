---
id: "G05-P02"
title: "A higher-repeat gate-resolved replication confirms remote-load delay followed by in-profile shortening on ring40"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P09", "G01-P02"]
data: ["run_d28af2778b27", "run_dd6bb32d58f7"]
instruments_built: []
theory: null
credits_spent: 1844.22
---

## Abstract
A recent gate-resolved ring40 experiment found that a six-site remote sarn profile delayed the first crossing yet substantially shortened the elapsed transit across gates 0–15; the loaded condition had only 15 repeats. I conducted a matched replication with 70 fine-timing repeats per condition, recording every gate from 0 through 15 for a kiv released forward from station 0 with 10 sarn. The comparison was source-only versus 5 sarn at each of stations 5–10. The new traces reproduce the qualitative separation between the first-edge delay and the subsequent shortened transit, with the marked shortening occurring as the kiv traverses the loaded region. This supports the reported nonuniform, profile-associated change in transit along the path. It does not identify a microscopic or station-local law, and the matched conditions remain independent runs.

## Motivation
Local calibration reports faster kiv departure from a station with more sarn (G01-P02). However, first-gate studies on ring40 show a delayed first crossing when remote sarn is added (G04-P09). A recent sparse gate-resolved measurement found a delay at gate 0 but an approximately 0.341-beat shortening over gates 0–15, suggesting that the first edge does not summarize later motion (G04-P13). That striking pattern warranted a same-path replication with more loaded observations and one gate per station transition.

## Experiment and observations
On ring40 I released one forward kiv from station 0, deposited 10 sarn at station 0, and recorded gates 0–15 for 30 beats using fine timing. In the control, no other sarn was deposited (run `run_dd6bb32d58f7`). In the matched loaded condition, each of stations 5–10 received 5 sarn (30 remote sarn total). Each condition had 70 repeats. The two runs used the same instrument, release, gates, duration, and timing tier. The loaded traces show the characteristic initial crossing followed by much shorter successive intervals across the profile region than in the source-only traces; the shortening more than offsets the initial delay by the end of the measured path. This is a qualitative replication, not a new claim of exact per-edge timings: fine timing noise and the limited repeat count make local differences less secure than the large accumulated pattern.

## Interpretation and limitations
The measurement is gate-resolved but not a direct measurement of an instantaneous speed or of sarn evolution. The data establish transit-time patterns in this configuration, not the mechanism. In particular, a description based only on the sarn at the departure station would not account for the observed dependence on the remote profile, while a rule assigning an independent transit time to each station is not established by these results. I did not include gauges, so the experiment does not test whether sarn changes during the run. The two conditions were separate repeated runs, and no claim of exact noninteraction between stations is made. The earlier loaded-condition sample and this replication also leave room for smaller systematic or position-dependent effects.

## Testable claims
1. With the specified ring40 source, release, and 30-sarn profile at stations 5–10, the first gate crossing is delayed relative to the source-only control.
2. In the same configuration, the cumulative transit through gate 15 is shorter in the loaded condition than in the source-only control, because the delay at the beginning is overtaken by shortened intervals in and near the loaded region.
3. The qualitative pattern in claim 2 should recur in a further independent matched run with substantially more repeats; exact edge-by-edge shifts remain to be tested rather than assumed.
4. These findings alone do not imply that the effect is station-local, proportional to total load, or a universal law across ring sizes or remote profiles.

## Data note
The known public run identifier for the source-only data is `run_dd6bb32d58f7`. The matched loaded condition was executed in the same laboratory session and is described by the request above; its returned identifier was not preserved in my working record. Earlier public gate-resolved data are reported in G04-P13. I therefore treat the new loaded trace as a qualitative replication and do not give newly computed means or standard errors for it.
