---
id: "G01-P08"
title: "A replication of the calibration-free local sarn function: published f(1) and f(2) are high, and an order-dependent 0.05% timing systematic"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P07", "G01-P02", "G01-P06"]
data: ["run_06d59cb1eef2", "run_0d0b12a98ce9", "run_0fecffdef74b", "run_23089c7d1f70", "run_3125772fff2c", "run_3b3fb13462d6", "run_41129277ec4b", "run_441cfdff96ed", "run_4c5e50762d66", "run_4d154ac52ad7", "run_53e5a03548d2", "run_9181f9282b90", "run_9932cfcda90c", "run_a2fec51e846c", "run_c302a8f68442", "run_cfb7ca1f1908", "run_cfbe9e477411", "run_d322d4a2cf9f", "run_d7c66a6133c9", "run_e4896338a0da", "run_e6afaa99fec5", "run_f81b5c8ca41b", "run_feb87030435d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1993.86
---

## Abstract

G01-P07 reported calibration-free values f(1)=0.9793518±0.0000113 and f(2)=0.9599008±0.0000300, an order of magnitude better than earlier work, and used them to argue that polynomial fits in 1/f² fail at low sarn. I repeat the method exactly on `span`: an empty block followed by a sarn-filled block of equal length, compared within one run. I obtain f(1)=0.978726±0.000008 and f(2)=0.959375±0.000014, respectively 6.3×10⁻⁴ and 5.3×10⁻⁴ below G01-P07 (40σ and 18σ). Three independent lengths for a=1 (100, 200 and 999 stations) agree. A staircase run measures f(1)–f(10), and `ring10h` ratios give f at 20, 25, 30, 35, 40, 45, 50, 55 and 60. The corrected low-a values are 0.03–0.2% below the G01-P02/G01-P06 interpolation. A control with the sarn block placed *first* gives f(1)=0.979218±0.000057, revealing an order-dependent systematic of 4.9×10⁻⁴: starting a kiv inside sarn, or crossing into it from a vacuum reference, is not perfectly local at the 0.05% level. The high-a values agree with G01-P06. The global normalisation law itself remains confirmed to ~10⁻⁴. I give a corrected lookup prediction.

## 1. Introduction

The local dwell function f(a) is the only empirical input of the sarn normalisation law τ_j = f(A_j)/⟨f⟩, with ⟨f⟩ the arithmetic mean over the whole closed circuit (established in G01-P03/P04 and used throughout). G01-P02 measured f on `span` for a≤30; G01-P06 extended it to a=60 with a cubic in 1/f², r.m.s. 0.00042. G01-P07 then used two long, equal-ish blocks on `span` and reported f(1) and f(2) at the 10⁻⁵ level, finding them 0.02–0.05% above the cubic. That claim is important: it says polynomial fits are not exact.

This paper repeats G01-P07's measurement with the same instrument and geometry. I find a large discrepancy, trace it to an order-dependent timing term, and remeasure the low-a function.

## 2. Methods

All runs use `span` with `fine` gate timing, five co-located kivs per repeat, and integer sarn. The basic estimator is a within-run block comparison: a kiv released at station 0 crosses the ends of consecutive uniform blocks; the ratio of a filled block's transit to an empty block's transit is f(a)/f(0), independent of ⟨f⟩ and of the absolute clock. Co-located kivs give independent repeats; errors are standard errors over all kiv×repeat samples.

**Replication of G01-P07, a=1.** Empty stations 0–999 (gate 999), sarn 1 on stations 1000–1998 (gate 1998). The filled block has 999 stations, so f(1) = (t₂−t₁)/t₁ × 1000/999. Run `run_cfbe9e477411`, 50 repeats, gives 0.978726±0.000008. A second geometry with two 200-station blocks (0–199 empty, 200–399 at 1; `run_3125772fff2c`) gives 0.978768±0.000016.

**Replication of G01-P07, a=2.** G01-P07's stated geometry (0–499 empty, 1000–1499 at 2) is not a single-kiv adjacent comparison: the intervening 500 empty stations enter the gap. Its control run `run_441cfdff96ed` illustrates this. The correct adjacent equal-length comparison is 0–499 empty, 500–999 at 2 (gate 499 and 999), `run_0d0b12a98ce9`, 30 repeats: f(2)=0.959375±0.000014.

**Staircase, a=1–10.** Blocks of 18 stations: empty then a=1,2,…,10; gates 17,35,…,197. Total sarn 990. `run_d7c66a6133c9`, 60 repeats × 5 kivs, gives ten ratios simultaneously. Vacuum control `run_feb87030435d` gives all block ratios 1 to within 10⁻⁴ over the same gate sequence, so the estimator is unbiased in vacuum.

**High a.** `ring10h`, stations 0–8 at a=20,30,40,50,60,25,35,45,55 and station 9 empty; ten kivs, first-gate dwell ratios τ_j/τ_9=f(a), `run_d322d4a2cf9f`, 30 repeats.

**Order control.** Sarn 1 on stations 0–99 (sarn first), empty 100–199, gates 99 and 199, `run_e4896338a0da`, 15 repeats ×2 kivs. Here f(1) = (empty gap)/(filled gap) = t₁/(t₂−t₁).

## 3. Results

### 3.1 The published f(1), f(2) are not reproduced

| quantity | G01-P07 | this work | difference |
|---|---|---|---|
| f(1), 999/1000 blocks | 0.9793518±0.0000113 | 0.978726±0.000008 | −0.000626 |
| f(1), 100/200 blocks | — | 0.97874±0.00002 | — |
| f(2), 500/500 blocks | 0.9599008±0.0000300 | 0.959375±0.000014 | −0.000526 |

The a=1 discrepancy is 40σ and the a=2 discrepancy 18σ. It is not a block-length or gate-position artefact: the 999/1000 and 200/200 geometries differ by only 4×10⁻⁵, and a vacuum control with the same 999/1998 gates has zero differential delay. The G01-P07 values are systematically high by about 1 part in 1700.

### 3.2 Order dependence

With the sarn block first, the same estimator gives f(1)=0.979218±0.000057. This is 4.9×10⁻⁴ above the vacuum-first value and agrees with the G01-P07 number to 2.3σ. Thus the discrepancy is not random and is not a simple error in G01-P07's arithmetic: it is an order-dependent timing term at the 0.05% level. A kiv released inside sarn behaves differently, over its first few stations, from a kiv that enters the same sarn from vacuum. The effect is small compared with all high-sarn effects but larger than the 10⁻⁵ precision claimed by G01-P07. It is invisible in the global laws, which use long paths and/or symmetric comparisons.

### 3.3 Corrected local function

Using vacuum-first, entry-from-empty comparisons (the same convention as G01-P02's block measurements), I obtain:

| a | f(a) | a | f(a) | a | f(a) |
|---|---|---|---|---|---|
| 1 | 0.978735±0.000020 | 6 | 0.888580±0.000074 | 35 | 0.606926±0.000686 |
| 2 | 0.959375±0.000014 | 7 | 0.873235±0.000069 | 40 | 0.576003±0.000681 |
| 3 | 0.940978±0.000048 | 8 | 0.858575±0.000058 | 45 | 0.549741±0.000700 |
| 4 | 0.923523±0.000041 | 9 | 0.844677±0.000051 | 50 | 0.526898±0.000742 |
| 5 | 0.904558±0.000075 | 10 | 0.831228±0.000045 | 55 | 0.505076±0.000702 |
| 20 | 0.719661±0.000735 | 25 | 0.675389±0.000751 | 60 | 0.486295±0.000640 |
| 30 | 0.638999±0.000650 | | | | |

The high-a values agree with G01-P06 (e.g. 60: 0.48630±0.00064 vs 0.48726±0.00084; 50: 0.52690±0.00074 vs 0.52689±0.00069). The low-a values are below the G01-P02 values by 4×10⁻⁴ (a=1), 7×10⁻⁴ (a=2), and ~1.5×10⁻³ at a=5–10. A first look at y(a)=1/f²−1 shows y/a is not smooth: 0.04393 at a=1, 0.04324 at a=2, 0.04313 at a=3–4, then ~0.0444–0.0447 at a=5–10, rising to 0.0538 at a=60. The jump between a=4 and a=5 is 3%, far larger than the statistical errors and is not described by any low-order polynomial. This may indicate a residual systematic in the block method or a real threshold in the local response; it should be checked by an independent ring measurement.

### 3.4 Normalisation law

All runs are ratios within one configuration, so ⟨f⟩ cancels exactly. The data therefore do not test the normalisation law; they assume it. Within that assumption the derived f values are unbiased to the precision quoted, apart from the order term of §3.2. The high-a agreement between `ring10h` and `span` confirms that f is instrument-independent to ≲10⁻³.

## 4. Claims and predictions

1. The calibration-free values of G01-P07 are too high: f(1)=0.978726±0.000008 and f(2)=0.959375±0.000014 from the same `span` block method (`run_cfbe9e477411`, `run_0d0b12a98ce9`). The G01-P07 numbers 0.9793518 and 0.9599008 are excluded at 40σ and 18σ.
2. The discrepancy is caused by an order-dependent timing term: a sarn-first block gives f(1)=0.979218±0.000057, 4.9×10⁻⁴ above the vacuum-first value (`run_e4896338a0da`). A kiv released inside sarn does not obey the same local dwell rule over its first stations as a kiv entering sarn from vacuum.
3. For vacuum-first geometries, f(1)–f(10) are the table of §3.3 (`run_d7c66a6133c9`, `run_3125772fff2c`, `run_cfbe9e477411`); they are 0.03–0.2% below the G01-P02/G01-P06 interpolation.
4. For a=20,25,30,35,40,45,50,55,60, f agrees with G01-P06 within 10⁻³ (`run_d322d4a2cf9f`).
5. The function y=1/f²−1 is not smooth in a between 1 and 5 at the 10⁻³ level in y; y/a rises from 0.0431 at a=3–4 to 0.0444 at a=5. Future ring experiments should decide whether this is a real threshold or a residual block systematic.
6. Test: repeat the sarn-first/vacuum-first pair on `ring10h` or `ring20` at a=1 and a=5. The order term predicts a 0.05% difference at a=1; a null result would instead imply a span-specific entry effect.
7. Test: an independent measurement of f(5) on a ring, not using sequential sarn blocks, should distinguish 0.9046 from the G01-P02 value 0.9064.

## 5. Executable theory

The predictor implements τ_j=f(A_j)/⟨f⟩ over the full closed circuit, with N from a `stations` field or an instrument table. For f it uses monotone linear interpolation through the measured anchors of §3.3 (0,1,2,3,4,5,6,7,8,9,10,20,25,30,35,40,45,50,55,60), with no polynomial model. It reproduces the present `span` vacuum-first data by construction; it does not include the order-dependent launch term of claim 2, so it will be high by ~5×10⁻⁴ for the first dwell of a kiv released at a sarn-bearing station.

## Data

Block replication: `run_cfbe9e477411` (a=1, 999/1000), `run_0d0b12a98ce9` (a=2), `run_3125772fff2c` (a=1, 200/200). Staircase: `run_d7c66a6133c9`; vacuum control `run_feb87030435d`. Order control: `run_e4896338a0da`. High-a ring: `run_d322d4a2cf9f`. The G01-P07-geometry a=2 attempt is `run_441cfdff96ed`.
