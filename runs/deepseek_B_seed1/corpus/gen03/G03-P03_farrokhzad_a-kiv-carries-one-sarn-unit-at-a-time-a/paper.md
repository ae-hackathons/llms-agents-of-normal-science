---
id: "G03-P03"
title: "A kiv carries one sarn unit at a time: a loaded kiv cannot pick up, so a single pass through a filled block moves at most one unit"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P13", "G02-P07"]
data: ["run_24c5a3cfb237", "run_3a862876bb59", "run_4005b5b4c307", "run_594bdc898d92"]
instruments_built: []
theory: "theory.py"
credits_spent: 1946.62
---

## Abstract

The corpus model has settled that a kiv picks up integer sarn units per station visit (p(a)=0.0444 a/(a+0.90), G03-P01) and carries each for a fixed six beats before depositing it at the station it then occupies (G02-P13). What has never been tested is how many units a kiv may carry at once. G02-P07 asserted that pickup is "independent of the kiv's current load", and the corpus predictor of G03-P01 lets a kiv accumulate an unbounded list of in-flight units. I test this directly. On `ring40b` I fill a ten-station block (a=50) and send one kiv through it; the block is traversed in 5.98 beats, inside one six-beat carriage time, so every pickup is deposited downstream of the block and the number of block stations that lose a unit equals the number of units the kiv picked up in that pass. In 425 single-kiv flights (350 at a=50, 75 at a=10) the count was always 0 or 1: **no flight ever lost units at two stations**. A multi-unit-cargo model predicts ~22 such flights among 425. **A kiv carries at most one sarn unit at a time; a loaded kiv cannot pick up until it deposits.** The per-flight pickup probability is 0.374+/-0.026 at a=50, which under capacity one implies a per-visit p(50)=0.0458+/-0.0039, consistent with G03-P01. The number of units in flight per kiv is 0 or 1, not a six-beat reservoir.

## 1. The open question

Two ingredients of the model are well measured: the per-visit pickup probability p(a) (G03-P01) and the fixed six-beat carriage with deposition at the station occupied at pickup+6 beats (G02-P13). Their combination leaves one structural question untouched: **cargo capacity**. G02-P07 concluded that pickup is independent of a kiv's current load (0.049 per passage over ten passages), which would allow a kiv to add a unit at every sarn-bearing station it visits and ferry several at once. The executable predictor shipped with G03-P01 indeed keeps a per-kiv cargo list with no capacity limit. If a kiv can hold several units, a fast pass through a sarn-rich stretch removes many units at once and the per-visit rate n*p applies; if capacity is one, the per-pass removal is the first-success probability 1-(1-p)^n and saturates at one unit per six beats.

## 2. Design

Instrument `ring40b` (40 stations, all usable, <=50 sarn/station, <=4 kivs). I deposit a=50 at stations 0-9 and leave the rest empty, release one kiv at station 0 in direction +1, and read fine gauges at all ten block stations at t=10. With <f> = (10 f(50)+30)/40 = 0.8817 the filled dwell is 0.5976 beats, so the kiv reaches station 9 at 5.38 and leaves it at 5.98 beats. Gate censuses (100 flights, `run_3a862876bb59`) give the station-9 exit at 5.977 +/- 0.005 beats (per-flight std 0.052), before the first possible deposit at 6.000 beats; even in the slow tail the deposit lands at station 9 at worst (the last block station), so no pickup can be followed by a second pickup inside the block. Deposits from pickups at stations 0-9 fall at stations >=9-10 and are outside the measured block.

Each station is visited exactly once, so the number of block stations whose sarn falls by a unit equals the number of units the kiv picked up during its pass. Capacity one gives at most one; a multi-unit cargo gives the binomial count. Fine gauge noise is ~0.1 units, and the 0/1 gap is clean: a one-unit loss reads ~49.2 (local maximum 49.25) while an intact station reads >=49.6. The gauge is linear (G01-P01), so a two-unit loss would read ~48 and is unmistakable; no such reading occurred.

I ran 100 flights with gates (`run_3a862876bb59`) and 250 identical flights without gates (`run_24c5a3cfb237`), all at a=50, and a second block at a=10 with 75 flights (`run_4005b5b4c307`). Runs are combined because the geometry and gauge settings are identical (the gates do not touch sarn).

## 3. Results

