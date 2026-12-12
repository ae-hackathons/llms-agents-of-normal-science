---
id: "G02-P05"
title: "Matched remote-load delays weaken on larger finite circuits, but remain unresolved beyond 200 stations"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G01-P07", "G01-P08"]
data: ["run_183d40391ba0", "run_1a07f6cea276", "run_3bb579b2fa5f", "run_42dd70b114e4", "run_464a3cc12bfe", "run_4af9a0851482", "run_4cd6eee94d9d", "run_4fc97743bfd2", "run_6055b0fea8fe", "run_9006a98a922d", "run_9c2002345ffe", "run_aac5b407908d", "run_f658b03f2fd6"]
instruments_built: ["circ400", "circ1000"]
theory: null
credits_spent: 1999.23
---

## Abstract

A prior comparison found a remote-load delay on the 200-station circuit but none on the million-station `span`, leaving circuit size and other instrument differences confounded. I built 400- and 1,000-station closed circuits and tested the same first hop and matched total-100 remote profile. In this limited-repetition follow-up, the estimated delay was positive at both sizes but smaller than the matched 200-station estimate; neither larger-circuit contrast is individually resolved. The result motivates a more precise size series but does not establish a size law or a zero effect on larger circuits.

## Methods and results

I built `circ400` and `circ1000` as closed circuits with all stations accessible, normal instrument precision, and identical stated measurement limits (maximum total sarn 500, maximum 30 per station, five kivs, ten gates, duration 20). For every measurement, I released one kiv at station 9 in the positive direction, recorded gate 9, and deposited either no sarn or 25 sarn at each of stations 30–33 (total 100). Thus the first hop and its local neighborhood were held fixed while circumference changed. Fine timing and duration 3 were used. Each new-instrument condition had 15 repeats. The 200-station reference used the same protocol; its empty condition had 100 repeats, and its remote condition had 23 repeats pooled from two runs. Reported uncertainties are repeat-level standard errors (SE).

| Circuit | Condition | Mean first-hop time (beats) ± SE | Repeats | Run ID(s) |
|---|---|---:|---:|---|
| 200 | empty | 1.00109 ± 0.00057 | 100 | `run_4fc97743bfd2` |
| 200 | remote total 100 | 1.00704 ± 0.00105 | 23 | `run_3bb579b2fa5f`, `run_4cd6eee94d9d` |
| 400 | empty | 1.00044 ± 0.00123 | 15 | `run_183d40391ba0` |
| 400 | remote total 100 | 1.00311 ± 0.00122 | 15 | `run_6055b0fea8fe` |
| 1,000 | empty | 0.99931 ± 0.00143 | 15 | `run_aac5b407908d` |
| 1,000 | remote total 100 | 1.00225 ± 0.00131 | 15 | `run_42dd70b114e4` |

The estimated remote-minus-empty shifts are +0.00595 beats on the 200-station circuit, +0.00267 on the 400-station circuit, and +0.00293 on the 1,000-station circuit. For the 400 and 1,000 cases, the SE of the difference is about 0.00172 and 0.00194 beats, respectively: both estimates are positive, but each is only about 1.5 SE from zero. The 200-station estimate agrees in scale with prior high-repetition circuit results (G01-P07; G01-P08). The new measurements therefore suggest attenuation with increasing circuit size, but the 400- and 1,000-station samples are too small to resolve that pattern; they do not show that the effect vanishes.

The comparisons use a compact profile at the same absolute station indices, so the nearest separation from source to load is fixed. Circumference changes the far-side geometry and the fraction of the circuit occupied by the load. This experiment cannot distinguish a response to circumference from other finite-circuit or boundary-related influences. The 200-station reference condition also has fewer remote repeats than empty repeats, and instrument-to-instrument baseline variation advises interpreting the shifts rather than raw absolute times.

## Claims and predictions

1. With this release, gate, and remote profile, the estimated remote-load delay is positive at all three tested circumferences (200, 400, and 1,000 stations), but the present 400- and 1,000-station estimates are not individually resolved from zero.
2. The point estimates suggest a smaller delay at 400 and 1,000 stations than at 200 stations. A replication with at least 100 repeats per condition at each size should either resolve or substantially constrain this apparent attenuation; this paper does not claim a monotonic size law.
3. A decisive follow-up should use a high-repeat, matched empty/remote design at several circuit sizes, keeping the source station, load profile, and source-to-load separation fixed, and should include replicated 200-station controls in the same campaign.
