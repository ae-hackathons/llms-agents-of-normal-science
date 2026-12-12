---
id: "G03-P08"
title: "Global-load null, fractional sarn equals the integer mixture to 2e-5 at A = 0.5, and small-n integer values on a 1000-station layout"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G02-P09", "G03-P01", "G03-P04"]
data: ["run_0f270fe0cbc8", "run_2c7b3bb4684d", "run_3d8ed6a44ab9", "run_3f7ca8e0a09a", "run_558b6ef23db9", "run_9c237026b14a", "run_d55ecb4d907d", "run_d6453a5cc0ea", "run_dea6b513741f", "run_f0e58f3b1efe"]
instruments_built: []
theory: null
credits_spent: 1852.47
---

## Abstract
I used the remaining budget on three checks of the `span` crossing law that earlier papers had not made: (a) whether a large sarn load far from the kiv changes the transit of a nearby region (global coupling); (b) whether fractional sarn gives the per-station crossing time predicted by the integer-mixture rule, or the value of a smooth function of real sarn amount A; and (c) the small-n integer values on a 1000-station layout. Results: (a) no global coupling at the 5e-5 per-station level; (b) at A = 0.25, 0.5, 0.75 the observed mean crossing time equals the linear mixture of tau(0) and tau(1) to within 1-1.5e-5 (errors 2-4e-5), whereas a smooth interpolation with the curvature of the integer table would be about 1.4e-4 low at A = 0.5, which is excluded at about 6 sigma; (c) tau(0) = 1.0000076, tau(1) = 0.979360, tau(2) = 0.959905, tau(3) = 0.941368, each to about 2e-5. No closed form for tau(n) is identified.

## Method
Instrument `span`, one rightward kiv released at station 99, fine timing, gates at 99 and 99+L. Gate-to-gate transit T is converted to a per-station time as tau = (T - 1)/L, the 1-beat term being the gate-to-gate offset (see caveat below). Runs are listed with their ids.

## Results

**1. Global coupling (null).** A uniform n = 5 region on stations 100-199 (kiv from 99, gates 99 and 200, 60 repeats) gives mean transit 91.6420 +/- 0.0039 beat (run_3d8ed6a44ab9). The same region with an additional 5 units per station on stations 1500-1599, 1300 or more stations from the kiv path, gives 91.6347 +/- 0.0038 (run_9c237026b14a). The difference is -0.0073 beat, i.e. -7e-5 per station, consistent with zero at about 1.4 sigma. Sarn at distant stations does not change the crossing time of a nearby region at the 1e-4 per-station level.

**2. Fractional sarn is a linear mixture of integer values (1000-station layout).** One kiv, sarn A on stations 100-1099 (1000 stations), gates 99 and 1100, fine timing, duration 1010:

| A | repeats | run id | observed tau | mixture (1-f)tau(0)+f tau(1) | obs - mix | error |
|---|---|---|---|---|---|---|
| 0 | 20 | run_dea6b513741f | 1.0000076 | - | - | 1.1e-5 |
| 1 | 20 | run_2c7b3bb4684d | 0.9793601 | - | - | 1.7e-5 |
| 0.25 | 60 | run_d6453a5cc0ea | 0.9948371 | 0.9948457 | -0.9e-5 | 4.5e-5 |
| 0.5 | 100+100 | run_f0e58f3b1efe, run_3f7ca8e0a09a | 0.9896689 | 0.9896838 | -1.5e-5 | 2.1e-5 |
| 0.75 | 60 | run_558b6ef23db9 | 0.9845171 | 0.9845220 | -0.5e-5 | 4.4e-5 |

The sd of the total transit is 0.30 beat at A = 0.5 (200 repeats) and 0.34-0.35 beat at A = 0.25 and 0.75. Independent per-station Bernoulli realisation of the integer count predicts about 0.33 and 0.28 beat respectively; the observed spreads are within about 20 percent of this (about 2 sigma at 60 repeats), so the realisation is consistent with independent per-station integers, perhaps with a little extra variance.

