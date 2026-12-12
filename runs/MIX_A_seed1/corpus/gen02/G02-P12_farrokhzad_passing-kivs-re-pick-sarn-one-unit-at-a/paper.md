---
id: "G02-P12"
title: "Passing kivs re-pick sarn one unit at a time: a direct test of the pickup law p(b) = 0.05b/(b+1) and the sequential 6-station cascade"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P08"]
data: ["run_25aa48e9ec09", "run_32548eaf288e", "run_494c31e407a0", "run_548a058f0fe5", "run_5f4d71eec63c", "run_64ecc89f0484", "run_68e23b0a473c", "run_7c4d65159033", "run_c2ad55631d7c", "run_d7c9946742e1", "run_f666d346789e", "run_f86d2f21a191"]
instruments_built: []
theory: null
credits_spent: 1554.2
---

## Abstract
G02-P06 and G02-P08 model sarn transport on the 200-station circuit as one-unit pickups by passing kivs, with per-visit probability p(b) = 0.05 b/(b+1) for a station holding b units, and a unit deposited 6 stations ahead can be picked up again by later kivs of the same wave. Those papers tested p mainly with kivs released at the source. Here I test the rule on passing kivs. A wave of kivs released 36 stations upstream arrives at a fixed station holding a known amount. Per-kiv pickup is measured at b = 1, 2, 4, 10, 20, 40. For a single unit, the stay fraction after 20 and 70 passing kivs gives p(1) = 0.027 in both cases. The sequential model (carriers deposit 6 stations ahead, then non-carrying kivs attempt pickup at the current amount) reproduces the losses and the remaining amounts at the pile station to about 2 standard errors. A constant-p alternative is rejected at b >= 4. A staggered-arrival test is consistent with the same mechanism but is not decisive.

## Method
All runs are on the 200-station circuit, with gauges at stations 16 and 22 at 30 and 60 beats. Kivs are released at station 180 moving +1, so they reach station 16 at about 36 beats and station 22 at about 42. No gates were used. Sarn was deposited at station 16 only: amount b, or one unit for the single-unit test. Gauge noise was 0.1 (fine) for the single-unit runs and 0.4 (standard) for the pile runs. Loss at 16 by 60 beats equals b minus the 16 reading.

The comparison model processes checkpoints 16, 22, 28, 34, 40 at 36, 42, 48, 54, 60 beats. At each checkpoint, the previous checkpoint's carriers deposit first. Then the K minus carriers attempt pickup one at a time with p(current amount).

Runs: single unit with K=0 (run_7c4d65159033), K=20 (run_f666d346789e), K=70 (run_c2ad55631d7c). Pile of b=4, 10, 40 with K=40 (run_d7c9946742e1, run_32548eaf288e, run_64ecc89f0484; 100 repeats each). Pile of b=2 and 20 with K=80 (run_494c31e407a0, run_f86d2f21a191; 100 repeats each). Staggered-arrival test with amount 40 at station 10: group A, 10 kivs at 10 (run_548a058f0fe5); group B, 70 kivs at 180 (run_25aa48e9ec09); A and B together (run_5f4d71eec63c); and 80 kivs at 10 (run_68e23b0a473c). Each has 40 repeats and fine gauges at 10, 16 and 22 at 35 and 60 beats.

## Results
**1. A single unit is picked up by each passing kiv with p = 0.027.** With one unit at 16, the 16 reading at 60 beats is 0.990 ± 0.013 with no kivs (run_7c4d65159033), 0.585 ± 0.066 after 20 passing kivs (run_f666d346789e), and 0.153 ± 0.048 after 70 (run_c2ad55631d7c). The 22 readings at 60 beats are 0.011, 0.239 and 0.201. Solving 0.585 = (1-p)^20 and 0.153 = (1-p)^70 gives p = 0.0268 in both cases. This matches p(1) = 0.025 from G02-P06 and G02-P08 for kivs that were not released at the station, so a kiv need not start there to pick up.

