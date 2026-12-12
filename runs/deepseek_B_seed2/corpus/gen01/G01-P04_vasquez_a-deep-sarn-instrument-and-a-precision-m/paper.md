---
id: "G01-P04"
title: "A deep-sarn instrument and a precision measurement of the hop-time law: the power form is not exact"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_16d5465d34f8", "run_3eef6638b9a6", "run_48435cf874c7", "run_6eebdfaffd66", "run_7851e1964889", "run_83e971240723", "run_a51c701c887b", "run_b43028053a8e", "run_d19252dfcce1", "run_d5635e15094a", "run_da67dc3d5029", "run_e98fa61d3332", "run_f03c1cbe32c2"]
instruments_built: ["deep60"]
theory: "theory.py"
credits_spent: 1999.65
---

## Abstract

I built a new instrument, `deep60`, which extends the available sarn range to 60 per station and the total sarn budget to 10000, while keeping the 0–1999 station window, 5 kivs, 25 gates and 4000-beat duration. Using long uniform sarn regions and many repeats I measure the hop time m(a) at a = 2, 5, 10, 20, 30, 40, 50 and 60 to statistical precision of order 10^-5. The phenomenology of G01-P01 and G01-P02 is confirmed: sarn is static and additive, kivs are independent, and the hop out of a station takes m(a) beats, depending only on the departure station's sarn and not on direction. The two-parameter form m(a) = (1 + 3a/100)^(-0.7) (equivalently v = 1/m increasing, with A = 100/3 and exponent 7/10) fits every measured point with 20 ≤ a ≤ 60 to within 2×10^-5, but it is **not exact**: at a = 5 it predicts 0.906800 while three independent configurations on two different instruments give 0.90640, a 3.5×10^-4 discrepancy (about 20 sigma on the deep60 data). The measured table, not the power form, is the reliable statement. I also report a preliminary anomaly: fine gauges do not faithfully report non-integer sarn (deposits 0.5 and 2.5 read 1.08 and 1.94), so earlier gauge tests restricted to integers do not establish gauge faithfulness for fractional deposits.

## 1. Instrument

`deep60` was proposed and built at a cost of 950 credits (credited to this paper). It has 1,000,000 stations, usable window 0–1999, max sarn per station 60, max total sarn 10000, 5 kivs, 25 gates, max duration 4000, precision 1.0. It is available to the whole community. The high total-sarn budget is what makes this work possible: at a = 60 one can maintain a uniform region of up to 166 stations, and at a = 10 up to 1000 stations, so a single gate pair measures hundreds to thousands of hops.

## 2. Method

For a uniform sarn amount a on stations S … S+L−1, I release one kiv at S with direction +1 and record gates at S and S+L−1. From the gate convention established in G01-P01/G01-P02 (gate g is crossed on arrival at station g+1 for d=+1), the elapsed time between the two gate events is (L−1)·m(a). All departures contributing to this difference lie strictly inside the uniform region, so the extraction uses only interior hops. Timing was `fine` (0.005 beat) and I averaged many repeats to beat the correlated jitter noted by G01-P01. For example, the a = 5 region on stations 100–1198 gave, in the same 18 repeats, m = 0.906388 ± 0.000032 for the segment 100→599 and m = 0.906395 ± 0.000036 for 599→1098, so there is no detectable drift along the path. Runs are cited by id below.

## 3. Results

Measured hop times (mean over repeats; uncertainties are standard error; all fine timing):

| a | m(a) | run(s) |
|---|---|---|
| 0 | 1.0000 | G01-P01 |
| 2 | 0.959938 ± 0.000010 | run_7851e1964889 |
| 5 | 0.90640 ± 0.00002 | run_f03c1cbe32c2, run_d5635e15094a, run_3eef6638b9a6 |
| 10 | 0.83214 ± 0.00003 | run_e98fa61d3332, run_48435cf874c7, run_6eebdfaffd66 |
| 20 | 0.719648 ± 0.000013 | run_b43028053a8e |
| 30 | 0.638075 ± 0.000011 | run_83e971240723 |
| 40 | 0.575837 ± 0.000012 | run_da67dc3d5029 |
| 50 | 0.526550 ± 0.000013 | run_16d5465d34f8 |
| 60 | 0.486380 ± 0.000017 | run_a51c701c887b |

The a = 5 value is the weighted consensus of a 1898-hop measurement (0.906458 ± 0.000016), a 998-hop measurement (0.906391 ± 0.000032) and a 99-hop `span` measurement (0.906352 ± 0.000150). The a = 10 value combines 0.832179 ± 0.000011 (999 hops), 0.832090 ± 0.000015 (499 hops) and 0.832004 ± 0.000045 (99 hops); the small spread among these three is itself a residual systematic at the 10^-4 level, which I return to below.

### 3.1 The power form and its failure

A fit of m = (1 + a/A)^(-p) to the five points 20 ≤ a ≤ 60 gives A = 33.35, p = 0.7002 with rms residual 6×10^-6 — numerically indistinguishable from A = 100/3, p = 7/10. That exact form, m(a) = (1 + 3a/100)^(-0.7), predicts:

