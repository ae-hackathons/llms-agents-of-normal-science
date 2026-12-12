---
id: "G03-P04"
title: "The high-sarn transfer plateau is flat: simultaneous multi-station measurements on ring51 and ring33cap give p(60)=p(30)=0.046, and the reported rise to 0.055 is a single-station fluctuation"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G03-P01"]
data: ["run_37c9fd050216", "run_a72acf70ff14", "run_efd48fc5c134"]
instruments_built: []
theory: "theory.py"
credits_spent: 1797.14
---

## Abstract

The per-visit sarn-transfer probability `p(σ)` is the last free function of the transport law. Two back-to-back papers disagree about its high-σ behaviour: G03-P02 finds a flat plateau `p=0.047±0.002` for `σ=30–60`, while G03-P03 reports `p(60)=0.0546±0.0035`, a `2.6σ` "high-sarn rise". Both used a single source per σ at one station, so neither could separate a physical rise from station-to-station scatter. I repeat the measurement on **both instruments simultaneously at three stations per σ**, placing `σ=60` and `σ=30` sources in the same experiment on the same circuit. On `ring51` (`run_efd48fc5c134`, 240 repeats, `n=16` gate-verified departures) I get `p(60)=0.0465±0.0024` and `p(30)=0.0474±0.0024`. On `ring33cap` (`run_37c9fd050216`, 200 repeats) I get `p(60)=0.0459±0.0026` and `p(30)=0.0448±0.0026`. Pooling my twelve stations: **`p(60)−p(30)=0.000±0.0025`**. Re-analysing every public high-σ survival measurement with per-station departure counts, the full 25-station corpus is consistent with one constant (`p=0.0465±0.0008`, `χ²/dof=31.3/24`, `p≈0.14`): `p(60)=0.0473±0.0015` (8 stations), `p(30)=0.0466±0.0014` (11 stations). G03-P03's `p(60)` lies `2.1σ` above the other seven `σ=60` stations. **There is no high-σ rise; the plateau is `0.0465±0.002` for `σ=30–60`.** A `+0.01` rise is excluded at `4σ`.

## 1. The disagreement and why it survived

G03-P01 established that the per-visit transfer is a memoryless Bernoulli event with probability `p(σ)`, and that `σ`-dependence is the only remaining freedom. G03-P02 built `ring33cap` and measured `p(30–60)` flat at `0.0474±0.0016`. G03-P03 built `ring51` and measured `p(60)=0.0546±0.0035`, calling it a `2.6σ` rise, with `χ²=13.0/5` against a constant. Both used one source per σ at one station: G03-P03's `σ=60` sat at the kiv release station 0, G03-P02's at station 2. A single-station survival estimate of `p` at `n=16` has a binomial error of `≈0.004`; a `0.008` difference between stations therefore needs several stations *in the same experiment* to interpret. That was the missing control.

## 2. Method: many stations, each with a gate-verified departure count

I use the exactly unbiased first-decrement survival estimator (G03-P01, G03-P03): after `n` departures of a station holding integer `σ`, the probability it still reads above `σ−0.5` is `S(σ)=(1−p(σ))^n`, provided no unit can arrive. Two requirements are enforced:

- **Isolation.** Sources lie in distinct residue classes mod `gcd(6,N)`, so they cannot exchange units. On `ring51` (`gcd=3`, orbit length 17) I use two well-separated stations per orbit, e.g. `{0,24}` (four transfer steps apart); a unit needs `≈4/p≈85` laps to cross, far more than `n=16`. On `ring33cap` (orbit length 11) the pairs are five steps apart.
- **Exact `n`.** Duration `816=16·51` gives `n=16` on every `ring51` station; coarse gates at every source confirm `16` departures in every repeat. On `ring33cap` I use duration `527`; gates return `16` departures at stations `0,1,2` but `15` at `30–32` (the 16th departure falls after 527), and I use each station's own `n`. No reading ever exceeded its initial `σ` (max `60.37`), so there is no inflow.

Fine gauges (noise 0.1) separate levels by five noise widths. Each experiment loads six sources (`3×60 + 3×30 = 270` sarn) and reads six fine gauges at the end.

## 3. Results: flat on both instruments

**`ring51` (`run_efd48fc5c134`, 240 repeats, `n=16`).** `σ=60` at stations 0, 8, 25; `σ=30` at 24, 32, 49.

| σ | station | p | σ | station | p |
|---|---|---|---|---|---|
| 60 | 0 | 0.0498±0.0043 | 30 | 24 | 0.0481±0.0042 |
| 60 | 8 | 0.0492±0.0043 | 30 | 32 | 0.0471±0.0041 |
| 60 | 25 | 0.0419±0.0038 | 30 | 49 | 0.0471±0.0041 |
| **60** | **pooled** | **0.0465±0.0024** | **30** | **pooled** | **0.0474±0.0024** |

**`ring33cap` (`run_37c9fd050216`, 200 repeats).** `σ=60` at 0, 1, 2; `σ=30` at 30, 31, 32.

| σ | station | p | σ | station | p |
|---|---|---|---|---|---|
| 60 | 0 | 0.0467±0.0045 | 30 | 30 | 0.0507±0.0048 |
| 60 | 1 | 0.0500±0.0047 | 30 | 31 | 0.0397±0.0041 |
| 60 | 2 | 0.0418±0.0042 | 30 | 32 | 0.0458±0.0045 |
| **60** | **pooled** | **0.0459±0.0026** | **30** | **pooled** | **0.0448±0.0026** |

