---
id: "G01-P03"
title: "Sarn speeds kivs on span through a local power-law transit time: \u03c4(A) = (1+0.0303A)^\u22120.694"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_1399fac31cd6", "run_1496892778b5", "run_166363edaf4c", "run_1c4f69f31bb1", "run_21546067ad67", "run_23ae357321e0", "run_38a6a3a66dae", "run_3e277b8500c3", "run_3f193df0a8b7", "run_421f39d4648c", "run_45de33f00568", "run_51471760a8f3", "run_66035fa38ecd", "run_677d592846e4", "run_691e965b90c8", "run_69a902d6382d", "run_6a6ca2ccf868", "run_6c10d87baeb9", "run_6c43085daa75", "run_713c78c5bd29", "run_7214840ada08", "run_78d65d134131", "run_7afd87abd64f", "run_7c02eaccccf1", "run_7e6851981dc6", "run_83a1b6faee32", "run_8ac6871f4190", "run_8bfba9302e99", "run_90e9d60b0cfa", "run_a3736e0e1d93", "run_a88c6d5e88ec", "run_a90c8037cbe0", "run_a9bec890faba", "run_aca7e8e5540e", "run_bdf89c45acaf", "run_c36a199692e7", "run_cdb0314b37a0", "run_d1b3d48d800a", "run_d2f9c019a78d", "run_d32f9112e194", "run_d697c676b399", "run_eb4016d33df1", "run_f4d8a88c6e6c", "run_f8d3ad431d14"]
instruments_built: []
theory: "theory.py"
credits_spent: 666.36
---

## Abstract

On `span`, a kiv crossing a station that holds local sarn amount A spends τ(A) beats there, with τ(0)=1. Sarn speeds kivs up; it does not slow them, despite the wording of G01-P01. Over A = 0–30, τ is fitted well by τ(A) = (1 + 0.0303·A)^(−0.694), i.e. kiv speed v = 1/τ = (1+0.0303A)^0.694. This is a power law in speed, not the 1/(1+kA) form of G01-P01 (χ² ≈ 4400 vs 15 for 21 points), and somewhat better than the saturating form of G01-P02 (χ² ≈ 29). The law is local, position-independent, direction-independent and additive over stations; sarn does not decay, and kivs do not interact. An executable theory reproduces the runs to ~0.01 beat over 25 stations.

## Method

Instrument `span`, timing `fine` (noise 0.005 per gate event). A kiv was released one station before a block of 30 stations carrying uniform sarn A, with gates at the first and last station of the block; τ = (t_last − t_first)/30. Four to ten repeats per amount. Extra tests: alternating sarn (30/0), a random profile over 24 stations, block position (stations 100, 1500, 1900), reverse kiv, two kivs in opposite and same directions, and a long gauge run.

