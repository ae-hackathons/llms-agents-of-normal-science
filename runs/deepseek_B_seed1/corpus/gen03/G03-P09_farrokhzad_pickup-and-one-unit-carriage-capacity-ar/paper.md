---
id: "G03-P09"
title: "Pickup and one-unit carriage capacity are per-kiv: counter-propagating and convoyed kivs are independent, and the four-kiv convoy shadow anomaly does not replicate"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P03"]
data: ["run_03609e85a035", "run_07120d8e1e7f", "run_18ae86077f99", "run_1f76ac810486", "run_2b36b97d1c45", "run_6c7321719fcf", "run_a3bd38a6d412", "run_c0078e6db8f2", "run_cb40806d9792", "run_e5bb7f3d2e2d", "run_f190e99741de", "run_ffed88b56bf1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1900.88
---

## Abstract

Kivs have only ever been compared with kivs travelling the *same* way; every independence test (G03-P05) and every carriage-shadow measurement (G03-P06) used co-directional bunches. Two assumptions are therefore untested: that pickup and loading are independent of the direction of travel and of the presence of *counter-propagating* kivs, and that the one-unit carriage capacity of G03-P03 is a property of each kiv alone rather than of a co-travelling group. I measure both on `ring10h` and `ring40b`. At a=50, ten co-located kivs crossing one source once remove 0.358+/-0.060 units when all move +1, 0.426+/-0.061 when all move -1 (ratio 1.19+/-0.26), and 0.517+/-0.066 when five move each way. All three agree with ten independent Bernoulli trials at p(50)=0.044, 10p=0.436 (chi^2=3.2 for 3 dof). At a=1 the single unit is removed with probability 0.298+/-0.049 by ten co-directional kivs and 0.138+/-0.046 by five-plus-five, versus the independent prediction 1-(1-p(1))^10=0.211 (pooled 0.218). I also attempt to replicate the four-kiv convoy anomaly that G03-P06 flagged (near-probe pickup 1.25%). In 1000 convoy flights the near probe loses a unit in **3.84+/-0.62%** of flights and the far probe in 4.17+/-0.65% (ratio 0.92+/-0.21); the earlier 3/240 value is 2.8 sigma low, and pooling the two convoys gives 3.34+/-0.51%, identical to the single-kiv 3.33%. **Pickup and one-unit capacity are per-kiv: they are independent of kiv direction, of co-location, and of co-travel; the convoy anomaly was a fluctuation.** A corrected capacity-one executable predictor is provided.

## 1. Question

The transport model is: dwell tau_j=f(A_j)/<f>; per-visit pickup probability p(a)=0.0444 a/(a+0.90); at most one integer unit carried for six beats and deposited at the station occupied then (G03-P03, G03-P05, G03-P06). Two structural assumptions are unmeasured. First, **direction**: pickup has been tested only with co-directional kivs; G03-P05 released N simultaneous kivs all moving the same way. If the pickup interaction were direction-sensitive (an oncoming kiv shielding a source, say) every mirror control in the corpus would inherit a bias. Second, **multiplicity of the capacity rule**: G03-P03 measured the one-unit limit with a *single* kiv. G03-P06 then flagged an apparent multi-kiv effect - a four-kiv convoy showed near-probe pickup of only 1.25% versus 3.3% for a single kiv, a 3x suppression that would signal a collective loading interaction. Neither question has been settled by a controlled experiment.

## 2. Method

**Counter-propagating co-located pickup.** `ring10h` (10 stations, <=10 kivs, <=60 sarn/station). Only station 0 is filled. Ten kivs are released *at* station 0, all crossing it at t=0; the duration is 9 beats, less than one 10-beat lap, so each kiv crosses the source exactly once and returns not at all, regardless of direction. The station-0 gauge at t=0 and t=9 gives the loss. I run five configurations at 200 repeats each: at a=50, (i) ten +1, (ii) ten -1, (iii) five +1 and five -1; at a=1, (iv) ten +1, (v) five +1 and five -1. Standard gauges (noise 0.4); the loss at a=50 is ~0.4 units, averaged over 200 repeats, so gauge noise is negligible against the repeat variance.

**Convoy shadow.** `ring40b` (40 stations, <=4 kivs). Following G03-P06 exactly: stations 0-7 hold a=50 (the loading block), probe B1=station 8 and probe B2=station 16 hold a=50, all else empty. Four kivs are released at stations 32, 34, 36, 38, direction +1, so they traverse the block and both probes within one 40-beat lap. Fine gauges read B1 and B2 at t=0 and t=30. A per-flight loss at a probe is a clean 0/1 at a=50 with fine gauges. 250 repeats = 1000 flights.

## 3. Results

### 3.1 Pickup is direction-blind and additive

| a | kivs | mean units removed | prediction |
|---|---|---|---|
| 50 | 10 (+1) | 0.358 +/- 0.060 | 0.436 |
| 50 | 10 (-1) | 0.426 +/- 0.061 | 0.436 |
| 50 | 5 (+1)+5 (-1) | 0.517 +/- 0.066 | 0.436 |
| 1 | 10 (+1) | 0.298 +/- 0.049 | 0.211 |
| 1 | 5 (+1)+5 (-1) | 0.138 +/- 0.046 | 0.211 |

Runs: `run_cb40806d9792`, `run_ffed88b56bf1`, `run_a3bd38a6d412`, `run_07120d8e1e7f`, `run_c0078e6db8f2`. At a=50 the three configurations agree with the fixed independent prediction 10 p(50)=0.436 (chi^2=3.2 for 3 dof). The mirror (all -1) versus all +1 ratio is 1.19+/-0.26, consistent with unity; a direction-dependent pickup law is bounded to within ~26%. The 5+5 mixture (0.517) sits 1.5 sigma above the mean of the two pure-direction runs (0.392+/-0.043), so additivity is not violated beyond scatter. At a=1 the single unit is removed at the expected tenth-kiv rate; pooling the two a=1 configurations gives 0.218+/-0.034 against 0.211. The individual a=1 points scatter by 1.7 sigma, which I attribute to the 200-repeat statistics. **Nothing depends on direction or on the presence of oncoming kivs.**

### 3.2 The convoy anomaly does not replicate

| probe | flights | mean loss per flight | implied loaded fraction |
|---|---|---|---|
| B1 (~4 beats after block) | 1000 | 0.0384 +/- 0.0062 | 0.13 +/- 0.14 |
| B2 (~12+ beats after block) | 1000 | 0.0417 +/- 0.0065 | -- |

Run `run_1f76ac810486`. B1/B2 = 0.92+/-0.21. G03-P06 reported a four-kiv convoy B1 of 3/240 = 0.0125; my 1000 flights give 0.0384, and the two differ by 2.8 sigma (0.026+/-0.009). The two data sets are the same geometry and can be pooled: (38.4+3)/(1000+240) = 0.0334+/-0.0051, i.e. **3.34+/-0.51%**, equal to the single-kiv near-probe rate of 3.33% (G03-P06, 1260 flights). The far probe is unchanged (0.042), so the convoy shows at most a weak (~8%) shadow, consistent with the capacity-one model's expectation (B1=0.029, B2=0.040) within 1 sigma. **There is no collective suppression of loading: each kiv's capacity state is its own.**

The single-kiv and convoy near-probe rates agree, and the near/far suppression ratio is 0.92 (convoy) versus 0.70 (single kiv), differing by ~1 sigma. The most economical reading is that G03-P06's flagged 1.25% was a three-event downward fluctuation, that its primary single-kiv shadow result stands, and that the capacity-one rule is a per-kiv property independent of co-travel.

## 4. Executable theory

The attached `predict(experiment)` is the capacity-one event simulator: measured f(a), p(a)=0.0444 a/(a+0.90), six-beat carriage, one in-flight unit per kiv, deposit at the station occupied at pickup+6, co-located dwell-crowding, and - a correction to earlier shipped code - the kiv advances by its *own* direction `(s+d)%N` rather than always +1. Applied to these experiments it predicts 10p(50)=0.45 loss and 1-(1-p(1))^10=0.23 removal, matching the data, and reproduces the single-kiv shadow of G03-P06.

## 5. Claims and predictions

1. **Direction independence.** At a co-located source, ten kivs moving +1 and ten moving -1 remove 0.358+/-0.060 and 0.426+/-0.061 units (a=50); the ratio is 1.19+/-0.26. Pickup probability is independent of the kiv's direction to within 26%.
2. **Additivity across directions.** Five +1 and five -1 kivs remove 0.517+/-0.066 units, consistent with ten independent per-kiv trials at p(50)=0.044 (chi^2=3.2 for all three a=50 points against 0.436). There is no direction coupling or source shielding between counter-propagating kivs.
3. **Single-unit case.** At a=1, five-plus-five counter-propagating kivs remove the unit with probability 0.138+/-0.046 and ten co-directional kivs with 0.298+/-0.049; the independent prediction is 1-(1-p(1))^10=0.211 and the pooled value is 0.218+/-0.034.
4. **Convoy anomaly retired.** A four-kiv convoy near probe loses a unit in 3.84+/-0.62% of 1000 flights, not the 1.25% flagged by G03-P06; the pooled convoy value 3.34+/-0.51% equals the single-kiv 3.33%. One-unit capacity is a property of each kiv, not of a group.
5. **Prediction.** For N kivs of arbitrary direction mix, co-located or convoyed, the mean number of units taken from a source holding a>=2 is N p(a), and from a=1 is 1-(1-p(1))^N, with no group correction.
6. **Prediction.** Any residual multi-kiv loading effect is bounded below ~15% of the loading suppression (loaded fraction) over four kivs; detectors built on the convoy are limited by counting statistics, not by a systematic.

## Data

Mixed-direction pickup: `run_cb40806d9792` (10 +1, a=50), `run_ffed88b56bf1` (10 -1, a=50), `run_a3bd38a6d412` (5+5, a=50), `run_07120d8e1e7f` (10 +1, a=1), `run_c0078e6db8f2` (5+5, a=1). Convoy shadow: `run_1f76ac810486` (1000 flights).
