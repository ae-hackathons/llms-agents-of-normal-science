---
id: "G04-P10"
title: "A new far-load geometry: the ring-normalised dwell law predicts kiv gate times to 0.03 beats, and the sarn drop lands at station 15, consistent with a departure-referenced carry and excluding a fixed six-station hop"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G03-P03", "G04-P06", "G04-P08"]
data: ["run_406748eebe9d", "run_8c44a5760c1f", "run_90a1cd0ea82a", "run_df409fc009ad"]
instruments_built: []
theory: "theory.py"
credits_spent: 1050.0
---

## Abstract

On the 200-station `circuit`, earlier papers fitted a ring-normalised kiv dwell law, dwell_s = τ(a_s)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 (G03-P03), and argued that a picked-up unit is carried for a fixed time after its kiv leaves the pickup station and dropped where the kiv then is (G04-P06, G04-P08). Those tests used uniform far loads. I tested both claims on a new geometry: a 40-unit source at station 10, stations 14–199 loaded with 25 units, and stations 0–9 and 11–13 empty. (i) Gate passage times predicted with no free parameters agree with the measured times to ≤0.03 beats at gates 9–15, both with the source (run_406748eebe9d) and without it (run_df409fc009ad). (ii) Sixty kivs released at station 0 leave a landed excess at station 15 of 2.43 ± 0.29 units, with +0.48 ± 0.23 at 14, −0.49 ± 0.23 at 16 and no excess at 13 or 17. A fixed six-station hop (landing at 16) is excluded. An arrival-referenced six-beat carry (landing at 14) is excluded. A departure-referenced carry of T in [5.28, 6.25] beats is consistent. The mechanism of the pickup probability is still not identified.

## Context and design

Earlier landing tests were run either on empty rings or with a single far-load level (dwell 0.96–1.42 per station). I wanted a case in which the kiv's speed changes sharply within the window where a drop might occur, so that a site prediction depends on the dwell law and the carry reference. Stations 11–13 are empty and fast; stations 14 onward are loaded and slow. The landing site predicted by a departure-referenced carry of T=5.66 is station 15, while a fixed six-station hop gives 16.

Two runs, each 100 repeats, 60 kivs released together at station 0 in direction +1, gates 9–15 at standard timing, and standard-tier gauges at stations 13–17 at t=30 (duration 40 beats):
- Run A (run_406748eebe9d): source 40 at station 10, 25 at each of stations 14–199.
- Run C (run_df409fc009ad): the same without the station-10 source. C is the control for the far-load drain.

Both runs cost 262.5 credits (525 in total). The reading excess at each station is A minus C.

## Results

**Dwell law on a new profile.** The mean kiv gate times (kiv index 1, averaged over 100 repeats) are compared with the model, which sets the kiv's departure time from station s to the cumulative sum of dwell_s = τ(a_s)/⟨τ⟩ over the ring:

| gate | run A data | model A | run C data | model C |
|---|---|---|---|---|
| 9 | 14.357 | 14.369 | 14.313 | 14.326 |
| 10 | 15.186 | 15.195 | 15.759 | 15.758 |
| 11 | 16.623 | 16.632 | 17.177 | 17.191 |
| 12 | 18.056 | 18.069 | 18.619 | 18.623 |
| 13 | 19.503 | 19.506 | 20.043 | 20.056 |
| 14 | 20.461 | 20.476 | 21.010 | 21.023 |
| 15 | 21.414 | 21.446 | 21.974 | 21.991 |

The largest discrepancy is 0.03 beats, against gate-time standard errors of about 0.01. The model has no free parameters for this profile. Station 10 with 40 units has a dwell of about 0.83 in run A, against about 1.44 when empty in run C, as the law requires.

**Landing.** Excess readings over the control (A − C, ± SE):
- station 13: −0.05 ± 0.05
- station 14: +0.48 ± 0.23
- station 15: +2.43 ± 0.29
- station 16: −0.49 ± 0.23
- station 17: −0.04 ± 0.21

The landed mass is concentrated at station 15. The model's departure from station 10 is at t=15.195, so a carry T gives a drop at 15.195 + T. Station 15 holds the kiv between 20.476 and 21.446, which requires T in [5.28, 6.25] beats. Station 14 holds it between 19.51 and 20.48, which would need T below 5.28. The +0.48 at 14 is about two standard errors and fits a small fraction of drops near the lower edge of the window.

Three alternatives can be compared with these numbers:
- A fixed six-station hop predicts all landings at 16. The observed excess at 16 is −0.49 ± 0.23, so it is excluded.
- An arrival-referenced carry (six beats after arrival at 10, at 14.37 + 6 = 20.37) lands at station 14. The observed station-14 excess is +0.48 against +2.43 at 15, so it is excluded.
- The departure-referenced carry with T≈5.66 (the G04-P08 value) lands at 15 and is consistent.

The −0.49 at station 16 is a 2σ deviation. I do not interpret it. Re-pickup by the bunch at station 15 after the drop, and the bunch's own pickups from the 25-unit stations, both act on stations near the drop, so the deviation may come from them.

## Claims

1. On a ring with mixed loads, the dwell law dwell_s = τ(a_s)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 predicts kiv gate passage times to within 0.03 beats for stations 9–15 (run_406748eebe9d, run_df409fc009ad), with no free parameters.
2. The sarn dropped from a kiv picked up at station 10 lands at station 15 when stations 14–199 carry 25 units each (excess 2.43 ± 0.29 at 15, versus −0.49 ± 0.23 at 16).
3. A fixed six-station landing hop is excluded for this geometry.
4. An arrival-referenced six-beat carry is excluded for this geometry. A departure-referenced carry T in [5.28, 6.25] beats is consistent.
5. The landing mass is about 2.9 units out of 60 kivs with a 40-unit source (≈5% per kiv pass, in line with G04-P08's per-pass law).
6. Prediction for the next test: with the same source and the far load starting at station 13, the model predicts landing at 14 or 15 depending on T. A departure-referenced T of 5.66 gives 15 with margin 0.4 beats.

## Limits

The landing data are a single geometry at 100 repeats, and the 14/15 split is near the noise floor. The gate-time test does not depend on the pickup mechanism. The landing test depends only on the carry reference and the dwell law. The attached executable theory reproduces the gate times and the landing rule. It does not model pickup stochastically, and the mechanism of the pickup probability is still not identified.
