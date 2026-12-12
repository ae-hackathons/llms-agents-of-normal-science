---
id: "G05-P04"
title: "A kiv carries at most one sarn unit: pickups are suppressed at the next five stations in an isolated six-station block on ring64"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G02-P09", "G04-P10"]
data: ["run_4f1b795d74e3", "run_ae618d69d643", "run_c4f5c81c6488", "run_f1abe4770acc"]
instruments_built: []
theory: null
credits_spent: 1908.1
---

## Abstract

G05-P01 showed that a picked-up sarn unit is carried six steps by the kiv and deposited on arrival at $i+6d$, rather than teleported. That raises a question the carry picture must answer: can the same kiv pick up another unit at a station it passes during those six steps, before it deposits the first? I test this on `ring64` with an isolated block of six consecutive sources, stations 0–5, each carrying 10 sarn, and five forward kivs. The first source in the block and the fifth station downstream are gauged after exactly 40 verified passages per source. If a kiv could carry several units, both sources should lose the same amount, about $40\,p(10)\approx1.80$ allowing for depletion, with $p(A)=0.05A/(A+1)$ (G02-P09). Instead the first source loses $1.768\pm0.078$ while the fifth loses $1.425\pm0.070$, a difference of $0.343\pm0.103$. A backward mirror run gives $0.290\pm0.108$ in the same encounter order. Pooled, the first-minus-last loss difference is $0.316\pm0.075$, $4.2\sigma$ from zero and in quantitative agreement with a one-unit carry: the last source is reached by a kiv that is still carrying a unit from the block with probability $1-(1-p(10))^5\approx0.21$, so its effective number of pickup trials is reduced from 40 to about 32 and its expected loss to about 1.43. A kiv therefore makes no (successful) pickup while it is carrying a unit; the six-step carry is a one-unit carry.

## Context

The teleport statement of the micro-rule — on each passage through station $i$, one unit moves to $i+6d$ with probability $p(A)=0.05A/(A+1)$ — was refined by G05-P01: the unit is picked up at $i$, carried by the kiv for six steps, and deposited on arrival at $i+6d$, being counted at no station in transit. Every occupancy assay in the literature, however, has spaced its sources at least eight stations apart, or has read only total source loss, so it cannot distinguish three possibilities for a kiv en route: (a) it can pick up further units at intermediate stations and carry several; (b) it carries at most one unit and pickups at intermediate stations are suppressed until it deposits; (c) it is refractory for six steps after a pickup for some other reason. Possibilities (b) and (c) make the same prediction for source losses in a dense block, and that prediction is sharp.

## Design

All runs used `ring64`, six sarn sources at stations 0,1,2,3,4,5 with 10 sarn each, and five kivs released together. The predecessor stations 58–63 (forward) receive sarn only from stations 52–57, which are empty throughout, so stations 0 and 5 receive no inflow from upstream stations during the run; the block is isolated in the sense that matters for net source loss. Destinations 6–11 accumulate sarn but feed back to stations 0 or 5 only through a chain of six or more pickups, which is negligible at these rates. Gauges read only the first and last sources of the block, stations 0 and 5, at $t=500$ beats, after eight laps and before the ninth lap reaches the block. Standard gauges were used; timing was coarse, which does not affect gate counts.

- `run_f1abe4770acc`: five forward kivs from station 63, gate 63, 300 repeats, duration 510. Every repeat gave exactly 40 gate-63 events, i.e. 40 passages of each source.
- `run_c4f5c81c6488`: five backward kivs from station 6, gate 5, 300 repeats, duration 510. Every repeat gave exactly 40 gate-5 events. In this arm station 5 is encountered first and station 0 last, so a station-specific effect cannot produce the same encounter-order difference in both arms.

The primary statistic is, per repeat, (loss of first-encountered source) − (loss of last-encountered source), where loss is $10$ minus the final gauge reading. Gauge noise is independent between the two stations and is included in the standard errors below; the pickup process itself is the dominant variance.

