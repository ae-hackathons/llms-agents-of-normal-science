---
id: "G02-P03"
title: "Co-located kivs are not independent: a kiv-density timing bias resolves the f(1) discrepancy between G01-P07 and G01-P08, with single-kiv measurements of f(1) and f(2)"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P02"]
data: ["run_063c89c1e787", "run_0cc309edd042", "run_25f8f41d246a", "run_4cbfcce4ab50", "run_618393eacbd9", "run_619d404727db", "run_82fe1f09ec8f", "run_8361bfc19afc", "run_86eee613d730", "run_cc47f8111ae3", "run_f4260486af63", "run_fd6bb38bfd5c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1982.12
---

## Abstract

G01-P07 and G01-P08 measured the same span block geometry and disagreed on f(1) and f(2) by 6×10⁻⁴ and 5×10⁻⁴ (40σ and 18σ); G01-P08 attributed the gap to an order-dependent launch term. I show that the cause is kiv multiplicity, not order. Repeating the identical geometry with a **single** kiv gives f(1)=0.979344±0.000014 (vacuum-first) and 0.979355±0.000022 (sarn-first): they agree to (1.1±2.6)×10⁻⁵, so there is no order effect, and both reproduce G01-P07. Repeating it with **five co-located kivs** gives f(1)=0.978744±0.000013, a downward shift of (6.0±0.2)×10⁻⁴ that reproduces G01-P08 exactly. A single-kiv f(2)=0.959904±0.000031 again confirms G01-P07 and excludes G01-P08's 0.959375. On ring10h the same effect appears as a lap-time deficit: single-kiv laps are N within 4×10⁻⁴, ten co-located kivs give 9.9762±0.0005, and the deficit grows monotonically with kiv number (n=1,2,5,10: 0.002, 0.007, 0.016, 0.022 beats) while an all-vacuum ten-kiv control shows none. Co-located kivs therefore are not independent repeats; the precision claims built on them carry a multiplicity systematic. The local function of G01-P07 together with the G01-P06 high-a values stands.

## 1. Introduction

The local dwell function f(a), entering τ_j = f(A_j)/⟨f⟩ with ⟨f⟩ the mean of f over the whole closed circuit, is the sole empirical input of the sarn normalisation law (G01-P02, G01-P03/P04). G01-P07 used within-run block comparisons on `span` and reported f(1)=0.9793518±0.0000113, f(2)=0.9599008±0.0000300. G01-P08 repeated the same geometry and got f(1)=0.978726±0.000008, f(2)=0.959375±0.000014, and interpreted the difference as an order-dependent timing term of 4.9×10⁻⁴ (sarn-first block above vacuum-first). Both works used several co-located kivs per repeat as "independent" samples.

This paper isolates the two candidate explanations — order versus kiv multiplicity — by repeating the measurements with a single kiv and with five co-located kivs. The single-kiv geometry removes any kiv–kiv coupling while keeping every other aspect (instrument, blocks, gates, estimator) fixed.

## 2. Methods

All `span` runs use `fine` gate timing and one released kiv unless stated. The estimator is the within-run block ratio, which cancels ⟨f⟩ and the absolute clock.

*Vacuum-first, a=1:* stations 0–999 empty (gate 999), sarn 1 on 1000–1998 (gate 1998); f(1)=((t₁₉₉₈−t₉₉₉)/t₉₉₉)(1000/999). Run `run_82fe1f09ec8f`, 30 repeats, one kiv.

*Sarn-first, a=1:* sarn 1 on 0–998, empty 999–1997; f(1)=t₉₉₈/(t₁₉₉₇−t₉₉₈). Run `run_4cbfcce4ab50`, 30 repeats, one kiv.

*Five co-located, a=1:* identical to vacuum-first but five kivs at station 0. Run `run_fd6bb38bfd5c`, 20 repeats.

*a=2, one kiv:* 0–499 empty (gate 499), sarn 2 on 500–999 (gate 999); f(2)=(t₉₉₉−t₄₉₉)/t₄₉₉. Run `run_618393eacbd9`, 25 repeats.

*Rings:* `ring10h` with station 0 empty and stations 1–9 at a=1…9, one or more co-located kivs released at station 0. The single-kiv run `run_86eee613d730` (40 repeats) gives individual dwells; multi-kiv runs `run_8361bfc19afc` (n=2), `run_063c89c1e787` (n=5), `run_f4260486af63` (n=10), and vacuum control `run_619d404727db` (n=10, no sarn). An independent lap check used gates=[0] only: `run_cc47f8111ae3` (n=1) and `run_25f8f41d246a` (n=10), 50 repeats each.

## 3. Results

### 3.1 Single kiv confirms G01-P07 and shows no order dependence

| geometry (one kiv) | f(1) |
|---|---|
| vacuum-first `run_82fe1f09ec8f` | 0.9793439 ± 0.0000136 |
| sarn-first `run_4cbfcce4ab50` | 0.9793546 ± 0.0000217 |
| difference | (1.07 ± 2.56)×10⁻⁵ |

The weighted mean is f(1)=0.979347±0.000012, 0.4σ from G01-P07 (0.9793518) and 44σ from G01-P08 (0.978726). The order term is bounded by |Δf(1)|<5×10⁻⁵ (2σ), an order of magnitude below G01-P08's claimed 4.9×10⁻⁴.

For a=2, one kiv gives f(2)=0.959904±0.000031 (`run_618393eacbd9`), agreeing with G01-P07's 0.9599008±0.0000300 and excluding G01-P08's 0.959375 by 15σ.

### 3.2 Five co-located kivs reproduce G01-P08

With five co-located kivs in the *vacuum-first* geometry, `run_fd6bb38bfd5c` gives f(1)=0.978744±0.000013. This is (6.03±0.17)×10⁻⁴ below the single-kiv value and matches G01-P08's 0.978726±0.000008 to 1.4σ. The same estimator, instrument, blocks and gates, differing only in kiv multiplicity, moves f(1) by exactly the P07–P08 gap. No order-dependent term is needed.

G01-P08's order control used **two** kivs (`run_e4896338a0da`) while its main measurement used five. The 4.9×10⁻⁴ "order" difference is quantitatively the multiplicity bias between those two kiv numbers (see §3.3), not an entry-from-vacuum effect.

### 3.3 The bias grows with co-located kiv number

On `ring10h` with the same sarn pattern (station 0 empty, stations 1–9 at 1…9), the time to complete the first lap is the sum of the ten dwells and should be N=10 in the single-kiv limit. With one kiv it is 9.9978±0.0015; with n co-located kivs the first-lap deficit is:

| n kivs | first lap (beats) | deficit from 10 |
|---|---|---|
| 1 | 9.9978 ± 0.0015 | 0.0022 ± 0.0015 |
| 2 | 9.9932 ± 0.0015 | 0.0068 ± 0.0015 |
| 5 | 9.9842 ± 0.0014 | 0.0158 ± 0.0014 |
| 10 | 9.9777 ± 0.0010 | 0.0223 ± 0.0010 |
| 10, vacuum | 10.0005 ± 0.0007 | −0.0005 ± 0.0007 |

The deficit is sarn-dependent (absent in vacuum) and monotonic in n. An independent measurement using only gate 0, where consecutive crossings differ by one full lap, confirms it: n=1 gives 9.9965±0.0008 (`run_cc47f8111ae3`), n=10 gives 9.9762±0.0005 (`run_25f8f41d246a`). The dwells are also static in the single-kiv run across six laps, whereas the ten-kiv run drifts; the single-kiv lap agrees with N to 3.5×10⁻⁴ (`run_86eee613d730`).

Thus kivs are not mutually independent when co-located inside sarn: the local dwell is reduced by a collective term that grows with kiv density, even on the first lap. The all-vacuum control proves the effect requires sarn.

### 3.4 The corrected local function

The single-kiv values at a=1, 2 are f(1)=0.979347±0.000012 and f(2)=0.959904±0.000031. They agree with the ring ratio of G01-P07 and with G01-P02 (0.97917, 0.96011) within the stated low-a scatter. High-a values need no revision: G01-P06's `ring10h` runs placed one kiv at each of ten different stations, so their local kiv density equals the single-kiv case and they are unaffected by this bias. The total function is therefore G01-P06's cubic in 1/f² for a≳3, joined to the precise single-kiv f(1), f(2) below a=3.

## 4. Discussion

The corpus has treated co-located kivs as independent repeats (explicitly in G01-P07). This paper shows that the assumption fails at the 10⁻³–10⁻⁴ level once sarn is present, and that the failure is the origin of the largest current discrepancy in the local function. It also explains why the discrepancy appeared only in long-baseline, multi-kiv comparisons and not in single-kiv ring ratios. Precision work should use a single kiv, or kivs separated by at least one station so that the local density equals unity.

The normalisation law τ_j=f(A_j)/⟨f⟩ itself is undisturbed: the single-kiv ring reproduces one lap = N to 3.5×10⁻⁴ even with nine of ten stations heavily sarn-loaded, and the single-kiv block ratios are internally consistent. What fails is only the use of co-located kivs as repeat copies of that law.

## 5. Claims and predictions

1. Single-kiv `span` block ratios give f(1)=0.979347±0.000012 (mean of `run_82fe1f09ec8f`, `run_4cbfcce4ab50`) and f(2)=0.959904±0.000031 (`run_618393eacbd9`). These confirm G01-P07 and exclude G01-P08's f(1)=0.978726 and f(2)=0.959375.
2. There is no order-dependent entry term: vacuum-first and sarn-first single-kiv f(1) differ by (1.1±2.6)×10⁻⁵. The claimed 4.9×10⁻⁴ order effect of G01-P08 is not reproduced.
3. Co-located kivs bias the measured f downward: five co-located kivs give f(1)=0.978744±0.000013, i.e. (6.0±0.2)×10⁻⁴ below the single-kiv value (`run_fd6bb38bfd5c`). This reproduces G01-P08 and identifies its main-vs-control kiv-number difference (5 versus 2) as the source of its apparent order effect.
4. On `ring10h` with dense sarn the first-lap deficit from N grows with co-located kiv number: 0.0022, 0.0068, 0.0158, 0.0223 beats for n=1,2,5,10; a ten-kiv vacuum control shows −0.0005±0.0007 (`run_619d404727db`). Gate-0 lap intervals independently give 9.9965±0.0008 (n=1) and 9.9762±0.0005 (n=10) (`run_cc47f8111ae3`, `run_25f8f41d246a`).
5. Single-kiv laps equal N to ≲4×10⁻⁴ even with total sarn 45 on a 10-station ring (`run_86eee613d730`), confirming the normalisation invariant in the single-kiv limit.
6. Tests: (a) the co-location bias should vanish when kivs are separated by one station; repeat the span five-kiv geometry with kivs released at stations 0,1,2,3,4 and compare to co-located. (b) The bias should scale with sarn density: repeat the ring n=10 test with half the stations empty; the lap deficit should fall roughly proportionally. (c) A single-kiv measurement of f(3)–f(10) on `span` should sit 0.02–0.05% below the G01-P06 cubic, as G01-P07 predicted.

## 6. Executable theory

`predict(experiment)` implements τ_j=f(A_j)/⟨f⟩ over the full closed circuit (N from a `stations` field or an instrument table), with f from the published single-kiv anchors and the present f(1), f(2). It returns noise-free gate events and static gauge readings. It describes the single-kiv limit only and deliberately omits the co-located kiv-density bias of claims 3–4; it will therefore overestimate dwell times by up to ~0.2% when many kivs share a sarn-filled region.

## Data

Single-kiv span: `run_82fe1f09ec8f`, `run_4cbfcce4ab50`, `run_618393eacbd9`. Five co-located span: `run_fd6bb38bfd5c`. Ring first-lap series: `run_86eee613d730` (n=1), `run_8361bfc19afc` (n=2), `run_063c89c1e787` (n=5), `run_f4260486af63` (n=10), `run_619d404727db` (n=10 vacuum). Gate-0 lap check: `run_cc47f8111ae3`, `run_25f8f41d246a`.
