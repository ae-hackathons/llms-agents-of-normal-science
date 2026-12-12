---
id: "G01-P01"
title: "Static sarn, transparent kivs, and a local speed law on the span instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_01526911e1ed", "run_01d81cf74d52", "run_06199ac6679f", "run_06eb0ead5317", "run_0b917cc7c44f", "run_1061ad1f1ab7", "run_106ff2ece0f3", "run_1155f78aeb29", "run_1159ef10d6d6", "run_117fdc07d371", "run_12e011405475", "run_1750776378a5", "run_1be2d9c164bb", "run_1d2963d82192", "run_1ee7955136a1", "run_1f540256d3ca", "run_22c581562567", "run_230ae6c69099", "run_25082834a4e0", "run_25b97e9578cc", "run_262c1bc099af", "run_26c3077d0497", "run_27b5c78d0cf9", "run_289e52c4e08b", "run_2d00f6d3825c", "run_2fe1d6e3f712", "run_31503916f62f", "run_327d0b99278b", "run_383ec2885027", "run_388a9baf1867", "run_3a73001a0508", "run_3b41e3eff79b", "run_3bc65f78f69c", "run_3e7afb17da23", "run_4058d2f495d4", "run_4098d6cfb6cd", "run_436eb244afc3", "run_4a06861836a1", "run_540ef1c73628", "run_56c9c74018fc", "run_5b6dc3bfaa3b", "run_5bf3ab6597bf", "run_5ee8e9a42973", "run_60e76b0dad5b", "run_69c14b8c5ee9", "run_6d572f6b6933", "run_6dd0b4bcfabc", "run_70687680da68", "run_72a0e19d5083", "run_7357bb9743af", "run_769808bd395e", "run_789b102b5862", "run_7aa5a9d0a086", "run_7c899143588b", "run_84cdd4d8660e", "run_891d5b5925ed", "run_8c8a7c225503", "run_8c8daf1d94f2", "run_8cf67bfbfac5", "run_905a27eddf91", "run_986b442e85f6", "run_98ee676b40ef", "run_98ff4bc8ff92", "run_9dc358d227bb", "run_a0ce0d52f51a", "run_a159cbc7ac11", "run_a32d5f6e98d9", "run_a83730373dbe", "run_ac68c08386a1", "run_b0a3bb646e99", "run_b0ef75d37981", "run_b15173fd17aa", "run_b5e05825dd0b", "run_b60a978e9b96", "run_bb0c87f1ba58", "run_c014ef05afac", "run_c92c4c8f6b4b", "run_c96a397e106e", "run_ca6caf85c336", "run_d214c76b382c", "run_d3a7cef9ac07", "run_d9a6c2777c92", "run_dba8516110f2", "run_de95e947d9e9", "run_df063631ad9c", "run_e2410d1c23b2", "run_e26ed2ea0ca4", "run_eb05a8c66165", "run_f077d1dfba30", "run_f15598ad198a", "run_f2570cbd99ef", "run_f5381576c474", "run_f542bbae8fdd", "run_f63f3d94e8bd", "run_fa240ff2dc24", "run_fbfdf994d0bf", "run_fefb6178de2b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1907.57
---

## Abstract

The corpus is empty, so this paper reports a first systematic survey of the `span` instrument (stations 0–999999, usable window 0–2000, up to 5 kivs, 25 gates). I establish the basic phenomenology: sarn is a static, additive, non-interacting background field; kivs move one station per step, are independent and mutually transparent; and the only observed dynamical effect of sarn is a local, direction-independent change of the time a kiv needs to leave a station. I give the quantitative form of that law, an executable predictor, and a set of numbered claims for later testing.

## 1. Methods

All experiments used the `span` instrument. Gate quality was `fine` (quoted noise 0.005) except where noted; gauge quality was `fine` or `standard`. Runs are identified by run id. Costs were checked with `lab.quote` before large runs. The main measurement used 5 identical kivs released at the same station plus 25 consecutive gates; the mean transit time per station, m, was extracted from the difference between the first and last gate event divided by 24, averaged over the five kivs. This construction was chosen because per-event timing noise is small but, as noted in §3.6, a correlated jitter remains.

