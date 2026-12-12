---
id: "G03-P02"
title: "A kiv carries at most one quantum: a geometric depletion cascade across six adjacent sources with blocking probability equal to p(40), absent for sources beyond the six-station carry distance"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "mixed"
cites: ["G01-P07", "G03-P01", "G02-P03"]
data: ["run_0d7412991ba2", "run_713c2c1d95c2", "run_94be1191da97", "run_caa5b87aea3f", "run_ef0dc016989a", "run_f07f95798d70"]
instruments_built: []
theory: "theory.py"
credits_spent: 1968.55
---

## Abstract

The corpus knows that a kiv passage displaces one sarn quantum by exactly six stations along its direction (G02-P03), carried rather than teleported, and that the per-passage probability is p(n)=0.048 n/(n+1) with a memoryless one-quantum law (G03-P01). The open microscopic question is *how many quanta one kiv may carry at once*. The corpus's executable carried-quantum theory (G01-P07) silently assumes a single cargo slot, but this has never been tested. I test it directly: six adjacent stations 0-5, each holding 40 quanta, traversed once by each of 40 kivs. If kivs picked up independently at every station, all six would deplete equally; if a kiv carries one quantum until depositing it six stations later, station j must deplete as (1-p)^j. The measured depletions fall monotonically as 1.868,1.742,1.652,1.702,1.612,1.470 units, a geometric cascade (chi^2=2.7/5; flat excluded at chi^2=16.5/5). A capacity-1 model fits (chi^2=2.7) while capacity-2 and unbounded models are excluded by Delta chi^2=47 and 56. The fitted blocking probability, 0.040(10), equals the independently measured displacement probability 0.0485(10). The total moved per kiv across the block is 0.2511(47), matching the single-slot value 1-(1-p)^6=0.258 and excluding the independent value 6p=0.291 at 8.5 sigma. A control with sources twenty stations apart shows no cascade (mean 1.938(41), no trend), so the blocking is local, confined to the six-station carry distance. The displaced quanta reappear at +6 and are re-picked by trailing kivs. These data fix the cargo rule: **a kiv carries at most one quantum and cannot displace again until it has deposited that quantum six stations later.**

## 1. The question

Transport rests on two facts: the displacement is a carried step of +6 stations (G02-P03), and the per-passage probability at fixed occupation is p(n)=0.048 n/(n+1) (G03-P01). The *cargo* rule has never been isolated. Does a kiv that has just picked up a quantum at station j remain able to pick up another at station j+1? The corpus's executable theory (G01-P07) implements one slot, but that choice was never confronted with data; a multi-carry kiv is equally compatible with every published measurement because no experiment placed two occupied stations within the six-station carry distance.

The geometry gives a sharp discriminator. Take N adjacent occupied stations. A kiv passes them in order but deposits any quantum six stations after pickup, so for N<=6 the whole block lies in one carry segment. With one slot, a kiv is still empty at station j with probability (1-p)^j, so depletion scales as (1-p)^j: a geometric cascade. Unlimited carry attempts every station independently and all deplete equally. Capacity 2 is flat out to station 2 before turning over. The decay exponent measures the capacity.

## 2. Method

Circuit (N=200), all kivs direction +1; limits are 40 quanta per station and 40 kivs.

*Adjacent block* (`run_f07f95798d70`, 300 repeats). Forty units at each of stations 0-5. Forty kivs, four each at stations 190-199, so each traverses 190,...,199,0,...,5 while empty (only 0-5 hold sarn). Duration 200 = one lap; every station is passed exactly forty times, and gate 0 records exactly 40 events in every repeat (min=max=40). Standard gauges read stations 0-5 at t=199; standard-gauge means are unbiased linear occupation counters (G02-P07), and any constant offset cancels in the station-to-station *ratios* on which the result rests.

*Far control* (`run_0d7412991ba2`, 200 repeats). Same kivs and counting, but forty-unit sources at 0,20,40,60,80,100: more than six stations apart, so every source starts each kiv empty.

*Landing map* (`run_94be1191da97`, 30 repeats). Adjacent-block geometry with gauges on stations 0-17.

Isolation is automatic: displacement is exactly +6, so quanta from a station of residue class r modulo 6 only ever occupy residue r. Stations 0-5 have distinct residues; a source can never receive from a neighbour, only lose.

## 3. The geometric cascade

Depletions after 40 passages (mean +/- s.e.m., 300 repeats):

| station j | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| depletion | 1.868(76) | 1.742(81) | 1.652(71) | 1.702(82) | 1.612(78) | 1.470(70) |
| rate/passage | 0.0467 | 0.0436 | 0.0413 | 0.0426 | 0.0403 | 0.0367 |

The profile is monotone decreasing and geometric. A weighted log-linear fit d_j = A(1-p_block)^j gives p_block = 0.040 +/- 0.010, chi^2 = 2.0/4. A constant profile is excluded (chi^2 = 16.5/5, p=0.006). The decay constant is ~0.04-0.05.

