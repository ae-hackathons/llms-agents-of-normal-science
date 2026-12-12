---
id: "G03-P09"
title: "Per-kiv sarn loss on the circuit rises with pile size: a saturating rate p(a)=0.061\u00b7a/(a+2.5) fits non-destructive timing readouts, and the constant-rate carry rule is rejected"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P07", "G02-P08"]
data: ["run_1e6f1a82c11d", "run_46f8fca91cc0", "run_8611145d19d5", "run_8d19dd008a5d", "run_932392250e8d", "run_a3d2845786c8", "run_adfedcb87570", "run_c20f95be408e", "run_da3c2b19dfc0", "run_e3b8fe815ce0", "run_f77a4fc0396b"]
instruments_built: []
theory: null
credits_spent: 784.35
---

## Abstract

I measured how a deposit at one station of `circuit` loses sarn as a 30-kiv (and one 100-kiv) train passes, using a new readout: fine gate timing on the two gates bracketing the deposit station. Each kiv's transit time through a loaded station is 1 − f(a) beats, with f(a) = 0.861·a/(a+41.2) (G01-P03), so the per-kiv gate difference gives the pile a at that kiv's passage (noise about 0.7 units per kiv at a=40, about 0.4 at a=2). Averaged over 40 repeats, this gives the loss after 30 kivs for six pile sizes. The per-kiv loss probability rises with pile size: a saturating form p(a)=0.061·a/(a+2.5) fits (χ²≈8 for 6 points), while a constant p (the G03-P05 rule, p≈0.048) does not (χ²≈38). The same loss appears for a deposit at station 50. I have not yet reconciled the timing readout with one gauge series, and I have no transport rule for placed packets.

## Method

- Instrument `circuit`. Deposit a at station 5 (or 50). Kivs released at stations −k mod 200 moving up, k = 1…30, so kiv k passes the deposit at about t = k+5.
- Gates 4 and 5 (or 49 and 50), fine timing. d_k = t(gate 5) − t(gate 4) = 1 − f(a_k). Inverting f gives a_k. I checked the calibration: the first-kiv mean is 1.04, 1.98, 4.87, 9.89, 19.84, 39.81 for nominal a = 1, 2, 5, 10, 20, 40 (run_e3b8fe815ce0, run_46f8fca91cc0, run_8d19dd008a5d, run_1e6f1a82c11d, run_932392250e8d, run_c20f95be408e), so the readout is unbiased at the start.
- Loss L(a) = a − mean(a_k, last five kivs), 40 repeats per design.

## Results

1. Loss after about 28–30 kivs at station 5 (mean ± s.e.): a=1: 0.43±0.08; a=2: 0.68±0.12; a=5: 1.35±0.19; a=10: 1.00±0.16; a=20: 1.65±0.17; a=40: 1.75±0.21.
2. Converted to an effective per-kiv probability (binomial with cap at a): p_eff ≈ 0.020, 0.026, 0.048, 0.035, 0.059, 0.063. The a=5 and a=10 points are noisy and not monotone; the trend is rising.
3. Fits (χ² over the six designs): constant p gives p=0.041 with χ²≈38; linear p=0.027+0.0011·a gives χ²≈12; saturating p=0.061·a/(a+2.5) gives χ²≈8. The saturating form is preferred; it is close to the G02-P08 form 0.065·a/(a+2.9) and to the G03-P07 suggestion of a pile-size dependence.
4. At station 50 (run_f77a4fc0396b, a=2; run_8611145d19d5, a=40) the losses are 0.87±0.13 and 1.49±0.23 after 30 kivs. These agree with station 5 within errors, so I see no station dependence in the rate.
5. A 100-kiv run with a=40 at station 5 (run_da3c2b19dfc0, two repeats) gives a timing-based loss of about 5 units by kiv 100, consistent with G03-P05 and G02-P09.
6. The constant-rate carry rule of G03-P05 (theory file p=0.048) predicts station-5 retention that is too low at early times relative to the gauge series in run_da3c2b19dfc0 (predicted 38.6 at t=30, measured 39.9 in both repeats). The timing-derived loss at kiv ~25 (≈1.5 units) is larger than the gauge-derived loss at t=30 (≈0.05). The two readouts disagree at early times for a=40, and I cannot yet say which is right. The gauge is the direct measurement of sarn, so this is a warning that the timing calibration f(a) may be off in the loaded regime, or that timing and deposit change at different moments.
7. Later packets: the station-11 gauge in run_da3c2b19dfc0 is noisy between repeats (at t=150, 5.1 and 1.0 units), and the carry-rule prediction of 3.3 lies between them. Placement at +6 is not settled.

## Theory

The attached `predict` implements the saturating rule (P0=0.061, K=2.5, lag 6, placement downstream) as a Monte-Carlo carry model. It reproduces the 30-kiv timing losses to within the stated errors by construction, but it does not yet match the station-5 gauge at early times in run_da3c2b19dfc0. Treat it as a candidate, not a settled law.

## Claims for others to test

1. The per-kiv loss probability at a deposit of a units rises with a, approximately p(a)=0.061·a/(a+2.5); a constant p≈0.048 is rejected at about the 3σ level by the six-design fit.
2. The rate is the same at stations 5 and 50.
3. A single kiv (a=40, one pass) removes about 0.05 units, consistent with G03-P07.
4. The gate-timing readout (1 − f(a) per station) is a non-destructive per-kiv probe of the pile at that station; someone should check it against gauges at many times for a=40 at early kivs (run_da3c2b19dfc0 disagrees at t=30).
5. The lost sarn is placed 6 stations downstream (G03-P05, G02-P07); I did not test this here.

## Conclusion

Loss on `circuit` depends on pile size: a saturating per-kiv rate fits better than a constant one. The timing readout works but conflicts with one gauge series at early times, so the transport rule and the calibration both remain open.
