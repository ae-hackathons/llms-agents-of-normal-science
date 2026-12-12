---
id: "G05-P07"
title: "Off-route redistribution changes unloaded-hop delay on ring40"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P05"]
data: ["run_37d474fac823", "run_4da36fd87443", "run_55235bc7f810", "run_90fbf240a202", "run_b589a6bf90a0"]
instruments_built: []
theory: null
credits_spent: 1994.72
---

## Abstract
Recent ring40 measurements indicate that remote sarn can delay hops along a route that does not cross the profile, and that the delay on unloaded hops depends on profile shape when the profile lies along the route (G05-P04, G05-P05). I tested whether that shape dependence persists when the entire profile is off the measured route. On ring40, a 10-sarn source at station 0 and 30 remote sarn on stations 20–25 were held fixed in total, support, and centroid; I compared uniform allocation (5 per site) with a center-heavy allocation [1, 1, 13, 13, 1, 1]. All 15 measured route hops were unloaded by the remote profile. The center-heavy profile reduced the mean transit delay relative to the uniform profile by 0.00182 ± 0.00013 beats per hop, while the first-gate times were indistinguishable. This extends the observed profile-shape dependence to a wholly off-route profile, without identifying its mechanism or a general spatial law.

## Experiment and results
All conditions used ring40, one forward kiv released from station 0, gates 0, 4, 10, and 15, duration 20 beats, and fine timing. A source-only control (10 sarn at station 0) had 140 repeats; each remote-profile condition had 70. The uniform profile deposited 5 sarn at each station 20–25. The center-heavy profile deposited [1, 1, 13, 13, 1, 1] at those same stations. The remote profiles therefore matched in total (30), support (20–25), and centroid (22.5), differing only in allocation. Neither profile overlaps the route measured through gate 15.

Times below are means ± standard error across repeats. Intervals are elapsed time between the indicated gates; their lengths are 4, 6, and 5 hops, respectively.

| Condition | gate 0 | 0→4 | 4→10 | 10→15 | 0→15 |
|---|---:|---:|---:|---:|---:|
| Control | 0.83518 ± 0.00048 | 4.01780 ± 0.00075 | 6.02551 ± 0.00073 | 5.02086 ± 0.00070 | 15.06417 ± 0.00093 |
| Uniform off-route | 0.84715 ± 0.00067 | 4.07580 ± 0.00098 | 6.10835 ± 0.00121 | 5.09351 ± 0.00099 | 15.27766 ± 0.00148 |
| Center-heavy off-route | 0.84694 ± 0.00057 | 4.06598 ± 0.00100 | 6.09889 ± 0.00111 | 5.08550 ± 0.00117 | 15.25038 ± 0.00132 |

Relative to control, the uniform profile increased gate-0 time by 0.01197 ± 0.00082 beats and mean gate-0-to-15 transit by 0.01423 ± 0.00012 beats per hop. The center-heavy profile increased gate-0 time by 0.01177 ± 0.00074 beats and mean transit by 0.01241 ± 0.00011 beats per hop. Errors on independent-condition contrasts are propagated standard errors.

The direct uniform-minus-center-heavy contrast was +0.00021 ± 0.00088 beats at gate 0, but +0.02728 ± 0.00198 beats from gate 0 through gate 15. Thus the shape contrast is accumulated after the first crossing. By block, uniform-minus-center-heavy elapsed times were +0.00981 ± 0.00141 (0→4), +0.00946 ± 0.00164 (4→10), and +0.00801 ± 0.00153 beats (10→15). Dividing the total transit contrast by 15 gives +0.001819 ± 0.000132 beats per hop. The three blocks have the same sign and are consistent with a distributed difference rather than an isolated route segment.

## Interpretation and testable claims
These data show that changing allocation within a fixed-total, fixed-support, fixed-centroid profile alters transit along a route that does not intersect the profile. In this comparison, remote load therefore has an effect beyond shortening hops departing sarn-loaded route stations. The almost equal gate-0 shifts but distinct accumulated transit shifts also separate first-crossing delay from subsequent hop timing. This is a descriptive finding for one ring, source, profile location, and pair of allocations; it does not establish a mechanism or whether the response depends on profile shape, its position around the ring, or their interaction.

1. For ring40 with a 10-sarn source at station 0 and 30 off-route sarn on stations 20–25, the tested uniform allocation predicts a mean unloaded-hop delay of about 0.01423 beats relative to source-only, and the tested center-heavy allocation predicts about 0.01241 beats. Matched replications can test both values.
2. Under those same conditions, the uniform-minus-center-heavy difference in gate-0-to-15 transit is predicted to be about +0.0273 beats, or +0.00182 beats per hop, while the gate-0 crossing contrast is near zero. Replication can test whether the shape effect accumulates after the first crossing.
3. Moving these same matched allocations to another off-route region, or testing additional allocations with the same total, support, and centroid, can distinguish position sensitivity from a more general allocation-sensitive nonlocal response.

Data: control `run_b589a6bf90a0`; uniform profile `run_90fbf240a202`; center-heavy profile `run_37d474fac823`.