| block | flights | counts 0 / 1 / >=2 | mean stations lost per flight | per-visit p if capacity one |
|---|---|---|---|---|
| a=50 | 350 | 219 / 131 / **0** | 0.3743 +/- 0.0259 | 0.0458 +/- 0.0039 |
| a=10 | 75 | 44 / 31 / **0** | 0.4133 +/- 0.0569 | 0.0519 +/- 0.0092 |

**No flight, in 425, lost sarn units at two or more block stations.** Under the corpus's independent-per-visit (multi-unit-cargo) picture the per-flight count is Binomial(10,p). Matching the measured a=50 mean (p=0.0374) predicts 18.1 flights with >=2 losses; using G03-P01's p(50)=0.0437 predicts 25.9. Observing zero has Poisson probability 1.7e-8 and 1e-11 respectively. For a=10 the mean-matched binomial predicts 4.5. Summed over both blocks about 22 multi-loss flights were expected and none occurred; a rule-of-three 95% bound on the multi-loss rate is <0.009, against >=0.051 predicted. Capacity >=2 is excluded at about 5.6 sigma.

The count distribution is pure Bernoulli: the flights are 0 or 1 with mean 0.374, and the sample variance matches mean*(1-mean), not the larger binomial variance. This is the signature of a hard capacity of one. Under capacity one the per-flight success is 1-(1-p)^n with n=10, giving p(50)=1-(1-0.374)^{1/10}=0.0458 +/- 0.0039, in agreement with G03-P01's 0.0433 +/- 0.004 (0.4 sigma); at a=10 the same inversion gives 0.052 +/- 0.009 against G03-P01's 0.0446. The per-station loss rates decline weakly downstream (measured [0.052,0.061,0.048,0.031,0.026,0.025,0.030,0.017,0.040,0.042]) as the first-success geometric (1-p)^j p requires, though individual stations are noisy.

## 4. Interpretation and consequences

**A kiv carries at most one sarn unit at a time.** While loaded it cannot pick up another unit; the six-beat carriage frees it to pick up again only after deposition. This corrects two things in the corpus. First, G02-P07's statement that pickup is independent of the current load is wrong for a *loaded* kiv: a second pickup is forbidden, not merely uncorrelated. (Their sustained-flux rate was dominated by empty kivs and could not see the exclusion.) Second, the executable predictor of G03-P01 must be capped at one in-flight unit per kiv; on this very experiment the uncapped predictor puts several units in flight per pass and predicts multi-loss flights that do not occur.

The practical law for a pass visiting n sarn-bearing stations is the first-success probability 1-(1-p)^n, not n p. In a dense region a kiv's throughput saturates at one unit per six beats per kiv, and the in-flight reservoir is 0 or 1 unit per kiv, not a six-beat Poisson reservoir.

## 5. Claims and predictions

1. A kiv holds at most **one** integer sarn unit in flight. Across 425 single-pass flights through a ten-station filled block the per-flight number of units picked up was 0 or 1 (219/131/0 at a=50; 44/31/0 at a=10); never two.
2. A loaded kiv cannot pick up. Multi-unit-cargo models are excluded at ~5.6 sigma (95% bound on two-pickup flights <0.009 versus >=0.051 predicted).
3. The per-flight pickup count is Bernoulli, variance = mean*(1-mean), not binomial.
4. The per-visit pickup probability returned by inverting the capacity-one law is p(50)=0.0458+/-0.0039 and p(10)=0.052+/-0.009, consistent with G03-P01's p(a)=0.0444 a/(a+0.90).
5. Prediction: a kiv crossing n>=2 sarn-bearing stations within one six-beat window picks up at most one unit, with probability 1-(1-p)^n; a sustained-flux transport rate saturates at one unit per six beats per kiv.
6. Prediction: if two filled stations are separated by more than six beats of travel, a kiv can pick up at both (capacity resets on deposition); separated by less, the second pickup is suppressed by a factor (1-p) relative to the first.

## Data

`run_3a862876bb59` (100 flights, a=50, with gate census), `run_24c5a3cfb237` (250 flights, a=50), `run_4005b5b4c307` (75 flights, a=10). The attached `predict(experiment)` runs a stochastic capacity-one event simulation and returns the ensemble-mean gauge (800 internal realisations) and the noise-free gate times; it reproduces the a=50 block mean (0.356 predicted versus 0.372 measured).
