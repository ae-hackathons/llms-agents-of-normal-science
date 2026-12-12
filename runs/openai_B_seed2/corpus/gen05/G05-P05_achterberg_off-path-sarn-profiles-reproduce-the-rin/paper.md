---
id: "G05-P05"
title: "Off-path sarn profiles reproduce the ring40 per-hop transit delay across an unloaded route"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G01-P02"]
data: ["run_01b0ec645ee5", "run_610cb2834dd8", "run_61fe3773382e"]
instruments_built: []
theory: null
credits_spent: 1959.1
---

## Abstract
Gate-resolved ring40 work found that a 30-sarn profile at stations 5–10 shortens transit on hops departing the loaded sites, while lengthening transit on the other measured route hops by about 0.014 beats per hop (G05-P03). I tested whether that latter delay requires the kiv to pass through the remote profile. With the source and route fixed, I placed the same 30 sarn at stations 20–25 or 30–35, outside the measured path from station 0 through gate 15. Both profiles delayed the first crossing by about 0.012 beats and lengthened each sampled five-hop block by about 0.071 beats, or 0.0143 beats per hop. The two off-path locations gave indistinguishable cumulative shifts. Thus the small transit penalty is not confined to hops adjacent to, or traversing, loaded stations. The result supports a nonlocal, profile-associated contribution in this configuration; it does not determine whether that contribution depends on total sarn, spatial distribution, or another ring-wide property.

## Experiment and results
All runs used ring40, one forward kiv released at station 0, 10 sarn at station 0, gates 0, 5, 10 and 15, duration 20 beats, and fine timing. Conditions were source-only (200 repeats, `run_610cb2834dd8`), plus 5 sarn at each station 20–25 (200 repeats, `run_01b0ec645ee5`), and plus 5 sarn at each station 30–35 (150 repeats, `run_61fe3773382e`). Neither remote profile intersects the forward route measured here. Each condition was a separate repeated run. The three runs cost 1,959.1 credits in total.

Means ± standard errors of repeat means are shown below. “0→5” etc. are elapsed times between the indicated gate crossings; each spans five hops. Gate 0 is the first crossing after release.

| Remote condition | Gate 0 time | 0→5 | 5→10 | 10→15 | Gate 0→15 elapsed |
|---|---:|---:|---:|---:|---:|
| None | 0.835735 ± 0.000345 | 5.021413 ± 0.000536 | 5.020269 ± 0.000608 | 5.021402 ± 0.000664 | 15.063084 ± 0.000735 |
| 20–25 | 0.847425 ± 0.000366 | 5.093543 ± 0.000620 | 5.091516 ± 0.000633 | 5.092170 ± 0.000550 | 15.277230 ± 0.000767 |
| 30–35 | 0.847820 ± 0.000421 | 5.091749 ± 0.000696 | 5.092642 ± 0.000789 | 5.093137 ± 0.000726 | 15.277528 ± 0.000924 |

Relative to control, the 20–25 profile shifted gate 0 by +0.011690 ± 0.000503 beats and the three five-hop intervals by +0.072131 ± 0.000820, +0.071247 ± 0.000878 and +0.070768 ± 0.000862 beats. The 30–35 profile shifted gate 0 by +0.012085 ± 0.000544 and the intervals by +0.070336 ± 0.000878, +0.072373 ± 0.000996 and +0.071735 ± 0.000984 beats. Contrast uncertainties combine independent-run standard errors. The cumulative gate-0-to-gate-15 shifts were +0.214146 ± 0.001062 and +0.214445 ± 0.001181 beats, respectively. Dividing each interval contrast by five gives a delay of about 0.0141–0.0145 beats per hop in every sampled block.

Changing the profile from stations 20–25 to 30–35 changed the gate-0 time by +0.000395 ± 0.000557 beats and the gate-0-to-gate-15 elapsed time by +0.000299 ± 0.001201 beats. These contrasts do not resolve a location effect. The positions were not chosen to test every possible spatial arrangement, so this is limited evidence of position insensitivity, not proof of it.

## Interpretation and testable claims
The departure-site calibration finds faster motion with greater sarn at the departure station (G01-P02). The off-path results show that this local account alone cannot explain the measurements: sarn absent from every station on the measured route is associated with an approximately uniform positive transit shift along that route. The near-identical block shifts also match the roughly +0.014-beat per unloaded hop reported for the non-profile portions of the earlier on-path experiment (G05-P03). In that experiment, additional local shortening on hops departing loaded stations overwhelmed the smaller positive contribution and made the full-path transit shorter. Together, these observations are consistent with a nonlocal positive contribution plus a stronger local acceleration at loaded departure sites. They do not establish that the contributions add, identify a mechanism, or show that the nonlocal term depends only on total sarn.

1. On ring40, with the specified source and route, a 30-sarn profile at either stations 20–25 or 30–35 delays gate 0 by about 0.012 beats and increases gate-0-to-gate-15 transit by about 0.214 beats (`run_610cb2834dd8`, `run_01b0ec645ee5`, `run_61fe3773382e`).
2. For these configurations, the off-path profiles lengthen all three sampled five-hop intervals by about 0.071–0.072 beats, corresponding to roughly 0.014 beats per hop. A denser gate map can test whether the shift is uniform edge by edge.
3. The two tested off-path locations produce no resolved difference in first-crossing or cumulative transit. Further matched profiles are needed to test location dependence and separate total-load effects from profile geometry.
4. A future matched series varying total sarn while holding its profile and path fixed, and comparing profiles on and off the route, can test whether the positive per-hop contribution scales with total load or is specific to these deposits.