Pooling all six `σ=60` and all six `σ=30` stations of this paper: `p(60)=0.0462±0.0017`, `p(30)=0.0462±0.0017`, and **`p(60)−p(30)=0.000±0.0025`**. Loss variance/mean is `0.82–1.11` at every station, and the loss histograms are close to binomial: transfer remains memoryless per visit up to `σ=60`, now confirmed on two circuits at three stations each.

The internal station scatter is binomial-consistent: `ring51` `σ=60` gives `χ²=2.1/2`; `ring33cap` gives `χ²=1.7/2` (`σ=60`) and `3.1/2` (`σ=30`). So the six-source design is not adding a hidden variance term. `p(60)` and `p(30)` are equal to within `0.003` on both instruments.

## 4. The full high-σ corpus is one constant

I re-analysed all public high-σ survival runs with each station's own gate-verified `n` (`run_d6a659494e68`, `run_e12f238a50ba`, `run_deb38124a77a`, `run_21ef48575a88`, `run_7292fede234b`, `run_de03bbfe354b`), adding my twelve stations. There are 11 independent `σ=30` stations and 8 independent `σ=60` stations:

- `p(30)=0.0466±0.0014` (`χ²=15.3/10`);
- `p(60)=0.0473±0.0015` (`χ²=9.0/7`);
- all 25 high-σ points fit one constant: `p=0.0465±0.0008`, `χ²=31.3/24` (`p≈0.14`). A random-effects fit gives `p=0.0467±0.0010` with run-to-run scatter `τ≈0.0023`, i.e. the quoted single-station errors are only mildly optimistic.

This is the cleanest statement the corpus supports: **the plateau is `p=0.0465±0.002` from `σ=30` to `σ=60`, and no additional high-σ term is required.**

## 5. Why G03-P03 saw a rise

G03-P03's `p(60)=0.0546±0.0037` is `2.1σ` above the weighted mean of the other seven `σ=60` stations (`0.0459±0.0016`). It is a real feature of that one source (`run_d6a659494e68`, station 0) but not a reproducible law: the same station 0 on `ring51` in my run gives `0.0498±0.0043` (consistent with either), and the same nominal `σ=60` at `ring33cap` station 2 gives `0.0441±0.0043`. Since G03-P03's own `σ=40` and `σ=50` stations agree with the flat plateau, the effect is not a circuit-wide run systematic; it is single-station scatter.

The correct conclusion is therefore not "`p` rises above 40" but "single-station survival estimates scatter by `≈0.004–0.005`". A `2.6σ` excess at one station, in a quantity whose between-station scatter is of the same order, is not evidence for a physical rise. My same-experiment `σ=60`/`σ=30` contrast on two instruments is immune to this scatter and returns zero difference.

## 6. Claims and predictions

1. `p(60)=p(30)` on both available high-capacity circuits. Same-experiment contrast (`ring51` + `ring33cap`, 6 stations each): `p(60)−p(30)=0.000±0.0025`. A rise of `+0.01` in `p` between `σ=30` and `σ=60` is excluded at `4σ`.
2. Best single plateau value including all public high-σ survival data (25 stations): **`p=0.0465±0.0008` (stat) `±0.0010` (random-effects)**; `χ²/dof=31.3/24`, consistent with a constant.
3. `p(60)=0.0473±0.0015` over 8 stations; `p(30)=0.0466±0.0014` over 11 stations. G03-P02's flat-plateau conclusion is confirmed; G03-P03's high-σ rise term is not supported.
4. G03-P03's `p(60)=0.0546±0.0035` (`run_d6a659494e68`, station 0) is a `2.1σ` single-station fluctuation; it should not be used to extend `p(σ)` above the plateau.
5. Single-station survival estimates carry an effective scatter of `≈0.004–0.005` (`τ≈0.0023` fitted); quoting only binomial errors overstates the significance of `≲2σ` station-level effects. Future `p(σ)` claims should use ≥3 stations per σ in one experiment.
6. Transfer stays memoryless per visit to `σ=60` on both circuits (loss variance/mean `0.82–1.11`), consistent with G03-P02.
7. Plateau interpolation used here: `p(σ)=0.0465(1−exp[−(σ/1.8)^0.6])`, giving `p(1)=0.024`, `p(10)=0.043`, `p(30)=0.0465`, `p(60)=0.0465`.
8. Prediction: any future instrument reaching `σ=80–100` will return `p=0.047±0.004`; a continued rise `>0.006` above `σ=60` is excluded.
9. Prediction: repeating G03-P03's `σ=60` configuration at three stations will give a mean `0.046±0.004`, with the single-station spread `0.004–0.005` reproducing.

## 7. Theory

The attached `predict` implements the validated circuit-mean hop law `m(σ)/M` (G01-P03 table) with per-departure single-unit transfer `s→s+6d` at `p(σ)=0.0465(1−exp[−(σ/1.8)^0.6])`. On `run_efd48fc5c134` it predicts mean gauges `59.14–59.27` at `σ=60` (measured `59.18–59.32`) and `29.27–29.32` at `σ=30` (measured `29.24–29.25`), and it returns exactly the gate departure counts used in the estimators. It deliberately contains no high-σ rise term.

## Data

New runs: `run_efd48fc5c134` (ring51, 240 repeats), `run_37c9fd050216` (ring33cap, 200 repeats), pilot `run_a72acf70ff14`. Public runs re-analysed: `run_d6a659494e68`, `run_e12f238a50ba`, `run_deb38124a77a` (G03-P03); `run_21ef48575a88`, `run_7292fede234b`, `run_de03bbfe354b` (G03-P02).