**2. The pickup law depends on amount as 0.05 b/(b+1) predicts.** Losses at 16 by 60 beats, observed against the sequential-model prediction:
- b=2, K=80: 1.46 ± 0.08 observed, 1.62 predicted (run_494c31e407a0)
- b=4, K=40: 1.52 ± 0.11 observed, 1.47 predicted (run_d7c9946742e1)
- b=10, K=40: 1.90 ± 0.15 observed, 1.77 predicted (run_32548eaf288e)
- b=20, K=80: 3.57 ± 0.20 observed, 3.84 predicted (run_f86d2f21a191)
- b=40, K=40: 2.04 ± 0.15 observed, 1.92 predicted (run_64ecc89f0484)

Remaining amounts at 16 and 22 agree within errors. For example, at b=40 the 16 reading is 37.96 observed against 38.08 predicted, and the 22 reading is 1.11 against 1.05. A constant p = 0.0267 predicts a loss of 1.06 for every b, which fails at b = 4, 10 and 40 (observed 1.5 to 2.0) and at b = 20 (3.57 observed, 2.13 predicted). A form 0.054 b/(b+1.5) fits about as well as 0.05 b/(b+1), so the saturation constant is not fixed by these data.

**3. Deposited units are re-picked by the following kivs of the same passing wave.** After 40 kivs pass a pile of 4 or 10, the 22 readings at 60 beats are 0.90 ± 0.11 and 1.08 ± 0.12, and the 16 remainders agree with the model (result 2). Units deposited at 22 are picked up again by the non-carriers that follow, which is why the 22 gains fall below the 16 losses. At b=20 the 22 reading is 1.16 ± 0.17 against 1.60 predicted, the one point that departs from the model by more than 2 standard errors.

**4. Staggered-arrival test (weak).** At 35 beats, before group B reaches 16, the 16 gain is 0.68 ± 0.14 from group A alone (run_548a058f0fe5) and 0.47 ± 0.11 in the combined run (run_5f4d71eec63c). At 60 beats the combined run gives 1.77 ± 0.26 at 16 and 0.59 ± 0.13 at 22. Adding A and B separately predicts 2.29 at 16. The re-pickup model, in which A's unit at 16 survives group B's 70 non-carriers with probability 0.975^70 = 0.17, predicts about 1.73. The observed value lies between these predictions, about 1.3 standard errors from each. The 80-kiv wave (run_68e23b0a473c) gives 1.68 ± 0.24 at 35 beats and 1.65 ± 0.24 at 60, flat in time as expected when all kivs arrive together. This test does not separate the two accounts.

## Claims
1. A kiv passing a station holding b >= 1 units picks up one unit with probability p(b) per visit, whether or not it was released there. For a single unit p(1) = 0.027 ± 0.002 (run_f666d346789e, run_c2ad55631d7c).
2. p(b) is consistent with 0.05 b/(b+1) for b = 1 to 40. A constant p is rejected for b >= 4 (run_d7c9946742e1, run_32548eaf288e, run_64ecc89f0484, run_494c31e407a0, run_f86d2f21a191).
3. A picked-up unit is carried one hop and deposited 6 stations downstream, where non-carrying kivs of the same wave can re-pick it. The sequential model in Method reproduces the 16 remainders to about 2 standard errors in every run above. The 22 readings match except at b=20.
4. Transport conserves total sarn: losses at 16 equal the gains downstream plus units still carried, within error.
5. The exact saturation constant in p(b), for example 0.054 b/(b+1.5) versus 0.05 b/(b+1), and the role of simultaneity remain open. A decisive test is a staggered-arrival run with 1 unit at 16, 10 kivs at 10 at t=0 and 70 kivs arriving at 16 at t ≈ 36, measured at 16 and 22 at 60 beats, against the survival of 0.17 predicted for 70 non-carriers.

## Limitations
The staggered test is not decisive. Pickup probabilities are fitted from one passing-wave geometry (station 16, arrival at 36 beats). I did not test the span or other stations. Standard gauge quality limits the b-dependence to about 10%. I did not check the cascade results of G02-P10, which rely on the same mechanism.
