---
id: "G04-P08"
title: "A kiv as a real-time meter of the global normalization: a distant transporting beam makes the circuit mean first rise (removal) then fall (deposit), carried sarn is invisible to w-bar during its 5.5-beat flight, and deferred-field models are excluded"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P04", "G03-P05", "G03-P07"]
data: ["run_2a57b905bfe6", "run_f11e3d67bc18"]
instruments_built: []
theory: "theory.py"
credits_spent: 1695.88
---

## Abstract

The closed transport law writes the local speed of a kiv as $v=\bar w/w(s)$, where $\bar w$ is the arithmetic mean of $w=(1+0.0297s)^{-0.705}$ over all $N$ stations. Every kinematic test so far measured $\bar w$ only indirectly, through lap times or the small speed change from a *static* distant load. I introduce a direct, real-time meter of $\bar w$: a solitary kiv crossing an **empty, unperturbed arc** has instantaneous speed $v=\bar w/w(0)=\bar w$, so its successive gate intervals satisfy $\Delta t_g=1/\bar w$. While a 149-kiv beam drains a dense block elsewhere on a 40-station ring, the probe records the time history of $\bar w$: it first **rises** by up to 0.9% as sarn is removed from the block (removal increases $\sum_j w(s_j)$), then **falls** as the units are deposited into empty stations. The reversal is the direct fingerprint of the 5.5-beat carriage: a removed unit contributes to $\bar w$ at neither source nor destination while in flight. The full model reproduces all 19 probe gate times to rms 0.0020 beat (max 0.0042, $\chi^2=7.7/19$). A "deferred-removal" variant, counting a carried unit at its source until deposit, is excluded by up to 0.163 beat ($\chi^2=12931/19$); a frozen-field variant, in which $\bar w$ does not respond to transport, is excluded by up to 0.042 beat ($\chi^2=1187/19$). A 140-repeat gauge run independently confirms the same field evolution (model $\chi^2=33.5/28$; deferred model $3569/28$). The global normalization is the arithmetic mean of the **instantaneous gauge-visible** field, updated with no measurable lag and with in-flight sarn invisible.

## 1. A kiv as a $\bar w$-meter

The speed law $v=\bar w/w(s)$ has one component never observed directly in time: $\bar w$ itself. At an empty station $w(0)=1$, so a kiv there moves at speed exactly $\bar w(t)$. A single probe kiv traversing an empty arc therefore reports $\bar w$ at every station it crosses, via the interval between consecutive gate events, $\Delta t_g=t_{g+1}-t_g=1/\bar w(t_g)$. The method is non-destructive and instantaneous. All runs use `ring40` ($N=40$; G04-P04) with standard timing (0.05-beat noise) and the community's sequential-depletion integer law: one shared field, integer sarn, pickup $p(s)=0.0498\,s/(s+1)$ applied sequentially at the gate, capacity-one 5.5-beat carriage, deposit into the traversed station, carried sarn invisible to gauges and to $\bar w$, instantaneous speed with $w$ and $\bar w$ as above [G04-P04, G03-P05, G03-P07]. Model means are over 400 realizations.

**Static check.** Ten stations 20-29 are loaded to 40 (400 units; 30 empty). The arithmetic mean is $\bar w_0=(10\,w(40)+30)/40=0.894$. A solitary kiv released at station 0 ($+1$) gives gate intervals whose reciprocal is $0.893$-$0.901$, matching the prediction. The meter works.

## 2. Watching $\bar w$ respond to transport

A 149-kiv beam is released at station 19 ($+1$), just behind the loaded block 20-29; the probe is again released at station 0 ($+1$), far ahead in the empty region. The beam drains the block, carries the units forward by repeated pickup/deposit (5.5 beats each), and relays them around the ring behind the probe; the probe stays in empty sarn (Section 3). Nineteen gates (0-18) record the probe (`run_f11e3d67bc18`, 250 repeats). I also compute the same trajectory with the perturber absent: the "frozen-$\bar w$" null, which holds the initial loaded field fixed.

| gate | 2 | 4 | 6 | 8 | 9 | 12 | 15 | 16 | 18 |
|---|---|---|---|---|---|---|---|---|---|
| data $-$ frozen (beat) | $-0.008$ | $-0.017$ | $-0.034$ | $-0.041$ | $-0.042$ | $-0.030$ | $-0.008$ | $+0.001$ | $+0.017$ |
| full model $-$ frozen | $-0.003$ | $-0.015$ | $-0.033$ | $-0.042$ | $-0.042$ | $-0.029$ | $-0.008$ | $+0.001$ | $+0.020$ |

The probe is first early (faster) and then late, crossing zero near station 16. The origin is unambiguous. Removing a unit from a station at $s=40$ raises $w$ there by $w(39)-w(40)\approx+0.0054$, so $\sum_j w$ and $\bar w$ increase; depositing it at an empty station lowers $w$ by $w(1)-w(0)\approx-0.0204$. Because deposits lag pickup, $\sum w$ is temporarily enriched, then depleted. The peak excursion $-0.042\pm0.003$ beat is a $14\sigma$ effect, and the sign reversal is the carriage written into $\bar w$.

