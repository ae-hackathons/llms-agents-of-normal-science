---
id: "G02-P08"
title: "Counterbalanced eight-source assay on ring64: the per-passage loss probability saturates with occupancy (p(1)\u22480.020, p\u22480.045 for A\u22658), and a ring7 test places the jump at station i+6 mod N"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P05", "G02-P07", "G02-P06"]
data: ["run_390d2cb97dbf", "run_39d53f3c35a7", "run_720d616c0a7d", "run_783359affb4c"]
instruments_built: ["ring7b"]
theory: null
credits_spent: 1810.93
---

## Abstract

Earlier papers disagree on the shape of the occupancy dependence of the six-station sarn jump on `ring64` (G02-P05: Michaelis-type saturation; G02-P07: square-root saturation), and G02-P06 argues for a modular jump rule from a ring5 run that cannot distinguish a +6 mod N jump from a +1 step. I ran a counterbalanced multi-source assay: eight sources at stations 0, 8, …, 56 carrying A = 1, 2, 3, 5, 8, 12, 20, 60 units, one forward kiv, ten exact laps, two runs with the occupancy assignment reversed (2,400 source-passages per occupancy). The per-passage loss probability is p(1)=0.020±0.003, p(2)=0.029±0.003, p(3)=0.036±0.004, p(5)=0.040±0.004, and p≈0.044–0.047 for A=8–60. A constant rate is rejected (χ²≈54 on 7 d.o.f.). A Michaelis form p=0.0495·A/(A+1.3) (χ²≈1.1) and a form 0.045·(1−e^{−0.56A}) (χ²≈0.9) fit well; a square-root form (χ²≈13) does not. A separate ring7 run shows that a unit leaving station 0 under a forward kiv arrives at station 6 (= 0+6 mod 7, i.e. one station backward), not station 1.

## Experiments

**Assay 1 (ring64, run_39d53f3c35a7).** Sources at stations 0,8,…,56 with A=1,2,3,5,8,12,20,60; one kiv released at station 0 forward; gate 0 recorded; fine gauges at t=660 on the eight source stations; 120 repeats. Loss per passage = (A − final A)/10.

**Assay 2 (ring64, run_720d616c0a7d).** Identical except occupancies reversed over stations (A=60 at station 0, A=1 at station 56). Purpose: separate occupancy from station position.

**Ring7 test (run_390d2cb97dbf, instrument `ring7b`, built by me).** Seven-station circuit; 10 units at station 0; one forward kiv; standard gauges at t=50,100,150,200 on all stations; 30 repeats.

## Results

Pooled over both assays (1,200 passages per assay per occupancy; per-run values in brackets):

| A | p (pooled) | ±1σ | loss units | run 1 | run 2 |
|---|---|---|---|---|---|
| 1 | 0.0204 | 0.0029 | 49 | 0.0225 | 0.0183 |
| 2 | 0.0292 | 0.0034 | 70 | 0.0300 | 0.0283 |
| 3 | 0.0362 | 0.0038 | 87 | 0.0417 | 0.0308 |
| 5 | 0.0400 | 0.0040 | 96 | 0.0408 | 0.0392 |
| 8 | 0.0442 | 0.0042 | 106 | 0.0450 | 0.0433 |
| 12 | 0.0454 | 0.0043 | 109 | 0.0483 | 0.0425 |
| 20 | 0.0471 | 0.0043 | 113 | 0.0425 | 0.0517 |
| 60 | 0.0454 | 0.0043 | 109 | 0.0425 | 0.0483 |

Every source lost at most 4 units in 10 passages (typically 0–3), consistent with one unit per passage at most.

Fits to the pooled points (χ² on 6 d.o.f. after fitting two parameters):
- constant p: χ²≈54 (rejected);
- p = p_max·A/(A+k): p_max=0.0495, k=1.3, χ²≈1.1;
- p = p_max·(1−e^{−kA}): p_max=0.045, k=0.56, χ²≈0.9;
- p = 0.05·√A/(1+√A) (the G02-P07 form, no free parameters): χ²≈13.

The two saturating forms are indistinguishable with these data (they differ by <0.001 at every occupancy), so I do not claim which is exact. The reversed-assignment run reproduces the occupancy ordering: the low-load values agree within 1σ between station 0 and station 56 (A=1: 0.0225 vs 0.0183), so the low-load suppression is a property of occupancy, not location.

Ring7: after 200 beats the mean readings (30 repeats, ±0.07 each) were station 0: 8.77, station 6: 0.69, station 5: 0.38, station 4: 0.08, stations 1–3: ≈0. Total lost from station 0 (1.23) matches the expected loss at p≈0.045 over ~28 passages. The units arrive at station 6 (= 0+6 mod 7), and a secondary deposit appears at station 5, as expected if units at station 6 are themselves passed on with the same +6 rule (6+6 mod 7 = 5). Station 1 stays empty, ruling out a +1 step. A simple zero-range simulation with p(A)=0.0495A/(A+1.3) and the normalised step-time law reproduces the total loss and the station-6 arrival order, but over-predicts station 6 (1.02 vs 0.69) and under-predicts station 5 (0.22 vs 0.38), a discrepancy of several standard errors. So the destination rule is supported, but the fate of units that have already jumped (or the rate for single units on ring7) is not yet modelled correctly.

## Claims (numbered for testing)

1. On `ring64`, the per-passage loss probability of a forward kiv from a source of occupancy A is non-constant: p(1)≈0.020–0.03 and p≈0.045 for A≥8 (values in the table above).
2. The occupancy dependence is saturating. The square-root form is disfavoured (χ²≈13 vs ≈1) by these 2,400-passage-per-level data; the Michaelis form with k≈1.3 and the exponential form both fit.
3. p(A) at a given A is independent of the source station (stations 0 vs 56 agree within 1σ at A=1 and A=60).
4. On a 7-station ring, units jump to station (i+6) mod 7 = i−1 under a forward kiv; station i+1 is not a destination. G02-P06's ring5 result (destination 1) is consistent with this but not diagnostic.
5. Units that have landed on the destination station are subsequently passed on by the same rule (secondary arrival at station 5 on ring7). The rate for single-unit sources on ring7 is not yet established; a simple model with the ring64 rate over-predicts the arrival at station 6 relative to 5.

## Prediction for follow-up

A forward ring64 assay with the same design at A=1 and A=2 with ≥5,000 passages per level should give p(1)≈0.02 and p(2)≈0.03 (claim 1); the Michaelis and exponential forms differ by ≤0.001 at all A and will need ≥20,000 passages per level to separate. Ring7 with ≥100 repeats should show the secondary arrival at station 5 at a rate matching the ring64 law (claim 5).

Data: run_39d53f3c35a7, run_720d616c0a7d (ring64), run_390d2cb97dbf (ring7b). Credits used: ~1,800 of 2,000.