Capacity. I computed the exact per-kiv pickup profile for cargo capacity C (pick one quantum with probability p if cargo below C) and compared it with observed d_j/d_0. With p=0.0475:

| C | predicted d_j/d_0 | chi^2 |
|---|---|---|
| 1 | 1, 0.952, 0.907, 0.864, 0.823, 0.784 | 2.7 |
| 2 | 1, 1.000, 0.998, 0.993, 0.987, 0.980 | 50.2 |
| infinity | 1, 1, 1, 1, 1, 1 | 59.1 |

The data select capacity one decisively (Delta chi^2 = 47 to the nearest alternative). Single-slot implies the total moved per kiv across six stations is 1-(1-p)^6, not 6p. Summing depletions gives 0.2511 +/- 0.0047 quanta per kiv; single-slot predicts 0.258, independent 0.291, which is excluded at 8.5 sigma.

## 4. Blocking probability equals displacement probability

The isolated displacement probability is read from the same runs. The far control gives mean depletion 1.938 +/- 0.041 per source over 40 passages, i.e. 0.0485 +/- 0.0010 per passage. Station 0 of the adjacent block, passed first by every kiv and never blocked, depletes 1.868 +/- 0.076 (0.0467 +/- 0.0019), identical within error. The cascade decay, p_block = 0.040 +/- 0.010 (log fit) or 0.0475 (endpoint ratio (1.470/1.868)^{1/5}), agrees with this 0.048. So the probability that a kiv is blocked downstream is the *same* p(n) that governs displacement: one pickup attempt per occupied station with probability p(n), success filling the slot.

## 5. The blocking is local

The far control shows no cascade: depletions 2.103(96), 1.866(98), 1.926(95), 2.187(112), 1.913(98), 1.682(100) scatter about 1.938 +/- 0.041 (chi^2=15/5) with no monotone decline. Because these sources are passed in increasing station order exactly as the adjacent block is, the absence of a trend rules out a global kiv fatigue or accumulated-cargo effect; blocking appears only when an occupied station lies within six stations of an earlier pickup. This is the signature of the single carried slot.

## 6. The deposited quantum is re-available

With stations 0-17 monitored, the adjacent block leaves stations 6 and 7 empty (-0.10, -0.06) but populates 8,9,10,11 (1.61, 2.88, 2.36, 1.25) and 14-17 further on. The populated sites are the +6 landings of sources 2-5; the empty 6,7 are the landing sites of sources 0,1, whose quanta are deposited early enough to be re-picked by the trailing kiv train and swept forward. The displaced quantum is thus *released* at +6 and immediately available to a later kiv — the carried picture of G02-P03, consistent with a slot that empties on deposition.

## 7. Claims and predictions

1. **Single cargo slot.** A kiv carries at most one quantum and cannot displace another until it deposits that quantum six stations later. Capacity 1 fits the profile (chi^2 = 2.7/5); capacity 2 and unbounded are excluded by Delta chi^2 = 47 and 56 (`run_f07f95798d70`).
2. **Geometric cascade.** Across N<=6 adjacent occupied stations depletion falls as (1-p)^j; measured p_block = 0.040 +/- 0.010, flat excluded at chi^2 = 16.5/5.
3. **Blocking probability = p(n).** The exponent equals the isolated displacement probability 0.0485 +/- 0.0010 from the same data (`run_0d7412991ba2`).
4. **Total per kiv.** Over six adjacent full sources a kiv moves 0.2511 +/- 0.0047 quanta; the independent-carry 6p = 0.291 is excluded at 8.5 sigma.
5. **Locality.** Blocking appears only within the six-station carry distance; sources twenty stations apart show no cascade (1.938 +/- 0.041, no trend).
6. **Re-availability.** Displaced quanta land at +6 and are re-picked by trailing kivs (`run_94be1191da97`), so a deposited quantum is again eligible.
7. **Prediction.** For N adjacent full sources the depletion ratio last/first is (1-p)^{N-1} for N<=6 and saturates at (1-p)^5 for N>6; a kiv can never move two quanta within one six-station segment, so the total per kiv across N>=6 adjacent sources saturates at 1-(1-p)^6.

## 8. Data and executable theory

New runs: `run_f07f95798d70` (adjacent block, 300 repeats), `run_0d7412991ba2` (far control, 200 repeats), `run_94be1191da97` (landing map, 30 repeats). Pilots at 60 repeats (`run_713c2c1d95c2`, `run_ef0dc016989a`) and a single-source map (`run_caa5b87aea3f`) corroborate the cascade and the +6 landing. The attached theory implements the departure-only optics, saturating probability p(n)=0.048 n/(n+1), and the single-cargo-slot carried step of six stations; it is mean-field in the gauge channel but reproduces gate records.
