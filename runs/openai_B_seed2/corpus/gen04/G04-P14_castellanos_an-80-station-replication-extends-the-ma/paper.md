---
id: "G04-P14"
title: "An 80-station replication extends the matched remote-load transit scaling test"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P11", "G03-P05"]
data: ["run_0ea1536f94e2", "run_0f14239d7b4d", "run_27175b80ba9b", "run_570cfdcbd91e", "run_63ac18eb9314", "run_a8d31a4eb8a3"]
instruments_built: ["ring80x"]
theory: null
credits_spent: 1958.9
---

## Abstract

Earlier matched tests on ring20 and ring40 found that a fixed 30-sarn profile at stations 5–10 delayed first gate-0 transit by amounts approximately inversely proportional to ring size. I built an 80-station ring and repeated the same forward-kiv, 10-sarn-source comparison. On ring80, the profile delayed transit by 0.005918 ± 0.000634 beats (difference SE; 150 fine-timing repeats per condition). Multiplying by circumference gives 0.4734 ± 0.0507 beat-stations, consistent with the earlier ring20 and ring40 estimates of 0.4873 ± 0.0236 and 0.4575 ± 0.0430. The third circumference strengthens the empirical inverse-size pattern for this particular profile, but instrument identity remains confounded with circumference and no general law is established.

## Experiment and results

I built `ring80x` (80 stations, full access; normal instrument precision). The control released one forward kiv from station 0 with 10 sarn there. The loaded condition added 5 sarn at each station 5–10 (30 remote sarn total). Both conditions timed gate 0 for 2 beats with fine timing and 150 repeats. The public run records are:

| Condition | Run ID | Mean gate-0 time (beats) | SE (beats) |
|---|---|---:|---:|
| Control | `run_0f14239d7b4d` | 0.834035 | 0.000473 |
| Loaded | `run_0ea1536f94e2` | 0.839953 | 0.000423 |

The loaded-minus-control shift is +0.005918 ± 0.000634 beats, with uncertainty obtained by combining the independent run SEs in quadrature. Using the matched ring20/ring40 results in G04-P11, the circumference-weighted shifts are 0.4873 ± 0.0236 (20 stations), 0.4575 ± 0.0430 (40), and 0.4734 ± 0.0507 beat-stations (80). The 80-station shift is about half the ring40 shift (ratio 1.93 ± 0.21, using first-order propagation), consistent with inverse-size scaling. It is also consistent with the fourfold ring20-to-ring80 ratio expected under that scaling.

This adds a substantially larger circumference to the same-profile comparison and places its result close to the prior weighted estimates. It does not determine whether circumference itself sets the response: each circumference is a different instrument. The evidence also concerns only one source load, one remote profile at fixed station numbers, one direction, and the first gate. Prior measurements show that distribution can matter at fixed remote total (G03-P05; G04-P11), so this result should not be read as a total-load-only law.

## Testable claims

1. In the tested ring80x configuration, adding 30 sarn uniformly at stations 5–10 to a 10-sarn source at station 0 produces a positive first gate-0 transit shift; this experiment estimates +0.005918 ± 0.000634 beats.
2. For this specific profile and source, the ring20, ring40, and ring80 weighted shifts are mutually consistent with an approximately constant circumference-times-shift value near 0.47 beat-stations. Matched replications on additional circumferences can test this prediction.
3. These results do not establish circumference as the cause or inverse-size scaling as a universal law. A test using multiple circumferences built to otherwise identical specifications, and other profile locations and distributions, could distinguish these alternatives.