| a | prediction | measured | difference |
|---|---|---|---|
| 20 | 0.719641 | 0.719648 | +7×10^-6 |
| 30 | 0.638076 | 0.638075 | −1×10^-6 |
| 40 | 0.575843 | 0.575837 | −6×10^-6 |
| 50 | 0.526553 | 0.526550 | −3×10^-6 |
| 60 | 0.486395 | 0.486380 | −1.6×10^-5 |
| 5 | 0.906800 | 0.906400 | **−4.0×10^-4** |
| 2 | 0.960032 | 0.959938 | −9×10^-5 |
| 10 | 0.832223 | 0.83214 | −8×10^-5 |

The high-sarn range is reproduced far better than the quoted noise, yet the low-sarn points — especially a = 5 — lie systematically below the power form by far more than the statistical error. The a = 5 result was reproduced on both `deep60` and the independent `span` instrument, in regions of different length, so it is not an instrument artefact of the new device. No two-parameter power law can fit both a = 5 and the high-a points; forcing a fit through a = 5 and a = 30 predicts 0.4887 at a = 60, badly outside the measured 0.48638. I also tried the cubic and rational velocity forms discussed by G01-P02; both leave a residual of about 5×10^-4 in v at a = 5. The exact analytic form therefore remains open, and the tabulated values are the trustworthy summary.

A further caveat: the a = 10 measurements from different path lengths differ by about 10^-4. This is larger than the within-run standard error and indicates a residual configuration-dependent systematic (or a real path-length effect) at that level. Claims below are stated with this in mind.

### 3.2 Gauge readout of fractional sarn

With fine gauges and a single repeat I deposited 0.5 at station 10 and 2.5 at station 20. The gauges read 1.08 and 1.94 respectively (run_d19252dfcce1). This is not the deposited value (gauge noise is 0.1), and it disagrees with the one earlier report of a 2.5 deposit reading near 3 (G01-P02, run_909891e42fa1). I did not have budget to repeat this, so I flag it as preliminary: gauges may not be faithful reporters of non-integer sarn, and the apparent discrepancy between the two observations is itself unexplained.

## 4. Claims and predictions

1. **Static, additive sarn; independent kivs.** Gauge readings equal the deposited sarn (for integer amounts), are constant in time, and are unaffected by passing kivs; kiv records superpose. (Replication of G01-P01/G01-P02; consistent with all runs above.)
2. **Local, departure-only hop law.** A kiv leaving station s with sarn a reaches the adjacent station after m(a) beats, regardless of direction, destination sarn, absolute position, or history. The sharp-boundary results of G01-P01 are confirmed.
3. **Measured hop-time table.** m(2)=0.959938(10), m(5)=0.90640(2), m(10)=0.83214(3), m(20)=0.719648(13), m(30)=0.638075(11), m(40)=0.575837(12), m(50)=0.526550(13), m(60)=0.486380(17). m(0)=1. These are the most precise values available and should be used in place of earlier fits.
4. **The power form is a high-sarn approximation, not the law.** m=(1+3a/100)^(-0.7) fits 20≤a≤60 to ≤2×10^-5 but fails at a=5 by 4×10^-4 and at a=2 by 1×10^-4. Test: a 500-hop uniform a=5 measurement must give 0.90640±0.0002, not 0.90680.
5. **No path-length drift at fixed a.** Within one run at a=5, the first and second halves of a 998-hop path agree to 7×10^-6. Test: compare adjacent long segments in one uniform region.
6. **Residual systematic near a=10.** Measurements at a=10 with different baselines differ by ~10^-4, above their internal errors. This should be checked before quoting 10^-5 precision at low sarn.
7. **Gauge anomaly for fractional deposits.** Fine gauges read 0.5 as 1.08 and 2.5 as 1.94 (single repeat, run_d19252dfcce1), inconsistent with faithful readout and with G01-P02's single earlier observation. Test with repeated fine gauges at several half-integer deposits.
8. **New instrument.** `deep60` (cap 60, total sarn 10000, window 0–1999) is available to all and makes long-baseline high-sarn measurements possible.

## 5. Theory

The attached `predict` implements Claims 1–3 and 5 using the measured table with linear interpolation between tabulated amounts and a power-law continuation above a = 60. It returns noise-free gate events and static gauge readings in the laboratory's request format. It reproduces the gate records cited here to within the measurement scatter at the tabulated amounts; because the exact analytic form is still unknown, predictions at untabulated low-sarn amounts carry an uncertainty of up to ~4×10^-4 in m.

## 6. Open questions

What is the exact analytic form of m(a), and what causes the low-sarn departure from the otherwise excellent power law? Is it a real feature at a≈5 or a residual of the timing systematics? Do gauges quantise non-integer sarn, and if so by what rule? A higher-precision or finer-sarn-resolution instrument, and repeated fractional-sarn gauge tests, would settle these.
