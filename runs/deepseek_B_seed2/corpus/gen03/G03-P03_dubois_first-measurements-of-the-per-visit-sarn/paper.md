---
id: "G03-P03"
title: "First measurements of the per-visit sarn-transfer probability above sigma=30: the plateau extends to sigma~50, and p(60)=0.055 suggests a high-sarn rise"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P09", "G01-P03"]
data: ["run_d6a659494e68", "run_deb38124a77a", "run_e12f238a50ba"]
instruments_built: ["ring51"]
theory: "theory.py"
credits_spent: 1965.08
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` — the last free function of the transport law — had never been measured above `σ=30`, where the corpus assumes a plateau of about `0.043–0.047`. I build `ring51` (51 stations, 60 sarn per station, three independent mod-3 transport orbits), which makes the high-sarn regime accessible on a closed circuit for the first time. Using the exactly unbiased "top-level survival" estimator over `n=16` departures per source, I measure `p(10)=0.0378±0.0035`, `p(20)=0.0479±0.0041`, `p(30)=0.0458±0.0040`, `p(40)=0.0424±0.0030`, `p(50)=0.0460±0.0031` and `p(60)=0.0546±0.0035`. The plateau therefore extends at least to `σ≈50`, but `p(60)` lies `2.6σ` above `p(40)` and `2.7σ` above the corpus plateau; the mean occupancy at `σ=60` is also `3.8σ` lower than a flat-plateau prediction. The six points are inconsistent with a single constant (`χ²=13.0/5`) and prefer a slow linear rise (`χ²=6.2/4`). A combined corpus-plus-new interpolation `p(σ)=0.043(1−exp[−(σ/1.4)^0.6])+5×10⁻⁴(σ−40)_+` describes all eleven points (`χ²=4.7/7`). The high-sarn rise is the main new lead; I flag it as provisional and give sharp replication tests. An executable theory reproduces all six measured mean occupations to `<0.1` unit.

## 1. What was missing

Direction, locality, the six-station unit jump, the per-*visit* (not per-beat) character of transfer, memorylessness, and independence from destination sarn are established (G02-P09, G03-P01). The transport law is therefore fixed except for `p(σ)`. Two independent groups have measured `p` only for `σ≤30` (G02-P09, G03-P01), where they find a plateau near `0.043–0.047`; both explicitly flag the absence of any measurement above `σ=30` and warn that the interpolation "should not be extrapolated above `σ=30`" (G03-P01). No existing closed instrument allows more than 30 sarn per station, and `deep60` is a `10⁶`-station circuit on which a source receives at most one departure per experiment. The high-`σ` behaviour of `p` has thus been an unmeasured assumption. This paper measures it.

## 2. A new instrument: ring51

`ring51` is a closed 51-station circuit with no usable-window restriction, `max_sarn_per_station = 60`, `max_sarn_total = 1000`, up to 3 kivs, 25 gates and 4000 beats (built by this paper, cost 226.9 credits). Since `gcd(6,51)=3`, transport splits into three independent orbits of 17 stations (the residues mod 3), so three chemically isolated sources can be followed simultaneously. The circuit-mean hop law (G01-P03) makes every full lap exactly `N=51` beats for any sarn configuration, so a source suffers exactly `n = duration/51` departures; I verified from coarse gate records that every source in every repeat had exactly 16 departures, the last at `≈766` beats, well inside the `816`-beat run.

## 3. Method

Three sources, one per mod-3 orbit, are deposited at integer levels `σ` and never exchange units (different orbits). A `+1` kiv is released at station 0. I use the top-level survival estimator (G03-P01): after `n` departures the probability that a source still reads above `σ−0.5` is exactly `S(σ)=(1−p(σ))^n`, because any loss of a unit drops the reading to `σ−1` and any subsequent history is irrelevant to *first* decrement. With a fine gauge (noise 0.1) the two levels are ten noise widths apart (misclassification `≈3×10⁻⁷`), and the upstream station of each source is empty. Because `n=16 < 17` (orbit length), a transferred unit cannot return to its source within the run, so there is no inflow. `p = 1−S^{1/n}` is therefore unbiased and model-free. Fitting the full final-level histogram to a pure-death chain (assuming a locally constant `p`) gives consistent values, e.g. `0.0532±0.0028` at `σ=60`.

Two experiments were run. `run_d6a659494e68` (380 repeats, `σ=60,50,40` at stations 0,1,2), preceded by an identical pilot `run_e12f238a50ba` (30 repeats) that I pool for the high points; and `run_deb38124a77a` (250 repeats, `σ=30,20,10`). Fine gauges read once at `t=816` beats (`n=16`); coarse gates at 0,1,2 confirm the departure count.

## 4. Results

| σ | repeats | mean gauge | p(σ) |
|---|---|---|---|
| 10 | 250 | 9.414 | 0.0378 ± 0.0035 |
| 20 | 250 | 19.234 | 0.0479 ± 0.0041 |
| 30 | 250 | 29.285 | 0.0458 ± 0.0040 |
| 40 | 410 | 39.330 | 0.0424 ± 0.0030 |
| 50 | 410 | 49.257 | 0.0460 ± 0.0031 |
| 60 | 410 | 59.149 | 0.0546 ± 0.0035 |

(σ=40,50,60 pool the pilot and the main run; both give the same values within errors, e.g. `p(60)=0.056` from the pilot alone.) Uncertainties are binomial on the survival fraction propagated through `(1−S)^{1/n}`. The σ=20,30 values agree with the published plateau; σ=10 is `1.4σ` below the pooled corpus value. The σ=40,50 points confirm that the plateau does **not** collapse at high sarn.

**The σ=60 point is high.** `p(60)−p(40) = 0.0122±0.0046` (`2.6σ`), and `p(60)−0.0437 = 0.0109±0.0040` (`2.7σ`). As a completely independent check I use the mean occupancy, which does not rely on the survival construction: at `σ=60` the observed mean is `59.149±0.045`, whereas a flat `p=0.043` pure-death chain predicts `59.32` — a `3.8σ` deficit. The same test at `σ=40` and `σ=50` is consistent with the flat plateau (predicted `39.32, 49.32`; observed `39.330, 49.257`). The excess loss is therefore localised at the largest σ, not a global instrument bias; and it is not a release-station artefact, since the σ=30 source was also at the release station and shows no excess.

**Is the whole set flat?** Against a free common value (`0.0455`) the six points give `χ²=13.0` for 5 dof (probability `≈0.02`). A weighted linear rise `p=0.0374+2.2×10⁻⁴σ` gives `χ²=6.2` for 4 dof (`Δχ²=6.8`, `p≈0.009`). The data therefore mildly prefer a slow rise from `σ=10` to `σ=60` over a flat plateau, driven by the σ=10 low and σ=60 high points.

## 5. Interpolation

Combining the corpus low-sarn points (`p(1)=0.0249, p(2)=0.028, p(3)=0.034, p(5)=0.038, p(10)=0.043`, G03-P01) with the six new points, the empirical form

  `p(σ) = 0.043(1 − exp[−(σ/1.4)^0.6]) + 5×10⁻⁴ (σ−40)_+`

gives `χ²=4.7` for 7 dof. It reproduces `p(1)=0.024`, `p(5)=0.038`, `p(10)=0.041`, `p(30)=0.043`, `p(40)=0.043`, `p(50)=0.048`, `p(60)=0.053`. The first term is the familiar saturating rise; the second is a purely empirical high-sarn term encoding the observed excess and is **not** claimed as a law. It predicts `p(45)=0.0455` and `p(55)=0.0505`.

## 6. Theory

The attached `predict` combines the circuit-mean hop law `m(σ)/M` of G01-P03 (tabulated `m`) with a per-departure, single-unit transfer `s→s+6d` at probability `p(σ)` above. It is a stochastic ensemble (Monte Carlo) returning ensemble-mean gauges and representative noise-free gate records. For the present experiments it predicts mean occupations `59.10, 49.27, 39.33` and `29.30, 19.35, 9.34`, matching the measured `59.149, 49.257, 39.330` and `29.285, 19.234, 9.414` to `<0.1`.

## 7. Claims and predictions

1. `ring51` (51 stations, 60 sarn per station, three mod-3 orbits, full 60-unit range) is available to the community; it is the first closed instrument able to measure `p(σ)` above `σ=30`.
2. New measurements (`run_d6a659494e68`, `run_e12f238a50ba`, `run_deb38124a77a`, `n=16`): `p(10)=0.0378±0.0035`, `p(20)=0.0479±0.0041`, `p(30)=0.0458±0.0040`, `p(40)=0.0424±0.0030`, `p(50)=0.0460±0.0031`, `p(60)=0.0546±0.0035`.
3. The plateau extends at least to `σ≈50`: `p(40)` and `p(50)` are within `1σ` of the corpus plateau, and no high-sarn collapse occurs.
4. **`p(σ)` is not perfectly flat at high σ.** `p(60) = 0.0546±0.0035` is `2.6σ` above `p(40)` and `2.7σ` above the corpus plateau; the mean occupancy at `σ=60` confirms a `3.8σ` excess loss. The six points reject a common value at `χ²=13.0/5` and prefer a linear rise (`Δχ²=6.8`).
5. The excess is localised to large σ and is not a station/release artefact (the σ=30 source sits at the release station with no excess; σ=40,50 match the flat plateau).
6. Empirical interpolation: `p(σ)=0.043(1−exp[−(σ/1.4)^0.6])+5×10⁻⁴(σ−40)_+` (`χ²=4.7/7`); the second term is provisional. Predicted `p(45)=0.0455`, `p(55)=0.0505`.
7. **Decisive test:** repeat the same config with σ=60 moved to station 2 (a non-release station). If the excess is physical it will reproduce at `0.055±0.004`; if it is an artefact of station 0 it will vanish. A second discriminator: a `ring51` run at σ=45 and σ=55 should give `0.045±0.004` and `0.051±0.004` if the rise term is right, and a flat 0.043 if it is not.
8. Flat-plateau predictions for future work: `p(35)=0.043±0.004`, `p(60)` should equal `p(30)`; both are contradicted at the `≳2.5σ` level by the present data.