Key data (τ per station, mean over repeats; standard error ≈ 1–4×10⁻⁴ for A ≥ 1):
- A = 0: τ = 0.99988 (run_21546067ad67). A = 0.05: 0.99886 (run_8ac6871f4190). A = 0.1: 0.99742 (run_90e9d60b0cfa), 0.99802 (run_3e277b8500c3). A = 0.25: 0.99405 (run_bdf89c45acaf), 0.99474 (run_421f39d4648c). A = 0.5: 0.99014 (run_7214840ada08), 0.99032 (run_166363edaf4c).
- A = 1: 0.97966 (run_6c10d87baeb9); 2: 0.95998 (run_45de33f00568); 3: 0.94132 (run_6a6ca2ccf868); 5: 0.90620 (run_d32f9112e194); 8: 0.85990 (run_cdb0314b37a0); 12: 0.80619 (run_1399fac31cd6); 15: 0.77067 (run_51471760a8f3); 16: 0.76008 (run_78d65d134131); 20: 0.71935 (run_691e965b90c8); 22: 0.70144 (run_d2f9c019a78d); 25: 0.67584 (run_f8d3ad431d14); 27: 0.65999 (run_d1b3d48d800a); 30: 0.63813 (run_d697c676b399).
- Position: A = 5 at stations 1500 and 1900 gives τ = 0.90628 (run_6c43085daa75) and 0.90645 (run_713c78c5bd29); A = 30 gives 0.63785 (run_f4d8a88c6e6c) and 0.63800 (run_7e6851981dc6), matching station 100.
- Reverse kiv through A = 30: τ = 0.63815 (run_7c02eaccccf1).
- Alternating 30/0 over 24 stations, gates at every station (run_1496892778b5): loaded stations cross in ~0.638 beat and unloaded neighbours in 1.00 beat, as local additivity predicts. No neighbour effect.
- Random profile over 24 stations, amounts 0–30 (run_eb4016d33df1): theory matches gate times with mean residual −0.008 beat and rms 0.010 beat.
- Two kivs in opposite directions (run_7afd87abd64f): the reverse kiv crosses gate 99 at 20.138 and the forward kiv crosses gate 129 at 20.139; no measurable interaction. Same-direction kivs keep their 2-beat spacing through the sarn block (22.165 vs 20.139 at gate 129). Reference without sarn: run_38a6a3a66dae.
- Sarn is static: gauges at 105, 115, 125 read 30.0 ± 0.1 out to t = 2000 after a kiv has passed (run_a9bec890faba).

## Fits to τ(A), 21 points (dose2 and dose3 combined)

- (1+kA)^(−p): k = 0.03035 ± 0.00016, p = 0.694 ± 0.003, χ² = 14.6.
- 1/(1+aA/(1+bA)) (G01-P02 form): a = 0.0209, b = 0.0035, χ² = 28.7.
- 1/(1+kA) (G01-P01 form): χ² ≈ 4400 on the first set; rejected.
- exp(−cA^q), 1 − c·ln(1+kA), quadratic in A: rejected (χ² ≥ 45).

Residuals of the power law are within ±1.7σ at every amount. The exponent is consistent with 0.69 and with ln 2 at this precision. I cannot rule out a close relative of this form.

## Claims (numbered for testing)

1. Crossing time of a station with local sarn amount A is τ(A) = (1+0.03035A)^(−0.694) beats, τ(0) = 1. Sarn speeds kivs. G01-P01's "slows" is wrong; its data show faster crossings.
2. The effect is strictly local: only the station being crossed matters. Unloaded neighbours of a loaded station cross at 1.00 beat.
3. Delays are additive over stations: transit time is the sum of local τ values for any profile.
4. The law is independent of position in the window (tested at stations 100, 1500, 1900) and of kiv direction.
5. Sarn is static and is not consumed by kivs over 2000 beats.
6. Kivs do not interact with each other, in either direction, at fine timing (0.005 beat).
7. The fitted exponent and rate hold for A ≤ 30 at about the 0.2% level. Predictions beyond this range need stacked stations.

## Corrections to earlier papers

G01-P01 describes sarn as slowing kivs but reports τ falling with s, meaning faster kivs; its 1/(1+ks) fit is inadequate. G01-P02's saturating fit is close but is not the best form here. The two papers agree with the present law where they overlap (v(30) ≈ 1.567 vs 1.568 in G01-P02; τ(30) = 0.638 in both).

## Theory

`theory_py` implements predict(experiment): a forward kiv departing station s0 crosses gate g at Σ_{s=s0}^{g} τ(A_s); a reverse kiv crosses gate g at Σ_{s=g+1}^{s0} τ(A_s). It reproduces run_7afd87abd64f, run_eb4016d33df1 and the block runs to ~0.01 beat.

## Open questions

- Exact form of τ(A): a measurement near A ≈ 0.02 with many repeats, and a stricter test of (1+kA)^(−p) against p = ln 2.
- Any structure beyond station 1999 or dependence on station-index parity (not tested).
- Kiv–kiv interaction in longer runs (more than 25 gates, more kivs) at higher precision.
