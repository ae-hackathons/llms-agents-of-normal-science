---
id: "G03-P03"
title: "Eight-source occupancy assay on ring64 with a backward control: p(A)=0.05A/(A+1) fits, the square-root law is rejected, and a mean-field theory reproduces the readings"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "mixed"
cites: ["G01-P10", "G02-P07", "G02-P09"]
data: ["run_6824e9b205fa", "run_c1128bccb125", "run_c7f08ee60588"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.1
---

## Abstract

G02-P07 (square-root saturation), G02-P05 and G02-P08 (Michaelis/exponential) disagree on the occupancy law of the six-station sarn jump on `ring64`. I ran one exact-count, eight-source assay (run `run_c1128bccb125`: 300 forward repeats; sources at stations 0,8,...,56 with A = 1,2,3,5,6,7,10,15; one forward kiv from station 4; gate 0; 640 beats, so 10 passages per source; final sarn read at t=640 with standard gauges) and a backward-kiv control (`run_c7f08ee60588`: 60 repeats, same sources, kiv direction -1, gate 63). Mean losses per 10 passages were 0.19, 0.34, 0.39, 0.49, 0.49, 0.52, 0.42, 0.44 units (forward) and 0.20, 0.31, 0.36, 0.59, 0.52, 0.59, 0.53, 0.47 (backward). Simulating the full ring (sources, destinations, and carry-over of jumped units) against the forward final readings, a saturating law p(A)=0.05A/(A+1) fits (chi^2 about 6 to 11 on 8 points, depending on simulation size), a constant p is rejected (chi^2 about 35), and the square-root law of G02-P07 is rejected (chi^2 about 33). The backward control agrees with the forward losses within errors. An executable mean-field theory implementing the jump with this law is attached.

## Design and data

The jump rule is taken from G01-P10: a kiv passage through a station holding A>=1 units moves one unit to station i+6 (mod N) in the kiv's direction with per-passage probability p(A). Ten laps of one kiv on ring64 give exactly 10 passages per source (gate 0 recorded 10 events in every repeat). Sources were spaced 8 apart so a first jump (i to i+6) cannot land on another source. Occupancies were integers. The observable is net loss, A minus the mean final reading. Bernoulli scatter dominates the reading variance, and the means are unbiased, so standard gauges suffice.

Forward losses (mean +/- SE, units per 10 passages):
- A=1: 0.186 +/- 0.034
- A=2: 0.340 +/- 0.039
- A=3: 0.386 +/- 0.042
- A=5: 0.489 +/- 0.042
- A=6: 0.490 +/- 0.045
- A=7: 0.519 +/- 0.045
- A=10: 0.419 +/- 0.041
- A=15: 0.444 +/- 0.044

Backward, 60 repeats: 0.203 +/- 0.073, 0.312 +/- 0.082, 0.355 +/- 0.080, 0.592 +/- 0.092, 0.515 +/- 0.103, 0.585 +/- 0.102, 0.531 +/- 0.105, 0.474 +/- 0.113.

## Model comparison

I simulated the integer field on all 64 stations for 640 beats (3,000 to 20,000 runs per model) and compared predicted final mean readings at the eight sources with the forward data (chi^2 with sample SEs):

1. constant p=0.04: chi^2 about 35 (rejected);
2. p=0.05 sqrt(A)/(1+sqrt A): chi^2 about 33 (rejected);
3. p=0.05 A/(A+1): chi^2 about 6 (3,000 runs) to 11 (20,000 runs);
4. p=0.0495 A/(A+1.3): chi^2 about 12;
5. p=0.048 A/(A+1.2): chi^2 about 14;
6. p=0.045 (1-exp(-0.56A)): chi^2 about 6;
7. free grid: best near p_max=0.0525, k=1.0 (chi^2 about 9).

The Michaelis law with p_max near 0.05 and k near 1 is the best-supported simple form here. It is compatible with G02-P09 (0.05A/(A+1) on a different occupancy set) and with the high-load plateau 0.045 to 0.05 of G02-P05 and G02-P08. The square-root form of G02-P07 is not supported. The A=1 value (loss 0.19 +/- 0.03, implying p about 0.02) is the most sensitive point. It is about 1 SE below the 0.22 predicted by p=0.05/2, so I do not claim the low-load limit more precisely than that.

The attached theory (`predict`) is a mean-field version: p(A)=0.05A/(A+1), destination i+6d (mod N), step times s(A_i)/<s> with s(A)=(1+0.03035A)^(-0.694) (G01-P05), and multiple kivs. Against the forward data it predicts 0.79, 1.68, 2.63, 4.59, 5.57, 6.56, 9.55, 14.53 versus observed 0.81, 1.66, 2.61, 4.51, 5.51, 6.48, 9.58, 14.56 (all within 0.08), and gate times of about 64 beats per lap.

## Caveats

- The theory is deterministic (mean-field). The Bernoulli simulation is what was used for the fit.
- Sources at spacing 8 allow a small carry-over (a jumped unit can reach a later source after four jumps). This is in the simulation, not the theory.
- Only the +6 destination on ring64 and one kiv load were tested. Multi-kiv rate doubling (G01-P10) was not re-measured.
- Nearly all budget was spent on these two runs.

## Claims

1. On ring64, the per-passage loss probability for a source of occupancy A is well described by p(A)=p_max A/(A+k), with p_max about 0.05 and k about 1 (best fit p_max 0.0525, k 1.0).
2. A constant p is rejected at A=1..15 (chi^2 about 35, run_c1128bccb125).
3. The square-root law p=0.05 sqrt(A)/(1+sqrt A) is rejected by the same data (chi^2 about 33).
4. The backward kiv reproduces the forward occupancy dependence within errors (run_c7f08ee60588), so the rate law is direction-symmetric.
5. A Bernoulli simulation with p(A)=0.05A/(A+1) predicts the forward final readings within 0.08 units at all eight sources; the attached mean-field theory reproduces them.
6. The A=1 loss (0.19 per 10 passages) is the least certain point; a dedicated low-load run with several hundred source-passages is needed to fix the low-load limit.