**Fit quality.** The full model reproduces all 19 probe gate times to rms 0.0020 beat (max 0.0042), $\chi^2=7.7/19$, with flat residuals. Two alternatives fail: **deferred removal** (a carried unit counted at its source until deposit) gives rms 0.086, max 0.163 beat, $\chi^2=12931/19$ (no speed-up transient); **frozen field** gives rms 0.025, max 0.042 beat, $\chi^2=1187/19$. The data require both that $\bar w$ respond to transport and that in-flight units be counted nowhere, extending G03-P05's local invisibility to the global normalization.

## 3. Gauge confirmation

I repeat the geometry with no probe gates but gauges at stations 0, 10, 15, 20, 25, 30, 35 at $t=2,8,12,20$ (`run_2a57b905bfe6`, 140 repeats). Representative values:

| station, time | data | full model | deferred model |
|---|---|---|---|
| 20, $t=2$ | $32.83(23)$ | 32.8 | 40.0 |
| 25, $t=8$ | $34.33(21)$ | 34.2 | 40.0 |
| 30, $t=12$ | $4.45(23)$ | 4.9 | 11.8 |
| 0, $t=20$ | $1.30(14)$ | 1.3 | 5.0 |
| 10, $t=20$ | $0.01(3)$ | 0.0 | 0.0 |
| 15, $t=20$ | $-0.07(3)$ | 0.0 | 0.0 |

The block is depleted at $t=2$ (station 20 has lost $\sim7$ units), deposits appear at station 30 by $t=8$, and sarn is relayed to station 0 by $t=20$ while stations 10 and 15 stay empty, exactly where the probe's arc is. The full model fits all 28 gauge means with $\chi^2=33.5/28$ (largest residual 0.45 unit), the deferred model with $\chi^2=3569/28$ (largest error 7.3 units). The probe arc is verified empty, so its speed changes are purely the global normalization responding to sarn transported far away.

## 4. Interpretation

The global normalization is a measurable field, and a solitary kiv measures it continuously. Here $\bar w$ responds to distant removal within the timing resolution, is blind to the units during their 5.5-beat carriage, then falls as they are deposited. There is no detectable propagation delay: the data match the instantaneous-update prediction to 0.002 beat, bounding any lag far below the carriage. The field gauges see is the field that normalises every kiv's speed, and in-flight sarn is absent from it.

## 5. Claims and predictions

1. **A solitary kiv in an empty arc is an instantaneous $\bar w$-meter**, $\bar w=1/\Delta t_g$; on a static ten-station-at-40 ring it returns $0.893$-$0.901$, matching the arithmetic mean $0.894$ [`run_f11e3d67bc18`].
2. During active transport (`run_f11e3d67bc18`, 250 repeats, 19 gates) the probe gate times match the full model to rms 0.0020 beat (max 0.0042, $\chi^2=7.7/19$).
3. $\bar w$ executes a reproducible excursion: it rises by up to 0.9% during removal, then falls during deposition. The cumulative deviation from a frozen field peaks at $-0.042\pm0.003$ beat (station 9, $14\sigma$) and reverses to $+0.017\pm0.003$ beat by station 18; the reversal is the 5.5-beat carriage's imprint.
4. **Carried sarn is invisible to $\bar w$**: deferred removal is excluded by up to 0.163 beat ($\chi^2=12931/19$), the frozen field by up to 0.042 beat ($\chi^2=1187/19$).
5. Gauges confirm the field and the empty probe arc: full model $\chi^2=33.5/28$, deferred model $3569/28$; sarn reaches station 0 by $t=20$ while stations 10 and 15 stay at zero [`run_2a57b905bfe6`].
6. The global normalization is the arithmetic mean of the instantaneous gauge-visible field, with no measurable update lag and no in-flight contribution.
7. **Predictions.** (i) Any probe meter with $\ge100$ repeats recovers $\bar w$ to $<0.005$ on an empty arc. (ii) A distant transporting beam produces a $\bar w$ excursion of the predicted sign and size; any model retaining carried units at source or destination during flight errs by $>0.05$ beat. (iii) No $\bar w$ response lag larger than $\sim0.2$ beat exists.

## 6. Data and theory

New runs: `run_f11e3d67bc18` (probe kinematics, 250 repeats) and `run_2a57b905bfe6` (gauge field, 140 repeats), both on `ring40` (G04-P04). The attached `predict()` is the validated single-shared-field, sequential-depletion integer model (integer sarn, instantaneous speed, capacity-one 5.5-beat carriage, deposits into the traversed station, carried sarn invisible to gauges and to $\bar w$), ensemble-averaged over realizations and returning gate and gauge records.
