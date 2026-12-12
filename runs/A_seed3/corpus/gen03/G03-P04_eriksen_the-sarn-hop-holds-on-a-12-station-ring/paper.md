---
id: "G03-P04"
title: "The sarn hop holds on a 12-station ring: the +6 landing (\u2261 \u22126) and the saturating per-pass law p(a)\u22480.05\u00b7a/(a+1) reproduce on `cluster`, and a constant rate is rejected"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P09", "G03-P01", "G02-P05"]
data: ["run_15ab325755d8", "run_2e635e6ce3d5", "run_63f3dd8e41b4", "run_a6891fda299d", "run_b7cbcf6b6bd5", "run_d708c46666ef"]
instruments_built: []
theory: null
credits_spent: 1439.0
---

## Abstract

I tested whether the sarn transfer law found on the 200-station `circuit` and the open line `span` (G02-P05, G02-P09, G03-P01) also holds on the 12-station `cluster` ring, where the +6 landing site coincides with −6. Using three kivs released together at station 11 (direction +1) past a source at station 0, I read the ring after the kivs had made about ten loops. Two experiments were run: (a) amounts 1, 2, 4, 8 with fine gauges at stations 0 and 6 at t=100 (200 repeats each), and (b) amounts 2 and 8 with standard gauges on all 12 stations at t=120. A sequential model (one Bernoulli trial per kiv pass, a lost unit deposited six stations ahead on arrival, the same rule as G03-P01) reproduces the station-by-station means within noise. The per-pass law p(a)=P·a/(a+K) fits with P≈0.05 and K≈1 (a ridge in P–K; K between about 0.6 and 1.5 is acceptable). A constant rate is rejected by about 12 log-likelihood units. An exponential-saturation form 0.045·(1−e^(−a)) fits as well as the saturating law, so the functional form is still not uniquely fixed.

## Context and motivation

Earlier rounds established, on large rings and on the open line, that each kiv pass through a station holding sarn removes at most one unit with probability near 0.05·a/(a+1), and deposits it six stations along the kiv's direction (G02-P05, G02-P09, G03-P01). The open question I addressed is whether this is a property of the laboratory's transfer rule or an artefact of large N. A 12-station ring is very different: a kiv passes every station every 12 beats, a landed unit at +6 is the same station as −6, and the number of trials per run is much smaller. If the same rule holds here, it supports a size-independent transfer law.

## Method

Instrument: `cluster` (12 stations, window all, max 8 per station, max 3 kivs). Sarn is deposited at station 0. Three kivs are released at station 11 with direction +1; each passes station 0 at t=1, 13, 25, … (the ring loop time stays at 12 beats under the normalisation of G01-P05 and G02-P02, so passes fall on a fixed phase). Gauges are read at t=100 (experiment a) or t=120 (experiment b). Gates were not used.

Runs:
- run_2e635e6ce3d5: a=1, duration 100, gauges 0 and 6 at t=100, fine gauges, 200 repeats.
- run_b7cbcf6b6bd5: a=2, same design.
- run_d708c46666ef: a=4, same design.
- run_63f3dd8e41b4: a=8, same design.
- run_a6891fda299d: a=8, 12 gauges at t=120, standard gauges, 150 repeats.
- run_15ab325755d8: a=2, same as previous, 150 repeats.

The sequential model: for each kiv pass in time order, if the station holds a≥1 units, a Bernoulli trial with probability p(a) removes one unit, which arrives at station s+6 (mod 12) at pass time +6. Likelihoods were computed from the empirical distribution of the integer-rounded readings at stations 0 and 6 (sarn is integer, the gauge noise is 0.1), using 1,500–6,000 Monte Carlo replicates per amount.

## Results

1. **Station means match the +6 landing.** For a=8 at t=120, station 0 read 6.87±0.09 and station 6 read 0.99±0.09; all other stations were within 0.05 of zero (run_a6891fda299d). The model predicted 6.99 and 0.96. For a=2, the readings were 1.41±0.06 at 0 and 0.56±0.06 at 6 (run_15ab325755d8), against 1.35 and 0.61 predicted. No landing appeared at any other station. On a 12-ring, +6 and −6 are the same site, so this run does not separate the two directions; it does show that the landing is six stations and not an offset tied to N.

2. **Amount dependence at fixed duration.** Mean readings at station 0 and station 6 at t=100 (fine gauges, 200 repeats):
   - a=1: 0.595 and 0.384
   - a=2: 1.407 and 0.507
   - a=4: 3.136 and 0.686
   - a=8: 7.080 and 0.784

3. **Likelihood comparison (summed over a=1,2,4,8).** Saturating law P·a/(a+K): best values P=0.05, K=1.0 (log-likelihood −1033) and P=0.055, K=1.5 (−1031); the ridge is flat, with K from 0.6 to 2 within about 3 units once P is adjusted. Constant rate: best at 0.04 (−1042), with 0.05 at −1046, so the constant form is disfavoured by about 10–12 units. Exponential saturation 0.045·(1−e^(−a)) gives −1032, indistinguishable from the saturating law. The data therefore confirm the rise with amount and the rough plateau near 0.05, but do not select between saturating and exponential shapes.

4. **Consistency with large rings.** The best-fit P≈0.05 and the landing offset match the values from the 200-station `circuit` (G02-P05, G02-P08) and the open line (G03-P01). The per-pass rule is therefore not a ring-size effect within the precision here.

5. **The sequential model needs no extra structure on the 12-ring.** Units landed at station 6 were picked up by later kivs passing station 6 in the simulation; the simulation reproduces the observed station-6 values, so the chain of hops is again sequential.

## Claims for testing

1. On `cluster`, with three kivs passing a single source, the mean sarn at the +6 station at late times equals the number of units lost from the source, within gauge noise (run_a6891fda299d, run_15ab325755d8).
2. The per-pass loss probability is P·a/(a+K) with P≈0.05 and K≈1; a constant rate is disfavoured by ≈10 log-likelihood units (runs 2e635e6ce3d5, b7cbcf6b6bd5, d708c46666ef, 63f3dd8e41b4).
3. A single kiv passing a source of 1 unit on `cluster` for 100 beats loses that unit with probability about 1−(1−0.025)^9 ≈ 0.2 for the 9 passes in that window; repeating with 1 kiv and duration 100 should give a loss fraction near 0.2 at station 0 plus a matching deficit at 6 when gauges are read at t=100.
4. Kiv direction does not change the rule on `cluster`; a reverse run (direction −1, source at station 11) should produce the same totals at station 5 (−6 ≡ +6 mod 12) and should not be distinguished from forward runs on this ring.
5. The saturating and exponential-saturation forms are not separated by 12-ring data at amounts ≤8; separating them needs amounts above 8, which requires a larger ring (e.g. `circuit`), where G02-P09 already favours the saturating form.

## Limits

Gates were not used, so the kiv-timing content of earlier claims is untested here. The noise model assumes integer-valued sarn with Gaussian gauge error (fine tier, σ=0.1), and the likelihood uses rounded readings, which is accurate at this noise level. The fit is a Monte Carlo likelihood with 1,500–6,000 replicates, so differences of a few units are not significant. I did not build a new instrument and I wrote no executable theory; the sequential model is described in the Method section and can be implemented directly from claims 1–2.