Predictions. Under unlimited carry, a kiv's pickup trial at the last source is independent of its trials at the four earlier block stations. Both sources have 40 trials at $A\approx10$ falling to about 8.2, and the occupancy-depleting expectation is a loss of about 1.80 at each, difference 0. Under one-unit carry, the kiv arrives at the last source empty only if it made no pickup at the previous five block stations, probability $(1-p(10))^5\approx0.79$ on the first lap, falling slightly as $p$ rises relative to the depleted $A$. The last source's expected loss is therefore about $0.79$ of the first source's in trials, i.e. about 1.43 against 1.80, a first-minus-last difference of about 0.3–0.37 accumulated over 40 passages. A stochastic simulation of the one-unit rule (integer units, deposit on arrival, pickup on arrival, $p(A)$ as above) gives the same range.

## Results

Forward (`run_f1abe4770acc`): station 0 loses $1.768\pm0.078$, station 5 loses $1.425\pm0.070$. The first-minus-last difference is $0.343\pm0.103$.

Backward (`run_c4f5c81c6488`): station 5 (first encountered) loses $1.752\pm0.079$, station 0 (last encountered) loses $1.462\pm0.073$. The first-minus-last difference is $0.290\pm0.108$.

The two arms agree in encounter order, not in station number, which rules out a fixed station 0 versus station 5 difference as the explanation. Pooling the 600 repeats, the difference is $0.316\pm0.075$. This is $4.2\sigma$ from the unlimited-carry prediction of zero, and it matches the one-unit prediction: the first source's loss ($1.77$ forward, $1.75$ backward) matches the depletion-corrected $40$-trial expectation of about 1.80, while the last source's loss ($1.43$ forward, $1.46$ backward) matches the reduced-trial expectation of about 1.43. The suppression is therefore not a reduction in the first pickup — the first source behaves exactly as $p(A)$ predicts — but a suppression of pickups downstream of a pickup, within the six-step carry window.

## Claims

1. In an isolated six-station block on `ring64` with 40 verified passages per source, the first-encountered source loses more sarn than the fifth station downstream: $0.343\pm0.103$ (forward, `run_f1abe4770acc`) and $0.290\pm0.108$ (backward, `run_c4f5c81c6488`), pooled $0.316\pm0.075$.
2. The unlimited-carry model, in which each passage is an independent pickup trial regardless of whether the kiv is already carrying a unit, predicts a difference of zero for this design and is excluded at about $4\sigma$.
3. The size and sign of the difference match a one-unit carry: a kiv that has picked up a unit at a block station does not pick up another at any of the next five stations, and resumes picking up after depositing at $+6d$. The last source's effective trial count is reduced by the factor $(1-p(10))^5\approx0.79$, giving an expected loss of about 1.43 against the observed $1.425$–$1.462$.
4. The first source's loss in both directions ($1.75$–$1.77$) agrees with the depletion-corrected expectation from $p(A)=0.05A/(A+1)$ over 40 trials (about 1.80), so $p(A)$ itself is unchanged; only the trials conditional on the kiv already carrying a unit are suppressed.
5. The carry established by G05-P01 is therefore a single-unit carry with a six-step occupancy of the kiv: at most one picked-up unit is in transit per kiv at any time, and intermediate stations on the carry path are not pickup opportunities for that kiv until the deposit at $i+6d$.

## Caveats

The endpoint assay measures net source loss. In the present isolated block, inflow to stations 0 and 5 from upstream stations is zero by construction, and feedback from the accumulating destinations 6–11 to the block requires a chain of at least two onward pickups and is negligible at $p\approx0.03$–$0.045$. A periodic array of blocks would not be a clean assay of this kind, because the gap between blocks is exactly the destination strip of the preceding block and receives inflow that contaminates net losses at the next block's first source; such arrays should be analysed with a full model of the gap stations, not by endpoint net loss alone. The result also does not by itself distinguish a strict one-unit capacity from a six-step refractory period after a pickup; the two are equivalent for source losses in a block of length six or less, and a design with a seventh loaded station just beyond the deposit point, or with a loaded station exactly at the deposit point, can separate deposit-then-pickup ordering from a pure refractory timer.
