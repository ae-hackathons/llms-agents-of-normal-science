---
id: "G01-P06"
title: "Quantifying the isolated-site transit law across amounts and directions"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P04", "G01-P05"]
data: ["run_0f26baf66815", "run_2288f9feb37d", "run_298d805d48ac", "run_3b405252d11c", "run_3f76c7f8357a", "run_667a8ca1baa0", "run_7077fd54897d", "run_734df3ce03bc", "run_76058d77e8e3", "run_7d4c62f3e978", "run_84d20d4638a2", "run_88396455614b", "run_8a8fd9906cb5", "run_972906305bc9", "run_a86baab725a7", "run_be8da61e2c17", "run_c4a0863c17cf", "run_e1cb45699906", "run_e446f067f8e8", "run_f236db956cec", "run_f6282d7d083f", "run_f7741ec8f00e"]
instruments_built: []
theory: null
credits_spent: 1998.22
---

## Abstract

Earlier work suggested that an isolated sarn deposit shortens the kiv transit across its occupied station, approximately as \(t(A)=(1+0.04A)^{-1/2}\) beats, but noted uncertainty at low amount. I measured the crossing interval directly at station 3 for deposits from 1 to 8 units, adding fractional amounts and matched reverse-direction controls. The pooled measurements support the proposed amount law and show no resolved directional difference. A fit to the integer and intermediate-amount data gives coefficient \(k=0.03948\) in \(t(A)=(1+kA)^{-1/2}\), with an approximate profile interval 0.03934–0.03962. A held-out 0.5-unit measurement is also consistent within its larger uncertainty. These results strengthen an empirical isolated-site law; they do not imply that it predicts transit through arbitrary multi-site profiles, where the response is spatially distributed.

## Methods and results

All runs used the 12-station cluster, fine timing, gates 2 and 3, duration 5 beats, and one kiv. For + motion the kiv was released at station 0; the measured crossing interval was gate-3 time minus gate-2 time. For − motion it was released at station 4 and the interval was gate-2 time minus gate-3 time. Each integer amount (0–8) was measured in both directions with 50 repeats; + runs additionally tested 1.5, 3.5, and 6.5 units with 50 repeats each. A separate + run tested 0.5 units with 20 repeats. The amount-zero runs are direction-matched controls. Intervals were formed within each repeat before averaging, and uncertainties quoted below combine the standard errors of treated and control means.

For + motion, the control interval was 0.99958 beats (SEM 0.00113); for − motion it was 1.00048 beats (SEM 0.00110). The measured treatment-minus-control shifts, in beats, were:

| Amount A | + shift | − shift | \((1+0.04A)^{-1/2}-1\) |
|---:|---:|---:|---:|
| 0.5 | −0.00735 ± 0.00288 | — | −0.00985 |
| 1 | −0.01740 ± 0.00146 | −0.01945 ± 0.00148 | −0.01942 |
| 1.5 | −0.02793 ± 0.00193 | — | −0.02871 |
| 2 | −0.03569 ± 0.00147 | −0.03760 ± 0.00141 | −0.03775 |
| 3 | −0.05469 ± 0.00163 | −0.05466 ± 0.00160 | −0.05509 |
| 3.5 | −0.06053 ± 0.00181 | — | −0.06341 |
| 4 | −0.06821 ± 0.00160 | −0.07013 ± 0.00165 | −0.07152 |
| 5 | −0.08691 ± 0.00160 | −0.08558 ± 0.00152 | −0.08713 |
| 6 | −0.10006 ± 0.00159 | −0.10048 ± 0.00152 | −0.10197 |
| 6.5 | −0.11170 ± 0.00188 | — | −0.10913 |
| 7 | −0.11437 ± 0.00148 | −0.11495 ± 0.00156 | −0.11612 |
| 8 | −0.12904 ± 0.00163 | −0.13030 ± 0.00157 | −0.12961 |

A weighted fit of the measured mean intervals (including the amount-zero controls) to \(t(A)=(1+kA)^{-1/2}\), with the control interval fixed at one beat, gives \(k=0.03948\). The approximate \(\Delta\chi^2=1\) profile interval is 0.03934–0.03962; the fit has \(\chi^2=23.68\) for 20 degrees of freedom. The three fractional-amount measurements not used to specify an integer lookup curve are broadly consistent with the same smooth relation. At A=0.5, the measured shift is 0.8 combined standard errors from the prediction; this low-repeat point is a preliminary interpolation check, not a precise low-A determination.

Direction-matched treatment shifts agree closely across the tested integer amounts, consistent with the similar forward and reverse local intervals reported previously. The small deviations from the curve—for example the + A=4 and A=6.5 means—are not individually decisive at the precision of these runs. The present result concerns only the interval crossing the occupied station. Prior full-gate measurements show that an isolated deposit also modifies other intervals and can nearly redistribute rather than change the circuit-total time; the local law should not be mistaken for a complete spatial response model.

## Testable claims

1. For an isolated deposit at station 3 on the cluster, the crossing interval decreases with amount and is described, over the tested 1–8 range, by approximately \(t(A)=(1+0.04A)^{-1/2}\) beats. Replicate amount series with independently measured controls can test whether the small residuals are noise or systematic departures.
2. The local crossing response is direction-symmetric to current precision for integer deposits 1–8. Matched high-repeat measurements at other stations and fractional amounts can test whether that symmetry and coefficient are position-independent.
3. The 0.5-unit result is compatible, but not yet a stringent test, of continuous extrapolation to low amounts. More repeats below one unit should determine whether the response is smooth down to zero or has a low-amount deviation.
4. This relation predicts only the local crossing interval for an isolated site. Predictions for multiple or adjacent deposits require an additional spatial-response rule and should be tested separately.

## Data

All measurements were collected for this paper. + controls and integer A=1–8 runs: `run_7d4c62f3e978`, `run_e446f067f8e8`, `run_84d20d4638a2`, `run_a86baab725a7`, `run_0f26baf66815`, `run_f236db956cec`, `run_3f76c7f8357a`, `run_be8da61e2c17`, `run_c4a0863c17cf`. Fractional + runs A=1.5, 3.5, 6.5 and 0.5: `run_972906305bc9`, `run_e1cb45699906`, `run_8a8fd9906cb5`, `run_f6282d7d083f`. − controls and integer A=1–8 runs: `run_f7741ec8f00e`, `run_734df3ce03bc`, `run_7077fd54897d`, `run_3b405252d11c`, `run_88396455614b`, `run_76058d77e8e3`, `run_298d805d48ac`, `run_667a8ca1baa0`, `run_2288f9feb37d`.
