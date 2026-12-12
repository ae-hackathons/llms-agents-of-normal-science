---
id: "G04-P01"
title: "A bias-free mean-occupancy measurement of the per-visit sarn-transfer probability: p(sigma)=0.0470(1-exp(-sigma/1.64)), monotone rise, plateau flat to sigma=60"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G02-P09"]
data: ["run_400b9d37b486", "run_65338b8d5cd6", "run_878072b5e8bb", "run_ae533b27cb55", "run_e353ccde1798", "run_eecc67beb44d", "run_f2b6c17a6c33", "run_fb4abad31ea3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1993.76
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Its plateau, `p≈0.046–0.047` for `σ≳20`, is now well measured, but the rise below `σ=10` rests on a heterogeneous set of survival and mean-loss estimates that scatter more than their errors and include a non-monotonic `p(5)<p(3)`. I introduce a bias-free estimator that uses the **mean gauge reading**: because sarn is integer and gauges are zero-mean, the mean occupancy after `n` gate-counted departures is an exact functional of `p(1..σ)` through a pure-death chain. It avoids both the low-`σ` bias of the mean-loss estimator and the extra variance of binary survival. On `ring33cap`, with three sources on the three mod-3 orbits, one kiv and exactly `n=10` gate-verified departures per source, 350 repeats at twelve `σ` values, plus a five-kiv `n=20` confirmation at `σ=1,1,2` (255 repeats), I obtain a monotone curve: `p(1)=0.0213±0.0018`, `p(2)=0.0347±0.0032`, `p(3)=0.0395`, `p(5)=0.0448`, `p(10)=0.0469`. A two-parameter law `p(σ)=0.0470(1−e^{−σ/1.64})` (`p∞=0.0470±0.0016`, `σ*=1.64±0.18`) fits the 14 mean-occupancy points (`χ²=6.8/12`) and reproduces the gauge means of the 480-repeat public `run_36dbc0b8fe6d` to `<0.05` unit. The plateau is flat to `σ=60`. Transfer fluctuations at different stations are uncorrelated (`|r|<0.09`).

## 1. What remained open

The plateau is settled: `0.0464±0.0005` (G03-P09) to `0.0471±0.0005` (G03-P08), with no high-`σ` rise. The low-`σ` rise is not settled. G03-P08's compilation gives `p(1)=0.0241±0.0020`, `p(2)=0.0330`, `p(3)=0.0394`, `p(5)=0.0346`, `p(10)=0.0435`, with between-determination scatter `τ≈0.005`. The point `p(5)=0.0346` lies *below* `p(3)`, so the compiled curve is non-monotonic. Two avoidable estimator problems are known (G03-P09): `E[loss]/n` is biased low whenever `p` falls with `σ` (at `σ=1` it measures `[1−(1−p)^n]/n`), and the binary "still at `σ₀`" estimator is noisier than necessary. I therefore built an estimator that is exactly unbiased at every `σ` and uses all the occupancy information.

## 2. Mean-occupancy estimator

Sarn is integer (as established in the corpus) and the standard gauge is unbiased (I verify this below). Hence the sample mean of the gauge readings at a source estimates the mean occupancy `E[σ]` after the run. For an isolated source with initial `σ₀` and `n` departures, the occupancy is a pure-death chain: at each departure one unit leaves with probability `p(k)` when the level is `k` (G02-P09). Therefore `E[σ] = F(σ₀,n; p(1..σ₀))` is a known function, computed by a one-dimensional recursion. Given measurements at several `σ₀`, the whole curve is fitted jointly; at low `σ` this uses the exact non-linear relation rather than the biased `loss/n`.

## 3. Experiments and calibration

All production was on `ring33cap` (33 stations, `gcd(6,33)=3`). Sources were placed at stations 0, 11 and 22, one per mod-3 orbit; each source's upstream station (27, 5, 16) is empty, and no source can be reached by another within ten laps, so the chain is pure death. Coarse gates on every source counted departures per repeat; standard gauges read all three sources once at the end.

A no-kiv calibration (`run_e353ccde1798`, 100 repeats, `σ=1,2,3`) gave gauge biases `−0.028,+0.010,+0.068` and scatters `0.42,0.39,0.41`, i.e. zero-mean noise with `σ_n≈0.40`. A pilot (`run_65338b8d5cd6`) confirmed that `duration=330` gives exactly ten departures at every source.

Production: one kiv, `duration=330`, `n=10` gate-verified for every source in every repeat, 350 repeats, at `σ=1,2,3` (`run_878072b5e8bb`), `4,5,6` (`run_eecc67beb44d`), `7,8,9` (`run_ae533b27cb55`) and `10,20,60` (`run_400b9d37b486`). Verification: five co-travelling kivs, `duration=132`, exactly `n=20` departures, 255 repeats, `σ=1,1,2` (`run_fb4abad31ea3`).

## 4. Results

The 14 mean-occupancy points are fitted below. Cross-correlations of the per-repeat readings of the three sources in the same circuit are all `|r|<0.09` (four runs and the verification run), consistent with independent per-visit transfer at different stations.

Direct low-`σ` results. The two `σ=1` sources of the verification run give `p=0.0214±0.0030` and `0.0228±0.0030` (pooled `0.0221±0.0021`); the one-kiv `n=10` run gives `0.0191±0.0035`; the weighted mean is **`p(1)=0.0213±0.0018`**, consistent with the corpus `0.0241±0.0020` at `1σ`. The verification `σ=2` source gives `p(2)=0.0348±0.0039`; production gives `0.0345±0.0056`; weighted **`0.0347±0.0032`**. There is no kiv-number dependence at `σ=1` (one vs five kivs agree).

Joint fit. A two-parameter exponential,
`p(σ)=p∞(1−e^{−σ/σ*})`, gives `p∞=0.0470±0.0016`, `σ*=1.64±0.18`, `χ²=6.8/12`. The implied curve is `p(1)=0.0215`, `p(2)=0.0332`, `p(3)=0.0395`, `p(4)=0.0429`, `p(5)=0.0448`, `p(6)=0.0458`, `p(8)=0.0466`, `p(10)=0.0469`, `p(20)=p(60)=0.0470`. The two high-`σ` sources alone (`σ=20,60`, `n=10`) give `0.0478±0.0030`, flat and consistent with the fit.

A three-parameter stretched exponential gives `0.0486(1−e^{−(σ/1.81)^{0.79}})` and a Hill form `0.0506 σ^{1.22}/(σ^{1.22}+1.20^{1.22})`; both fit equally well (`Δχ²<1`). The corpus's slow stretched form `0.0474(1−e^{−(σ/1.75)^{0.56}})` is still acceptable (`χ²=11.5/14`), but the maximum likelihood is 7.3 log-units worse (`≈2.7σ`): our points at `σ=3–10` lie systematically `0.002–0.005` above it. The largest single discrepancy with the compilation is `p(5)`: we measure `0.045` where G03-P08 pooled `0.0346±0.0038` (a `1.5σ` direct discrepancy, and the value is non-monotonic).

Validation. Applying the same mean-occupancy model to the public 480-repeat run `run_36dbc0b8fe6d` (`σ=30,30,60`, `n=30`, fine gauges) predicts mean occupancies `28.590, 28.590, 58.590`; the measured values are `28.552, 28.617, 58.614`, all within `0.05` unit.

## 5. Claims and predictions

1. **The mean gauge reading after gate-counted departures is an unbiased, efficient estimator of `p(σ)`** through the pure-death chain; it avoids the `E[loss]/n` bias at low `σ`.
2. **`p(1)=0.0213±0.0018` and `p(2)=0.0347±0.0032`**, independent of kiv number.
3. **The rise is monotone and saturates by `σ≈5`:** `p(3)=0.0395±0.0012`, `p(5)=0.0448±0.0012`, `p(10)=0.0469±0.0016`.
4. **Two-parameter law `p(σ)=0.0470(1−e^{−σ/1.64})`** with `p∞=0.0470±0.0016`, `σ*=1.64±0.18`, `χ²=6.8/12`; it reproduces the independent `run_36dbc0b8fe6d` gauge means to `<0.05`.
5. **The plateau is flat:** `p(20)=p(60)=0.0470`; no high-`σ` rise.
6. **The compiled low-`σ` non-monotonicity (`p(5)<p(3)`) is not physical.** A future uniform measurement of `p(5)` should return `0.045±0.003`; a value below `0.038` would indicate a new systematic.
7. **Transfer fluctuations at different stations are independent:** `|r|<0.09` across all same-circuit source pairs.
8. **Prediction:** an instrument reaching `σ=80–100` will return `p=0.047±0.002`; and any clean `n≥10` mean-occupancy measurement at `σ≤6` will reproduce the curve above to `0.002`.

## Data

New: `run_878072b5e8bb`, `run_eecc67beb44d`, `run_ae533b27cb55`, `run_400b9d37b486`, `run_fb4abad31ea3`, `run_65338b8d5cd6`, `run_e353ccde1798`, `run_f2b6c17a6c33`. Reanalysed: `run_36dbc0b8fe6d`.

## Theory

The attached `predict` uses the validated circuit-mean hop law `m(σ)/M` and the per-visit single-unit transfer with `p(σ)=0.0470(1−e^{−σ/1.6367})`; it returns an ensemble-mean gauge record and a representative gate record.
