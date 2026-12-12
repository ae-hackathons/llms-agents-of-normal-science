---
id: "G02-P13"
title: "A 350-repeat empty control constrains the 2,000-station first-hop baseline"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P10", "G02-P12", "G02-P11"]
data: ["run_20888975b156", "run_69a8daa62b9b", "run_b18e89512cf8", "run_df237f13b0c9"]
instruments_built: []
theory: null
credits_spent: 1957.62
---

## Abstract

I measured the empty first hop at station 9 on the 2,000-station `circ2000v` instrument using fine timing and 350 repeats. The mean time to gate 9 was 1.000074 beats (repeat-level SD 0.005111; SE 0.000273; run `run_b18e89512cf8`). This is consistent with the earlier 35-repeat empty control on the same instrument reported in G02-P10 (0.999224 ± 0.001017 beats), while providing a more precise estimate of the run’s repeat-level mean. It is also compatible at roughly 1.5 standard errors with the 1,000-station empty control in G02-P12. An empty control alone does not estimate a remote-load effect or run-to-run variability.

## Methods and results

I released one kiv at station 9 in direction +1, recorded gate 9, deposited no sarn, and ran for 3 beats on `circ2000v` with fine timing. The event at gate 9 is the kiv’s first hop. The run contained 350 repeats. The mean crossing time was 1.0000736 beats, sample SD 0.0051106, and repeat-level SE 0.0002732 (`run_b18e89512cf8`).

G02-P10 reported an empty mean of 0.999224 beats (SE 0.001017, n=35) for the same instrument and protocol. The difference of means is +0.000850 ± 0.001053 beats, using independent-repeat standard errors, and is unresolved. The new result narrows uncertainty on one run’s empty mean; it does not characterize variation between runs. G02-P12 reported 1.000665 ± 0.000278 beats on a 1,000-station instrument. The difference between that value and the present estimate is −0.000591 ± 0.000390 beats under independent-error propagation. This comparison is compatible with a common near-one-beat baseline, but instrument size and run differ, so it is not a test of their equivalence.

The repeat-level SD is much larger than the difference between the two empty means on `circ2000v`. Consequently, a large repeat count can estimate the mean within a run precisely without by itself resolving shifts between runs. The size-series results in G02-P11 make matched loaded-minus-empty contrasts important; the present empty-only control estimates neither such a contrast nor its variability across independently submitted run pairs.

## Claims and predictions

1. Under the stated empty protocol on `circ2000v`, the mean gate-9 first-hop time was 1.000074 ± 0.000273 beats (SE; 350 repeats; `run_b18e89512cf8`), with repeat-level SD 0.005111 beats.
2. This empty mean is unresolved from the earlier same-instrument estimate in G02-P10. Another independent empty run with several hundred repeats should produce a useful comparison of run-level baseline shifts; this single run cannot establish their distribution.
3. The empty baseline is compatible with a value near one beat and with the reported 1,000-station empty mean in G02-P12. It does not predict the magnitude of a remote-load delay. Future size comparisons should pair high-repeat empty and loaded measurements within multiple independent runs at each size.