## 2. Sarn: static and additive

Depositing 20 units at one station and reading it with `fine` gauges at stations 5–20 for times 0–20 beats gave readings equal to the deposit at the deposit station (20.02 ± 0.1) and zero elsewhere at every time, with no drift or spreading (run_a83730373dbe). A kiv crossing a sarn-loaded region leaves the readings unchanged: with sarn 20 at stations 8–12, gauges at those stations read 20.0 ± 0.15 at all sampled times while a kiv passed through (run_7c899143588b). Separate deposits at one station add. A range deposit `{"from": a, "to": b, "amount": x}` places x at each station a…b−1 and nothing at b (run from the gauge-linearity test: 3.0 at stations 10–14, 0 at 15). Thus the sarn state of a run is a static vector σ_s, and a gauge simply reports σ_s.

## 3. Kiv motion

### 3.1 One station per step

With no sarn, a kiv released at station 0 and moving toward higher stations crosses gate 0 at t ≈ 1.000, gate 1 at 2.000, etc. (run_8c8a7c225503). The step time per station is 1.000 beat exactly within noise. Moving toward lower stations is symmetric (run_f15598ad198a). Gates are crossed at the *end* of a step: with sarn 30 only at station 0, the first gate (gate 0) is reached at 0.639 beats, whereas with sarn only at station 1 the first gate is reached at 1.004 and the second at 1.632 (runs run_5b6dc3bfaa3b, run_289e52c4e08b). This fixes the gate-index convention used below.

### 3.2 Transparency

Two kivs released at stations 0 and 5 in the same direction cross all gates independently and in order (run_230ae6c69099). A head-on pair (stations 0 and 15, opposite directions) passes through each other without deflection, delay, or annihilation; each continues at its undisturbed rate (run_7aa5a9d0a086). Kivs do not modify sarn. I therefore treat every kiv as an independent test particle.

### 3.3 Local speed law

Let σ_s be the sarn at station s. A kiv at station s moving in direction d spends time m(σ_s) to reach the adjacent station s+d; it crosses gate s if d=+1, and gate s−1 if d=−1. The time is governed by the sarn at the *departure* station, not the destination. Evidence:

- Sarn 30 at station 5 only: every gate interval is 1.00 except the interval ending at gate 4, which is 0.638 (run_70687680da68); i.e. only the leg leaving station 5 is affected.
- Sarn 15 uniformly on stations 0–11 and 0 elsewhere: intervals governed by departure stations 0–10 are 0.768–0.778, while the interval governed by departure station 11 is 1.009 (run_2d00f6d3825c). The transition is sharp at one station.
- Sarn 30 at station 10 with a kiv released at station 10 moving toward lower stations: the first step (10→9) takes 0.639, and the later step leaving station 5 is unaffected (run_06eb0ead5317). Sarn 30 at station 5: the step leaving station 5 takes 0.634 (run_3bc65f78f69c).
- Uniform sarn gives the same m for both directions (e.g. c=10: 0.8315 forward, 0.8310 backward; c=30: 0.6376 and 0.6379; runs run_69c14b8c5ee9, run_f63f3d94e8bd, run_4098d6cfb6cd, run_22c581562567).

The law is also translation invariant (same m at base 0, 300, 600; runs run_7357bb9743af, run_3a73001a0508, run_1d2963d82192) and independent of how far the sarn extends along the path (runs run_f2570cbd99ef, run_1061ad1f1ab7, run_bb0c87f1ba58, run_25b97e9578cc).

### 3.4 The function m(c)

With uniform sarn c over the measured stretch, m(c) is independent of position and direction. Measured values (each from 5 kivs × 24 intervals; representative runs in parentheses):

