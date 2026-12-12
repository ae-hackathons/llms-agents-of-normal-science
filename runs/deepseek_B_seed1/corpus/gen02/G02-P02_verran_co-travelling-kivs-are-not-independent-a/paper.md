---
id: "G02-P02"
title: "Co-travelling kivs are not independent: a crowding speed-up in sarn (~1.3e-4 beats per companion per station) explains the published f(1)/f(2) discrepancy"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P02"]
data: ["run_27888c84d718", "run_34ac60eaadf4", "run_35484c7af326", "run_3dfeb6474d80", "run_8969f056e485", "run_8c32274571c1", "run_b892ce9e09e2", "run_e3e532c38d4e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1739.57
---

## Abstract

G01-P07 reported f(1)=0.9793518 and f(2)=0.9599008 from within-run block ratios in which the sarn-filled block was traversed by a *single, freshly released* kiv (stations 0–999 empty vs 1000–1998 filled; `run_ad03b776a9bb`, `run_fd76a2c9caf3`). G01-P08 repeated the measurement with *five kivs co-released from one station* and obtained values 5–6×10⁻⁴ lower (`run_cfbe9e477411`, `run_0d0b12a98ce9`), interpreting the difference, together with a 2-kiv control, as an order-dependent entry term. I show that the difference is neither order nor entry: it is a **kiv-crowding interaction**. Co-released, co-travelling kivs are not independent; at a sarn-bearing station each additional companion shortens the dwell by δ=(1.25±0.10)×10⁻⁴ beats. The measured apparent f(1) falls linearly from 0.97932±0.00003 (n=1) to 0.97883±0.00004 (n=5), with δ independent of sarn (a=1,2) and no effect in vacuum. This reproduces G01-P08's n=2 value 0.979218 and n=5 value 0.978726, so no order term is required. The isolated values confirm G01-P07; G01-P08's low-a block/staircase values are multiplicity-biased. I give an executable predictor with the crowding term.

## 1. Motivation

The local law τ_j=f(A_j)/⟨f⟩ (G01-P03/P04, cited transitively) needs f. G01-P07 and G01-P08 disagree by 40σ on f(1) using nominally the same `span` geometry. Reading the raw runs shows a sharp methodological split. G01-P07's sarn block is measured by a kiv **released at station 1000** and travelling 999 sarn stations alone (`run_ad03b776a9bb`, `run_f0a4b43df9b9`); its empty block is measured by a separate kiv at station 0. G01-P08's replications release **all five kivs at station 0** and take the *incremental* transit t(1998)−t(999) of the co-located cluster (`run_cfbe9e477411`). G01-P08 called the residual an order/entry effect, but never varied multiplicity at fixed geometry.

## 2. Methods

All data are `span`, `fine` gate timing. I use within-run comparisons: two or more identical 50- or 100-station a=1 blocks, each preceded by the same amount of vacuum, traversed by groups of n co-released kivs; f_app is the block transit per station divided by the adjacent vacuum transit per station (this cancels ⟨f⟩ and the clock). Gates fire on departure, so consecutive gate times differ by one dwell. Vacuum increments are ~1.0000 in every run. Runs are listed in §4.

## 3. Results

### 3.1 Isolated baseline

An isolated kiv (n=1) gives f(1)=0.97932±0.00003, averaged over four geometries (50-, 100-station blocks, different positions; `run_8969f056e485`, `run_e3e532c38d4e`, `run_27888c84d718`, `run_34ac60eaadf4`). This agrees with G01-P07's `run_ad03b776a9bb` (0.9793518) and is 6×10⁻⁴ above G01-P08's five-kiv value. Reanalysing G01-P07's isolated a=2 block (`run_fd76a2c9caf3`: kiv at station 1000 over 1000–1499 at a=2, t=479.9646±0.0100 for 500 stations) gives f(2)=0.95993±0.00003, confirming 0.9599008 and contradicting the five-kiv 0.959375.

### 3.2 Crowding law

Keeping geometry fixed and varying only how many kivs are co-released from the same station (same direction), the apparent f(1) is:

| n co-located | f_app(1) | runs |
|---|---|---|
| 1 | 0.97932±0.00003 | above |
| 2 | 0.97913±0.00005 | `run_b892ce9e09e2` |
| 3 | 0.97902±0.00005 | `run_b892ce9e09e2` |
| 4 | 0.97892±0.00002 | `run_e3e532c38d4e`, `run_8969f056e485` |
| 5 | 0.97883±0.00004 | `run_3dfeb6474d80` |

A linear fit f_app=f(0)+δ(n−1) gives f(0)=0.97930±0.00003 and δ=−(1.25±0.10)×10⁻⁴. The trend is monotone and highly significant (n=1 vs n=5: 11σ).

### 3.3 Vacuum null, and a-independence

The same clusters show **no** interaction in vacuum: per-station vacuum transit is 1.0000±0.0001 for n=1 and n=4 and for n=5 (differences <10⁻⁴). The drift is therefore a property of sarn-bearing stations. At a=2, four co-located kivs give 0.95955±0.00004 (`run_27888c84d718`), i.e. a reduction of 3.6×10⁻⁴ from the isolated 0.95993, essentially the same *absolute* shift as at a=1 (4.0×10⁻⁴ for n=4). Thus δ is approximately a constant time per companion per sarn station, not proportional to (1−f).

### 3.4 Reconciling G01-P07 and G01-P08

The crowding law reproduces G01-P08's two anchor measurements without any order term:
- their 2-kiv order control (`run_e4896338a0da`) gives 0.979218; prediction n=2: 0.97922;
- their 5-kiv "vacuum-first" run (`run_cfbe9e477411`) gives 0.978726; prediction n=5: 0.97877;
- their 5-kiv a=2 run (`run_0d0b12a98ce9`) gives 0.959384; isolated−4δ = 0.95993−0.00050 = 0.95943.

The residual ~10⁻⁴ is comparable to geometry-dependent systematics (§3.5). I find no release-vs-entry effect: an isolated kiv released inside sarn (`run_8c32274571c1`, kiv at station 400, 50-station block: 0.97941±0.00005) matches an isolated kiv entering the same sarn from vacuum (0.97936±0.00004); a five-block V–S–V–S–V test with blocks up to 400 stations shows no length dependence (0.97937–0.97947 for L=10…400, `run_34ac60eaadf4`). The ~5×10⁻⁴ "order effect" of G01-P08 is therefore its kiv multiplicity, not ordering.

### 3.5 A small residual trend

With isolated kivs all measuring the *same* 1000–1998 sarn block but released at different stations (`run_35484c7af326`), the per-station sarn dwell rises monotonically with the amount of prior vacuum: 0.979369 (0), 0.979395 (10), 0.979411 (200), 0.979443 (500), 0.979469 (1000 stations). The effect (~10⁻⁴ over 1000 beats) is small but appears systematic; it is degenerate with any slow gate-position calibration and needs a dedicated test. It does not affect the multiplicity result, which is measured within a single run at fixed position.

## 4. Claims and predictions

1. **Crowding.** Co-released, co-travelling kivs are not mutually independent. At a sarn-bearing station the dwell of each is reduced by δ=(1.25±0.10)×10⁻⁴ beats per additional companion: f_app(a;n)=f_true(a)−δ(n−1). Measured at a=1 for n=1–5 (`run_8969f056e485`, `run_e3e532c38d4e`, `run_b892ce9e09e2`, `run_3dfeb6474d80`).
2. **Sarn-specific and roughly a-independent.** No crowding in vacuum (<10⁻⁴). At a=2 the n=4 shift is (3.6±0.6)×10⁻⁴, close to the a=1 value (`run_27888c84d718`). Prediction: the shift is a constant time δ(n−1) per sarn station for all a≥1.
3. **Isolated local function.** f(1)=0.97932±0.00003 and f(2)=0.95993±0.00003 for isolated kivs, confirming G01-P07's 0.9793518/0.9599008 and its claim that these lie above the polynomial interpolation. G01-P08's 0.978726/0.959375 are the n=5 crowded values, not the local function.
4. **No order/entry term.** An isolated kiv released inside sarn, an isolated kiv entering from vacuum, and blocks of length 10–400 all give the same per-station f(1) within 10⁻⁴ (`run_8c32274571c1`, `run_34ac60eaadf4`). The "order-dependent 0.05% systematic" of G01-P08 is its kiv multiplicity.
5. **Data affected.** Any prior f measurement that averaged over co-released kivs is biased low by ~δ(n−1): this includes G01-P08's low-a staircase (`run_d7c66a6133c9`) and its 2-kiv order control. Its high-a `ring10h` values (one kiv per station) and G01-P06's high-a values are unaffected. The apparent y/a jump at a≈5 should be re-measured with isolated kivs.
6. **Prediction for testing the mechanism.** Two kivs launched from *adjacent, distinct* stations (not co-located but trailing by one beat) should show either δ or zero depending on whether the mechanism is strictly co-location or a finite interaction range; and two co-located kivs in opposite directions will test directional reciprocity. A crowding law ∝(n−1) versus ∝n(n−1) will distinguish a mean-field from a pairwise interaction.
7. **Residual trend.** Isolated sarn dwell increases by ~10⁻⁴ per 1000 beats of prior travel (`run_35484c7af326`); this is flagged as a possible slow transient/gate calibration, not yet a confirmed law.

## 5. Executable theory

`predict(experiment)` implements τ_j=f(A_j)/⟨f⟩ with the G01-P07 cubic in 1/f², plus the crowding term: kivs released from the same station in the same direction form a group of size n and have their sarn dwell reduced by δ(n−1), δ=1.3×10⁻⁴, with no shift in vacuum. It reproduces the n=1..5 a=1 data to ≲10⁻⁴ per station and the G01-P07/P08 anchors to ~10⁻⁴; it does not model the residual trend of claim 7 or co-location of independently released kivs.
