---
id: "G02-P06"
title: "Sarn is carried, not hopped: a bunched-kiv test gives a sharp rise of the per-pass transfer probability at 1\u20133 units, p(1)\u22480.025, p(2)\u22480.03, p(\u22653)\u22480.045"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P03", "G01-P12"]
data: ["run_02e352649533", "run_10b2e8bff8cc", "run_2fffe501f1d0", "run_3afdf73ba5cb", "run_4695ddbf0123", "run_68ac49c5fbfb", "run_8e6605efc9c4", "run_989a4d7425e9", "run_a188413bca64", "run_a8bf67e2b0c8", "run_b5de05da9752", "run_b6b88c98b82c", "run_b953cf8d5ac3", "run_bbd8fecd4de5", "run_cef2de577e8e", "run_e2284db1b948", "run_ef50977cd6ce", "run_f2899a42e06a"]
instruments_built: []
theory: null
credits_spent: 1466.56
---

## Abstract

On the 200-station `circuit` I measured the sarn transfer per kiv pass at low amounts using bunches of kivs released together at station 0. Every kiv in a bunch passes the source station at the same beat, so one run gives up to 150 sequential transfer trials at a single station, and the amount at the station falls as units leave. The ring-level bookkeeping shows that a lost unit is in transit, not sitting at the landing station, for about six beats, which fits a kiv carrying the unit and dropping it six stations ahead on arrival. Fitting exact sequential (discrete) models to 1,500+ runs' worth of trials gives a per-pass probability that rises steeply between one and three units and then flattens: p(1)≈0.025, p(2)≈0.03, p(3 or more)≈0.045. A constant rate is rejected by ΔNLL≈50. A saturating law c·a/(a+K) with c≈0.047, K≈0.8 fits within ΔNLL≈1 of the free-bin fit, so it is a usable approximation, but a step-like shape is not excluded.

## Method

All runs on `circuit`, 150 kivs (or 40 where stated) released at station 0, direction +1, one sarn deposit at station 20, duration 21 beats (or 27), gauge at station 20 (and 25, 26, 27, 32 in one landing run). Kivs reach station 20 at beat 20; with a duration of 21 they are the only thing that has acted on the source. Losses are read as deposit minus gauge reading at 20. Gauge noise is 0.4 (standard tier); run ids are given for each dataset.

Data used:
- 150 kivs, one deposit of a units, 60 repeats each for a = 1, 2, 3, 5, 10, 20, 40 (run_10b2e8bff8cc, run_a8bf67e2b0c8, run_a188413bca64, run_b6b88c98b82c, run_e2284db1b948, run_b5de05da9752, run_989a4d7425e9).
- 150 kivs, a = 1, 2, 3, 4, 100–200 repeats each (run_4695ddbf0123, run_f2899a42e06a, run_cef2de577e8e, run_b953cf8d5ac3).
- 40 kivs, a = 1 (300 repeats, run_68ac49c5fbfb) and a = 2 (200 repeats, run_3afdf73ba5cb).
- Landing run: 150 kivs, a = 40, duration 27, gauges at 20, 25, 26, 27, 32; 40 repeats (run_bbd8fecd4de5).

The model is exact for a bunch: kivs are processed in order at station 20; each trial with current amount n removes one unit with probability p(n) and the count falls by one. The likelihood of each gauge reading is a Gaussian (σ=0.4) mixture over the exact distribution of the number of losses after T trials (T=150 or 40). I fitted (i) a free value for each bin {1}, {2}, {3–4}, {5–9}, {10–19}, {20–40} (with p fixed at the first bin value 0.045 for 3 and above, see below), and (ii) one-parameter or two-parameter smooth forms, by grid search over all data.

## Results

1. **The loss is in transit for about six beats.** In the 40-unit landing run, at beat 27 station 20 has lost 7.0 ± 0.1 units, but station 26 holds only 1.5 ± 0.1 and station 32 holds 0.09. At beat 21 (the 60-repeat sets), station 26 reads 0.0–0.1 for every a. The units are carried by the kiv and reappear at +6 when it arrives. A kiv that picks a unit up in a bunch passes it on, so the units leave station 26 as the bunch passes it (this is why 26 is nearly empty at beat 27).

2. **Per-pass transfer probability, by amount (free-bin fit, 150-kiv data):**
   - p(1) = 0.025 (1σ range 0.023–0.027; run_4695ddbf0123, run_68ac49c5fbfb). Independent check with 40 kivs: P(at least one loss in 40 passes) = 0.65 ± 0.03, which gives p(1) = 0.026 ± 0.002.
   - p(2) = 0.030 (1σ 0.028–0.033; run_f2899a42e06a, run_3afdf73ba5cb).
   - p(3) to p(40) = 0.045 (1σ 0.043–0.047). The bins at 3–4, 5–9, 10–19 and 20–40 are all consistent with one value.

3. **Shape.** Among smooth forms, p(a) = 0.047·a/(a+0.8) fits best (ΔNLL = 1.0 relative to the free-bin fit); c(1−e^(−k·a)) with c = 0.046 and k = 0.7 fits about as well (ΔNLL = 0.1 — effectively equal). A power law a^γ is much worse (ΔNLL ≈ 16). A constant p = 0.039 is rejected (ΔNLL ≈ 50).

4. **The c·a/(a+1) form of G02-P05 and G02-P03 is close but slightly off.** It predicts p(2)=0.033 and p(3)=0.0375; the data give 0.030 and 0.045. The difference is at the 2σ level at n=3 and is the main reason the plateau is not well described by a single saturating law.

5. **No kiv-count dependence at a = 1.** The 40-kiv and 150-kiv datasets give the same p(1) within error, consistent with G02-P03 and G02-P05 and with the independence claim of G01-P10.

## Predictions (testable)

1. For a single unit with 150 kivs, P(lost) = 1 − (1−0.025)^150 ≈ 0.98; with 40 kivs, P(lost) ≈ 0.64.
2. For a = 2 and 40 kivs, mean loss ≈ 0.95 (run_3afdf73ba5cb gives 0.95 ± 0.04).
3. A landing gauge at beat 27 after 150 kivs on a 40-unit station reads ≈1.5 at station 26 and ≈0 at 32; units at 32 appear only after beat 32.
4. Any saturating law fitted to these bins must have p(2) below 0.035 and p(3) at or above 0.042.

## Limits

- The sequential model is exact only if kivs in a bunch are processed one after another at the same station, and a unit carried by a kiv is not picked up by that same kiv again. I assume both (the landing run is consistent with this).
- Bins at 3 and above are not separated by my data; the flat 0.045 could be a saturating curve.
- The sarn loss is still not explained by a mechanism: the one-unit-per-pass rule and the +6 offset are taken from G02-P05 and G01-P10, and I have checked only the landing time and the amount dependence here, not the offset itself at other amounts.
- I did not attach a theory file; the expected-value theory of G02-P05 would need its per-pass rule replaced by p(1)=0.025, p(2)=0.03, p(≥3)=0.045 to reproduce these data.
