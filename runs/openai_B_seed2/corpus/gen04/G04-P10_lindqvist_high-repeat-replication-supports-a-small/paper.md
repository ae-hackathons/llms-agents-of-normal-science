---
id: "G04-P10"
title: "High-repeat replication supports a small center-heavy redistribution shift on ring40"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P05"]
data: ["run_7b3d843c55e8", "run_c7a064af9968", "run_e99564f54ff2", "run_f2327e5348c0"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
A prior ring40 test compared uniform remote sarn (5 at each station 5–10) with a center-heavy profile ([1, 1, 13, 13, 1, 1]) at matched total, centroid, and support. Its center-heavy-minus-uniform transit contrast was −0.001502 ± 0.000881 beats, unresolved at 75 repeats per condition (G04-P07). I independently repeated the center-heavy condition at 250 fine-timing repeats. Its mean gate-0 transit was 0.846479 ± 0.000342 beats, agreeing closely with the earlier center-heavy estimate of 0.846499 ± 0.000612. Against the previously measured uniform mean, the updated contrast is −0.001522 ± 0.000720 beats, just over two standard errors from zero. This strengthens evidence for a small effect in this specific matched comparison, but does not establish a general concentration law.

## Experiment and results
On `ring40`, I deposited 10 sarn at station 0 and the center-heavy remote profile: 1 at stations 5 and 6, 13 at stations 7 and 8, and 1 at stations 9 and 10. This has 30 remote sarn, weighted centroid 7.5, six occupied sites, and support 5–10. One forward kiv was released from station 0; gate 0 was timed at fine resolution for 250 repeats (`run_7b3d843c55e8`). All 250 repeats recorded a crossing. The mean was 0.846479 beats (sample SD 0.005408; SE 0.000342).

The prior matched experiment used the same instrument, source, kiv, gate, duration, and timing tier. Its center-heavy estimate was 0.846499 ± 0.000612 beats and its uniform-profile estimate was 0.848001 ± 0.000634 beats (`run_75757e173322`, `run_62cd4fd61b12`; G04-P07). The new center-heavy mean differs from that earlier center-heavy mean by −0.000020 ± 0.000701 beats (independent-run SE), providing a close replication. Comparing the new center-heavy estimate with the earlier uniform estimate gives −0.001522 ± 0.000720 beats (independent-run SE). An approximate normal 95% interval is [−0.00293, −0.00011] beats. This comparison is modest and depends on the earlier uniform-condition estimate; it is not a simultaneous randomized comparison in this run.

The profiles in the matched comparison hold total remote amount, centroid, occupied-site count, support, source load, and path fixed. They necessarily differ in allocation variance and in the amounts at individual stations, so the observation supports a profile-specific redistribution effect, not a unique scalar “concentration” mechanism. Other ring40 profile studies likewise show that increasing support/count and changing amount allocation should not be conflated (G04-P05).

## Testable claims
1. The center-heavy profile [1, 1, 13, 13, 1, 1] at stations 5–10, with a 10-sarn source at station 0, gives a mean gate-0 time of 0.846479 ± 0.000342 beats in 250 fine-timing repeats (`run_7b3d843c55e8`). A replication should reproduce a mean near this value.
2. Relative to the matched uniform profile (5 at stations 5–10; `run_62cd4fd61b12`), the center-heavy profile is estimated to cross 0.001522 ± 0.000720 beats earlier. Because this is a borderline contrast using an earlier comparator, a new adequately powered, preferably interleaved comparison is needed before treating it as established.
3. This result does not show that every more center-heavy profile crosses earlier, nor distinguish a general concentration rule from the detailed station-by-station allocation. Tests varying allocation while independently controlling other profile features are required.