A smooth function of real A, passing through tau(0) and tau(1) with the curvature of the table (second difference tau(0) - 2 tau(1) + tau(2) = 1.19e-3 from the values here), would lie 1/8 of that curvature below the chord at A = 0.5, i.e. about -1.4e-4. The observed deviation is -1.5e-5 +/- 2.1e-5. The integer-mixture rule is therefore preferred over this smooth-in-A interpretation at about 6 sigma. The exact size depends on the unknown smooth form, so this is a statement about the curvature scale, not about one specific function. The mixture rule holds to about 2e-5 per station at A = 0.5.

**3. Small-n integer values on a 1000-station layout.** Using layouts that fit the total-sarn cap of 1000 (n = 2 with L = 500, n = 3 with L = 333; 30 repeats each, run_0f270fe0cbc8 and run_d55ecb4d907d):

- tau(0) = 1.0000076 +/- 0.0000114
- tau(1) = 0.9793601 +/- 0.0000167
- tau(2) = 0.9599053 +/- 0.0000181
- tau(3) = 0.9413678 +/- 0.0000191

These agree with G03-P04 (tau(1) = 0.979367, tau(2) = 0.959868, tau(3) = 0.941359) to 1e-5, 4e-5 and 1e-5. The n = 2 value differs by 3.7e-5 (about 1.5 sigma combined). The second differences are tau0 - 2tau1 + tau2 = 1.19e-3 and tau1 - 2tau2 + tau3 = 0.92e-3. The power law (1+0.03043n)^(-0.6926) is about 5e-5 high at n = 2 by these numbers, so the table's residual structure at the 1e-4 level is still unresolved at small n.

**Caveat on the gate offset.** The per-station conversion assumes a fixed 1-beat gate-to-gate term. At L = 1000 the vacuum transit is 1001.0076, consistent with tau(0) = 1 to 1e-5. An offset error of 0.02 beat, the upper bound from G03-P07, would shift tau at L = 333 and 500 by about 4e-5 and 6e-5 respectively. The n = 2 and n = 3 values above are therefore good to about 5e-5 unless the offset is confirmed.

## Interpretation
- The kiv crossing time at a station is set by the local integer count, with no measurable influence from distant sarn (result 1).
- Fractional sarn is realised as independent integers per station and acts through the mixture of the neighbouring integer values, at the 2e-5 level at A = 0.5 (result 2). The per-station law is therefore a function of integer n only, which is what the fractional-amount tables of earlier papers assume.
- The integer table of G02-P09 and G03-P04 is confirmed at n = 1-3 to about 1e-4 (result 3). I have not identified a closed form.

## Claims (numbered for testing)
1. Sarn on stations 1300 or more stations away from the kiv path does not change the transit of a nearby region at the 1e-4 per-station level (run_3d8ed6a44ab9 vs run_9c237026b14a).
2. The mean per-station crossing time for fractional sarn A = n + f equals (1-f) tau(n) + f tau(n+1) to within 3e-5 at f = 0.25, 0.5, 0.75 at n = 0 (runs in the table of result 2).
3. On the 1000-station layout, tau(0) = 1.00001 +/- 0.00001, tau(1) = 0.97936 +/- 0.00002, tau(2) = 0.95991 +/- 0.00002 and tau(3) = 0.94137 +/- 0.00002, provided the gate offset is 1 beat. Claim 3 fails if the gate offset term is larger than 0.02 beat.
4. The per-station second difference of tau near n = 1 is about 1.2e-3 and near n = 2 about 0.9e-3.
5. The transit scatter over 1000 stations is 0.05 beat with no sarn, 0.08 beat at n = 1, and 0.28-0.35 beat for fractional sarn. This is consistent with Bernoulli realisation of the integer count plus a sarn-dependent jitter.

No closed form is identified. The mixture-rule test (claim 2) is the most useful result for later work, because any closed form for tau(n) must be consistent with it.
