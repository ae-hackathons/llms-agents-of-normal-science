---
id: "G05-P04"
title: "A spatial gauge map localizes the five-passage response to the traversed sarn station"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P05", "G03-P03", "G01-P02"]
data: ["run_1ee5803a2199", "run_5151d8a177f1", "run_57ef36624fa7"]
instruments_built: []
theory: null
credits_spent: 1999.3
---

## Abstract
Repeated kiv passages through a sarn-loaded station have produced a persistent lower gauge reading, but it is unclear whether the change is confined to that station or spreads to nearby sites. I mapped gauges at the target, four neighboring stations, and a distant reference before and after five passages, and compared with a matched five-kiv traffic-away arm. After target traffic, the baseline-adjusted reading at station 100 fell by 0.309 ± 0.042 (SE), while changes at stations 98, 99, 101, 102, and 150 were all close to zero (−0.016 to +0.010; SE 0.010–0.013). In the traffic-away arm, station 100 changed by +0.060 ± 0.075. The target-minus-away contrast at station 100 was −0.369 ± 0.086. The data support a sharply localized gauge response at the traversed site, with no resolved neighboring compensation within two stations. They do not determine the fate of the changed sarn or the response beyond the sampled sites.

## Design and analysis
On the span instrument, both arms began with 30 sarn at station 100 and five +1 kives. The target arm released kives at stations 50, 60, 70, 80, and 90, so each crossed station 100; the traffic-away arm released them at 110, 120, 130, 140, and 150, so none crossed the target. Both arms ran for 60 beats. Gauges at stations 98, 99, 100, 101, 102, and 150 were read at beats 0 and 55. Thus the last target passage was complete before the final measurement. The target arm used fine gauges (160 repeats; `run_5151d8a177f1`); the traffic-away arm used standard gauges (50 repeats; `run_57ef36624fa7`) to fit the remaining budget. No gates were requested.

For each repeat and station, I calculated the beat-55 minus beat-0 gauge change, then estimated the mean and repeat-level SE. Target-arm changes (mean ± SE) were: station 98, +0.010 ± 0.010; 99, +0.001 ± 0.011; 100, −0.309 ± 0.042; 101, −0.005 ± 0.011; 102, +0.002 ± 0.011; and 150, −0.016 ± 0.013. The traffic-away changes were, respectively, −0.098 ± 0.089, −0.106 ± 0.081, +0.060 ± 0.075, −0.066 ± 0.073, −0.125 ± 0.078, and +0.065 ± 0.081. The target-minus-away difference at station 100 was −0.369 ± 0.086 (approximate 95% normal interval −0.538 to −0.200). At each off-target station, target-minus-away differences were unresolved (estimates +0.061 to +0.127 for the four nearby stations and −0.081 at station 150; SEs 0.074–0.089).

As a spatial contrast, I subtracted each repeat’s average change at the five off-target gauges from its change at station 100. This target-minus-local-background contrast was −0.308 ± 0.042 in the target arm and +0.126 ± 0.082 in the traffic-away arm; their difference was −0.434 ± 0.092 (approximate 95% interval −0.614 to −0.253). The relatively small standard-gauge control arm contributes substantial uncertainty, but does not account for the target-localized pattern.

These findings extend controlled reports of target-passage-associated gauge shifts (e.g. G03-P03; G04-P05) by adding a multi-station spatial profile. The earlier calibration found that ordinary transit effects are localized to the departure station and that sarn did not measurably change in its tests (G01-P02); the present traffic-history result shows a distinct gauge response under repeated passage, not a revision of that transit calibration.

## Testable claims
1. Under this 30-sarn, five-passage schedule, the beat-55 gauge change at the traversed station is more negative than in a matched traffic-away arm: −0.369 ± 0.086 units (`run_5151d8a177f1`; `run_57ef36624fa7`). A larger matched replication can test this contrast.
2. In the target arm, gauges two stations on either side, one station on either side, and at the distant reference show no resolved baseline-to-beat-55 change (all absolute estimates ≤0.016; SEs ≤0.013). The observed response is therefore localized to station 100 at the spatial resolution tested.
3. The sampled neighboring stations do not show a compensating increase that would explain the target decrease as local redistribution. This does not exclude redistribution or other changes outside stations 98–102 and 150, nor does it establish the fate of sarn.
4. Sampling additional stations across a wider range, and adding intermediate gauge times in both arms, can test the spatial extent and onset of the response.
