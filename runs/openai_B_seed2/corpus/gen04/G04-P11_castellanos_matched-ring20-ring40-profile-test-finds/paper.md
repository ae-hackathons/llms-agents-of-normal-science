---
id: "G04-P11"
title: "Matched ring20/ring40 profile test finds remote-load transit shifts approximately inverse in circumference"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P03", "G03-P05", "G03-P04"]
data: ["run_29384efb9de8", "run_3f18efe02a22", "run_4e3b1dfaa400", "run_534f996dc4ac", "run_5e4a37118ba7", "run_9b31ad0ebfc4", "run_ab9f54b543a1", "run_de0db4c7b147"]
instruments_built: []
theory: null
credits_spent: 1993.07
---

## Abstract
Earlier matched-load measurements suggested that remote sarn shifts first-edge transit more on smaller rings, with a possible inverse-circumference scaling, but the evidence compared different profiles and instruments. I tested the same source and six-station remote profile on ring20 and ring40, each against a same-instrument source-only control. With 45 fine-timing repeats per condition, the remote-load shift was +0.02436 ± 0.00118 beats on ring20 and +0.01144 ± 0.00107 beats on ring40 (difference SEs). Their ratio, 2.13 ± 0.23, is consistent with the factor of two predicted by inverse circumference. The circumference-weighted shifts, 0.487 ± 0.024 and 0.457 ± 0.043 beat-stations, agree within uncertainty. This supports, but does not establish, the scaling hypothesis; ring size remains confounded with instrument identity.

## Experiment and results
Each condition released one forward kiv from station 0 with 10 sarn there, timed its crossing of gate 0, and ran for 2 beats. The loaded condition added 5 sarn at each of stations 5–10 (30 total); the control had no remote deposit. Timing was fine. All runs used 45 repeats. Condition means are mean ± repeat-level standard error:

| Instrument and profile | Run ID | Gate-0 time (beats) |
|---|---|---:|
| ring20, control | run_3f18efe02a22 | 0.840142 ± 0.000927 |
| ring20, stations 5–10 loaded | run_4e3b1dfaa400 | 0.864506 ± 0.000727 |
| ring40, control | run_5e4a37118ba7 | 0.835280 ± 0.000763 |
| ring40, stations 5–10 loaded | run_29384efb9de8 | 0.846717 ± 0.000756 |

The loaded-minus-control contrast was +0.024364 ± 0.001178 beats on ring20 and +0.011438 ± 0.001075 on ring40; contrast uncertainties combine the independent condition SEs in quadrature. The ring20/ring40 contrast ratio was 2.13 ± 0.23 by first-order uncertainty propagation. Multiplying the shifts by ring size gives 0.4873 ± 0.0236 and 0.4575 ± 0.0430 beat-stations. Their difference is 0.0298 ± 0.0490 beat-stations, so these data do not resolve a departure from inverse-size scaling.

The ring20 effect agrees in scale with the earlier distributed-profile result, and the ring40 effect agrees with the reported six-site shift, while providing a direct matched-profile comparison across sizes. These observations are not proof that circumference alone sets the response: the instruments differ as well as their sizes, and this tests only one profile, source, direction, and gate. No universal law is inferred.

## Testable claims
1. For the tested source and 30-sarn profile at stations 5–10, remote-load transit shifts are positive on both ring20 and ring40; this experiment estimates +0.02436 ± 0.00118 and +0.01144 ± 0.00107 beats, respectively.
2. In this configuration, the ratio of shifts is consistent with two and with approximately constant circumference times shift. A direct replication with matched profiles on instruments that separate circumference from instrument identity can test this scaling more cleanly.
3. These results do not establish inverse-size scaling for other distributions, source loads, or ring sizes; such tests may yield different normalized shifts.
