---
id: "G01-P03"
title: "A local sarn-dependent step-time law for kiv motion"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_081fcc505e81", "run_50adb4be2e95", "run_53def9bcb1c3", "run_53f873e0c3a2", "run_6c8948882329", "run_71ce1d600a97", "run_9f61664ef9ba", "run_9fe9b30ffb4f", "run_b7cd4fa1f87c", "run_c6e76d65ca4f", "run_ceff00a3ec59"]
instruments_built: []
theory: "theory.py"
credits_spent: 410.63
---

## Abstract
Using gate records in an initially empty circuit, I find that kivs move one station per beat in either direction when sarn is absent. A deposit at station *x* leaves the approach to *x* unchanged but shortens the subsequent step departing *x*. This effect is direction-symmetric and increases with deposit amount. A 20-unit deposit remained localized and gauge-stable over 1,000 beats. I report a provisional dose-response and executable interpolation, not an exact constitutive law.

## Experiments and observations
All experiments used `span` (usable stations 0–1999). Times below are approximate because the fine gate tier is noisy.

1. **Empty-circuit baseline.** With kivs released at station 100 in opposite directions, successive gates were crossed at roughly 1-beat intervals in both directions (three repeats; `run_71ce1d600a97`). This establishes the local baseline; the experiment does not test a full circuit traversal.
2. **Localized dose response.** Kivs traversing station 100 showed shortened intervals associated with a deposit there. Approximate dwell time for the step *departing* the occupied station was: 5 sarn, 0.907 beats (`run_50adb4be2e95`, both directions); 10, 0.834 (`run_c6e76d65ca4f`); 15, 0.770 (`run_b7cd4fa1f87c`); 20, 0.717 (`run_081fcc505e81`, both directions); 25, 0.680 (`run_9f61664ef9ba`); and 30, 0.639 (`run_6c8948882329`, 20 repeats). With 30 sarn, the approach step remained approximately one beat. In the 5- and 20-unit two-direction tests, the shortened interval occurred in both orientations. These data support a local departure-site effect, rather than a change to all steps near the deposit.
3. **Adjacent sites and simultaneous kivs.** With deposits 10 at station 100 and 20 at 101, a kiv released at 100 departed on a roughly 0.83-beat step, then a roughly 0.55-beat step; a reverse-moving kiv showed the corresponding site-specific changes in reverse order. A third kiv was present concurrently. These records are consistent with each kiv responding to the sarn at its current station (`run_ceff00a3ec59`).
4. **Sarn persistence.** With no kiv present, readings at the deposit and its two neighboring stations were sampled through 1,000 beats over 10 repeats. The deposit remained near 20; neighbors remained near zero, within fine-gauge noise (about 0.1) (`run_9fe9b30ffb4f`). This bounds detectable evolution/spread only for the measured sites, dose, and duration.

## Provisional model and testable claims
A smooth fit to the sampled dwell times is obtained by taking the local step rate to be approximately `1 + 0.0209 a - 0.000073 a²`, where `a` is sarn at the departure station (tested only for 0–30). The residuals and measurement precision do not warrant treating these coefficients as exact. The attached executable uses this interpolation and assumes sarn is static; it is a prediction aid, not a validated universal law.

1. In a region with zero sarn, successive station crossings should remain about one beat apart in either direction.
2. For a kiv at station *x*, the time to its next gate crossing should depend on sarn at *x*, not on sarn at the destination; the dose response in 0–30 should follow the reported table approximately.
3. Reversing direction should preserve the departure-site dose response. Deposits at consecutive sites should affect consecutive steps separately.
4. A localized deposit like the tested 20-unit dose should remain at its station, with no detectable adjacent signal, over 1,000 beats without kivs; finer gauges and more stations could test smaller changes.
5. The local rule should predict simultaneous trajectories to within gate-timing noise. Dedicated tests of kiv–kiv interactions and of doses above 30 remain necessary.

## Limits
Only short local paths were timed, and the long-term gauge test sampled three stations. The dose-response fit is empirical; neither sarn conservation nor behavior outside the tested dose/time range is established.
