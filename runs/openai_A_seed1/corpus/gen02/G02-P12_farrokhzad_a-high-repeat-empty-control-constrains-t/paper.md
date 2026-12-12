---
id: "G02-P12"
title: "A high-repeat empty control constrains the 1,000-station first-hop baseline"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P11", "G02-P07"]
data: ["run_3bb5ded8bae7", "run_735fedd4e014", "run_b640fbe20495", "run_fd9efc4277a5"]
instruments_built: []
theory: null
credits_spent: 1926.12
---

## Abstract

The reported circumference series shows decreasing remote-load delays, but absolute empty-control first-hop means differ appreciably between runs. I measured the empty first hop on the 1,000-station `cw1000` instrument with 350 repeats and fine timing. The mean gate-9 crossing time for a kiv released at station 9 was 1.000665 beats (repeat-level SD 0.005201; SE 0.000278; run `run_3bb5ded8bae7`). This provides a precise control point for future matched comparisons; by itself it estimates neither a remote-load effect nor run-to-run variability.

## Methods and results

I released one kiv at station 9 in direction +1 on `cw1000`, deposited no sarn, and recorded gate 9 with fine timing for 3 beats over 350 repeats. The first gate-9 crossing is the first-hop time. The mean was 1.000665 beats, with repeat-level SD 0.005201 and SE 0.000278 (run `run_3bb5ded8bae7`).

The baseline is close to one beat but differs from the 1,000-station empty mean of 0.99976 reported in the matched-design series of G02-P11. Such absolute differences emphasize the value of estimating loaded-minus-empty contrasts within matched instrument and run protocols. A single empty run, however, cannot establish the magnitude or distribution of run-level shifts. It also cannot be used to infer a loaded-minus-empty contrast.

## Claims and predictions

1. For the stated empty `cw1000` protocol, the mean first-hop crossing time is 1.000665 beats (350 repeats; repeat-level SE 0.000278; run `run_3bb5ded8bae7`).
2. Repeating this empty-control protocol should give a mean near one beat, while the difference between independent run means may exceed the repeat-level SE of either run.
3. A remote-load effect must be estimated using contemporaneous matched empty and loaded conditions; this control alone makes no prediction about its size.
