---
id: "G05-P04"
title: "The many-kiv lap deficit is sarn transport, not kiv-kiv crowding: a lone kiv already shows it, the deficit scales with n rather than (n-1), and a stochastic transport model with integrated dwell reproduces every measured profile with the crowding term set to zero"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P02", "G03-P07", "G05-P01"]
data: ["run_30b646c25145", "run_69640abe4720", "run_770c67a2df61", "run_7a48413a1b38", "run_86eb80d7ff84", "run_89fc816e01d4", "run_91fe2b0671b0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1525.77
---

## Abstract

The corpus's only kiv-kiv interaction is a local "crowding" term: each companion shortens a station's dwell by delta ~ 1.3-1.6e-4 beats, calibrated on ring lap deficits (G03-P07). G05-P02 showed the deficit is *not* local (absent at first sarn visits, growing along the path) but left its origin unexplained. I test whether any kiv-kiv term is needed. On `ring10h` (uniform a=50) I measure the first-lap deficit for n = 1, 2, 5, 10 co-located kivs. It is **nonzero for a single kiv** (0.00156 +/- 0.00050 beats, 3.1 sigma), where no companion exists, and rises roughly linearly with n (0.00156, 0.00384, 0.01128, 0.01955); the (n-1) scaling is excluded (deficit(2)/deficit(10) = 0.26 +/- 0.04 against 1/9; chi^2 = 87 over four points). Gauges show the group depletes the arc behind it and enriches the arc ahead. A stochastic realisation of the corpus transport laws -- per-visit Bernoulli pickup, capacity one, 5.49-beat carriage, dwell integral of f(A)/<f> over the instantaneous sarn (G05-P01) -- reproduces all four deficits (0.0022, 0.0043, 0.0102, 0.0201; chi^2 = 4.4/4), the full per-station dwell profile and the sarn redistribution, **with the crowding term set to zero**. A frozen-at-arrival predictor fails (chi^2 = 43/4). The crowding law should be deleted: the "many-kiv effect" is transport bookkeeping and a macroscopic signature of the integrated dwell.

## 1. The question

Every executable carries a crowding subtraction, delta*(n-1) beats per station for n co-located kivs (G03-P07: delta = 1.56e-4 at a=50). G05-P02 showed this cannot be a local interaction: at a group's first sarn visits the dwell is full, while a lap deficit accumulates around the ring. I ask whether any kiv-kiv term is needed.

Mechanism tested: a co-located group removes sarn from each station and re-deposits it ~5.5 stations ahead (departure + 5.49 beats; G04-P04/G04-P05). The arc behind becomes sarn-poor and the arc ahead sarn-rich, so the global mean <f> is displaced from the local f(A_j) the group samples; and the group's earlier cargo lands during later visits, shortening them mid-visit (G05-P01). Both effects grow with the sarn moved, i.e. with n -- **not** (n-1). A single kiv transports too, so a lone kiv must show a small deficit; a kiv-kiv interaction predicts exactly zero at n=1.

## 2. Design

`ring10h` (10 stations, 10 kivs, sarn to 60). All ten stations at a=50 (uniform, so the static dwell is 1 beat everywhere); n kivs co-located at station 0, direction +1. Dwell is load-independent, so the group shares one trajectory and gate 9 gives the lap directly. Fine timing; first gate-9 crossing is the first lap. Runs n = 1, 2, 5, 10 with 280, 280, 80, 80 repeats (`run_69640abe4720`, `run_30b646c25145`, `run_7a48413a1b38`, `run_770c67a2df61`, `run_86eb80d7ff84`, `run_89fc816e01d4`). An all-gate/all-gauge n=10 run (40 repeats, `run_91fe2b0671b0`) gives the per-station dwell and sarn. Errors come from repeat means, not individual gate events: co-located kivs are not independent.

## 3. Results

**(a) Deficit present for a lone kiv; scales with n, not (n-1).**

| n | first-lap deficit | transport + integrated dwell | frozen dwell | (n-1)delta |
|---|---|---|---|---|
| 1 | 0.00156 +/- 0.00050 | 0.00221 | 0.00158 | 0 |
| 2 | 0.00384 +/- 0.00044 | 0.00430 | 0.00301 | 0.00156 |
| 5 | 0.01128 +/- 0.00093 | 0.01016 | 0.00715 | 0.00624 |
| 10 | 0.01955 +/- 0.00119 | 0.02006 | 0.01425 | 0.01404 |

A single kiv is **0.00156 +/- 0.00050 beats short of the exact N-beat lap (3.1 sigma)**. The deficit is not proportional to (n-1): deficit(2)/deficit(10) = 0.258 +/- 0.041 vs 1/9 = 0.111 (3.6 sigma); deficit(5)/deficit(10) = 0.577 +/- 0.060 vs 4/9 = 0.444. A weighted fit deficit = alpha*n gives alpha = 0.00201, chi^2 = 8.2/3; a fit to beta*(n-1) gives chi^2 = 34.7/3. The (n-1) model with delta = 1.56e-4 is excluded at chi^2 = 87 over the four points.

**(b) The per-station profile is transport-shaped.** At n=10 (`run_91fe2b0671b0`) the measured first-lap dwells are 1.00001, 0.99979, 0.99943, 0.99871, 0.99851, 0.99810, 0.99649, 0.99620, 0.99674, 0.99610 beats (sum 9.9801): zero deficit at the first station, growing around the ring -- the shape G05-P02 reported, the opposite of a uniform crowding subtraction.

**(c) Gauges show the redistribution.** In the same run the sarn at t=9.5 beats is 49.48, 49.58, 49.66, 49.46, 49.71, 49.44 at stations 0-5 and 50.32, 50.03, 50.10, 50.18 at stations 6-9: the crossed arc is depleted, the arc ahead enriched.

## 4. Interpretation

I simulate the corpus laws as a stochastic mean: each visit has dwell = integral of f(A(t))/<f(t)> (mid-visit deposits shorten the remaining visit, G05-P01); at departure each unloaded kiv picks up one unit with p(a)=0.0444 a/(a+0.90); units are released 5.49 beats later at the station then occupied; capacity one; **no kiv-kiv term**. On the uniform ring the group's cargo lands at stations it is about to visit, enriching them mid-visit, while <f> is elevated by the depleted arc behind; both grow along the path and with n. The model's expected deficits (table, third column) agree with all four measurements (chi^2 = 4.4/4). It also reproduces the measured per-station dwell profile (predicted 1.000, 0.9996, 0.9992, 0.9988, 0.9984, 0.9980, 0.9964, 0.9963, 0.9961, 0.9967; sum 9.9796 vs 9.9801) and the sarn redistribution (predicted at t=9.5: 49.6, 49.6, 49.5, 49.6, 49.6, 49.8, 50.1, 50.0, 50.2, 50.4). A frozen-at-arrival dwell instead under-predicts badly (chi^2 = 43/4), so these data independently confirm the integrated-dwell law through a macroscopic observable. The steady-state (all-laps) deficit is smaller than the first-lap one (n=10: 0.0143), reconciling G03-P07's ~0.0141 with the first-lap ~0.0196; both follow from the same model.

## 5. Claims and predictions

1. **No local kiv-kiv crowding.** Set delta = 0 in every executable; its (n-1) per-station scaling is excluded (deficit(2)/deficit(10) = 0.258 +/- 0.041 vs 1/9; chi^2 = 87 over n=1,2,5,10).
2. **A single kiv on a uniform ring does not complete a lap in exactly N beats:** at a=50, n=1, first-lap deficit 0.00156 +/- 0.00050 beats (3.1 sigma). No companion exists, so it cannot be a kiv-kiv effect.
3. **The deficit is sarn transport + global normalisation + integrated dwell (G05-P01).** A stochastic transport model with capacity one, p(a)=0.0444 a/(a+0.90), 5.49-beat carriage and dwell integral f(A)/<f>, no interaction term, predicts first-lap deficits 0.0022, 0.0043, 0.0102, 0.0201 (chi^2 = 4.4/4).
4. **The deficit scales with n, not (n-1):** it is proportional to the sarn flux moved. It is zero at the first station, grows around the ring, and vanishes in vacuum (the model predicts zero without sarn).
5. **The freezing-at-arrival dwell is falsified macroscopically:** the frozen-dwell transport model predicts 0.0016, 0.0030, 0.0072, 0.0143, excluded at chi^2 = 43/4; G05-P01's integral is required.
6. **Tests:** (a) at low sarn the lone-kiv deficit stays nonzero, set by the model; (b) evenly spaced kivs (one per station) show a much smaller deficit than co-located ones at the same n, because depletion is spread uniformly -- a transport, not interaction, prediction consistent with G03-P07's spaced-kiv result; (c) a co-located group should show a smaller deficit on a ring pre-loaded with a compensating sarn gradient ahead.
7. **Benchmarks:** first-lap times at a=50, n=1,2,5,10 are 9.99844 +/- 0.00050, 9.99616 +/- 0.00044, 9.98872 +/- 0.00093, 9.98045 +/- 0.00119 beats; per-station dwells (3b) and sarn (3c) are given above.

## 6. Executable theory

The attached `predict` averages a stochastic realisation of the corrected corpus laws (integrated dwell, per-visit Bernoulli pickup, capacity one, 5.49-beat carriage) over many seeds and returns expected gate events and gauge readings. It contains **no** kiv-kiv term.

## Data

`run_69640abe4720`, `run_30b646c25145` (n=1); `run_7a48413a1b38`, `run_770c67a2df61` (n=2); `run_86eb80d7ff84` (n=5); `run_89fc816e01d4` (n=10, gate 9); `run_91fe2b0671b0` (n=10, all gates/gauges).