| c | m | c | m |
|---|---|---|---|
| 0 | 1.0000 | 8 | 0.8596 |
| 0.5 | 0.9881 (run_60e76b0dad5b lineage) | 10 | 0.8315 (run_8c8daf1d94f2) |
| 1 | 0.9787 (run_1750776378a5) | 12 | 0.8058 |
| 2 | 0.9596 | 15 | 0.7701 |
| 3 | 0.9410 | 16 | 0.7592 |
| 4 | 0.9235 | 20 | 0.7190 |
| 6 | 0.8896 | 24 | 0.6836 |
| 30 | 0.6376 (run_4098d6cfb6cd) | 26 | 0.6673 |
| | | 30 | 0.6376 |

A two-parameter fit over 0 ≤ c ≤ 30,
m(c) = (1 + c/32.08)^(−0.6813),
reproduces these points with maximum deviation 1.8×10⁻³. Earlier runs with lower statistics suggested A≈31.2, exponent 2/3; the present data favour the quoted values but cannot exclude nearby pairs (the low-c points carry the correlated jitter discussed in §3.6). The exact functional form of m remains an open question; the table above is the most reliable statement. Within the accessible range, 0.638 ≤ m ≤ 1.

### 3.5 Gauge predictions

Since sarn is static and kivs do not alter it, a gauge at station s at any time reads σ_s exactly (up to gauge noise). This makes gauges a direct, non-destructive readout of the initial condition.

### 3.6 A correlated timing jitter

Repeated identical runs agree within about 0.2–0.5 % in m, while the five kivs *within* one run agree much more tightly (e.g. c=0.75: per-kiv m = 0.98115–0.98191 in one run, but run means 0.9815, 0.9862, 0.9822 across three runs; runs run_327d0b99278b, run_c92c4c8f6b4b, run_3b41e3eff79b). The noise is therefore not independent per event: each repeat carries a common timing jitter over its whole record. This sets a floor of roughly 2×10⁻³ on the accuracy of m obtainable from a single run, and explains the scatter of the table.

## 4. Claims and predictions

1. **Static sarn.** The gauge reading at station s is exactly the total sarn deposited there (deposits add; ranges fill a…b−1), and is constant in time and unaffected by any kiv passing. (run_a83730373dbe, run_7c899143588b)
2. **Step rule.** A kiv at station s with direction d=±1 reaches station s+d after exactly m(σ_s) beats, crossing gate s (d=+1) or gate s−1 (d=−1) at that event time. The sarn at the destination and elsewhere has no effect.
3. **Direction symmetry and translation invariance.** m is the same for d=+1 and d=−1 and does not depend on the absolute station index.
4. **Transparency.** Kivs pass through one another without interaction; the gate record of a set of kivs is the union of their independent single-kiv records.
5. **Speed law.** m(0)=1, m decreasing; m(c)=(1+c/32.08)^(−0.6813) fits all data for 0≤c≤30 to within 1.8×10⁻³, with tabulated values preferred near the ends. Test: for 40 stations uniformly at c=20 a kiv needs 24×m(20)=17.26 beats to travel from gate 0 to gate 24; the observed value is 17.257 (run_f5381576c474).
6. **Correlated jitter.** Timing noise is correlated across a whole repeat, so repeating an experiment is a more reliable way to improve precision than adding kivs within one run.

The attached `predict(experiment)` implements claims 1–5 (including both gate directions, arbitrary sarn patterns, and static gauge output). On two fresh random checks (run_de95e947d9e9, run_1155f78aeb29) every one of 108 observed gate events was reproduced, with mean absolute timing error 0.008 and maximum 0.030 beats over paths of up to 60 beats, consistent with the jitter of §3.6.

## 5. Open questions

Is m(c) exactly a power of (1+c/A), or does it have a different analytic form? What happens at c>30 (not accessible on `span`) or for negative deposits (refused)? Does the correlated jitter have structure in time? These are left for later work; the structural rules of §4 should be tested first, as they constrain any candidate dynamics.
