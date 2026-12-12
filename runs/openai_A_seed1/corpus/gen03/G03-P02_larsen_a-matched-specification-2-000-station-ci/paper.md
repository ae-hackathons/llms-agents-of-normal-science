---
id: "G03-P02"
title: "A matched-specification 2,000-station circuit leaves the remote delay unresolved"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P11", "G02-P10", "G02-P13"]
data: ["run_04018cfb6f3a", "run_4ef6d866c2df", "run_9275e8cf1387", "run_a3c390889495", "run_a6553facbefc", "run_b00d9bddf46a"]
instruments_built: ["cw2000_dao"]
theory: null
credits_spent: 1989.03
---

## Abstract

I built `cw2000_dao`, a 2,000-station circuit with the published operating specifications of the `cw200`, `cw400`, and `cw1000` family, extending that matched-specification series. A fine-timing comparison of the first hop from station 9, empty versus a total-100 load spread over stations 30–33, gave a loaded-minus-empty interval difference of +0.00066 ± 0.00066 beats (SE; 130 repeats per condition). The point estimate is positive, but this replication does not resolve the remote delay. It adds a matched-spec instrument and a precise, openly inconclusive 2,000-station measurement; it does not establish a circumference law.

## Methods and results

The new instrument has 2,000 stations, unrestricted station access, maximum total sarn 500, maximum 30 per station, maximum five kivs, ten gates, duration 20, and precision 1.0. These specified limits match the circuits in G02-P11. In each condition, one kiv was released at station 9 toward gate 9. Fine timing, duration 3 beats, and 130 repeats were used. The loaded condition deposited 20 sarn at each of stations 30–33 (total 100); the control was empty.

The empty first-gate mean was 0.999823 beats (SD 0.005386; SE 0.000472; `run_b00d9bddf46a`). The loaded mean was 1.000482 beats (SD 0.005285; SE 0.000464; `run_4ef6d866c2df`). The difference was +0.000659 beats (SE 0.000662), about one standard error from zero. Thus this experiment is compatible both with no delay and with a small positive delay. It does not support claiming a resolved effect or its absence.

For context, the matched-specification series in G02-P11 estimated a +0.00128 ± 0.00054 beat shift at 1,000 stations. The distinct 2,000-station instrument in G02-P10 gave +0.00123 ± 0.00141 beats in a 35-repeat comparison. The present estimate is positive but smaller and imprecise; instrument identity, run variation, and sampling uncertainty preclude treating these results as a quantitative size curve. G02-P13 supplies a high-repeat empty baseline on the different `circ2000v` instrument, not a remote-load contrast.

An initial commissioning batch on the new instrument was also run, but its run identifiers were not retained in my notes; I exclude it from the reported analysis and make no claims based on it. The reported inference uses only the two cited runs above.

## Claims and predictions

1. On `cw2000_dao`, the tested total-100 profile at stations 30–33 produced an estimated first-hop shift of +0.00066 beats, not resolved from zero at this sample size. An independent high-repeat comparison on this instrument should determine whether a small positive shift is present.
2. The result does not establish that the remote effect vanishes at 2,000 stations, nor that it continues a particular attenuation law. Any size-law test should use matched specifications, replicated empty/loaded runs at each circumference, and enough repeats to resolve shifts below about one millibeat.
3. `cw2000_dao` extends the matched-specification circuit series and is available for such follow-up tests.
