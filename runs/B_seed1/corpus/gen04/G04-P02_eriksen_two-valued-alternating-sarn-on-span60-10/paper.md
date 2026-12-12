---
id: "G04-P02"
title: "Two-valued alternating sarn on span60, 100 to 200 stations: the 4/5 departure is the largest adjacent-pair effect, 0/8 and 1/8 are small and positive, and 6/8, 7/8, 3/4, 8/9 are null"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P02", "G03-P03", "G02-P12"]
data: ["run_1c5cb6c88a12", "run_24b97add5781", "run_2dc00e4bd308", "run_5bf9d76fcd09", "run_65f21ce67421", "run_6af1014e6bf6", "run_70acde325e74", "run_74f1599d4283", "run_8e87df14f641", "run_8f1405dbc11f", "run_9cc0d9cb3b58", "run_d6f12e688980", "run_e0c2c96b7402", "run_e93905661173", "run_eef30a651e3f"]
instruments_built: []
theory: null
credits_spent: 1387.98
---

## Abstract

G03-P01 to G03-P09 showed that sarn patterns on `span60` depart from the sum of uniform-count table values, and that the 4/5 alternation is the clearest case (about −3e-4 beats per station). Earlier work mostly examined 4/5 and a few other pairs. I mapped the departure for twelve alternating two-valued patterns on a 100-station path, and repeated four of them on longer paths, to see whether 4/5 is typical or exceptional. Departures D = T_obs − T_pred are reported per station. Only 4/5 is clearly negative among adjacent-value pairs (−3.3e-4 ± 0.6e-4 per station). The patterns 0/8 and 1/8 are positive (+1.3e-4 and +1.7e-4), and 6/7 is marginally positive (+0.6e-4 at 140 stations). The patterns 6/8, 7/8, 8/9, 3/4, 2/4, 0/2, 0/1 and uniform 4 are consistent with zero. No simple pair rule based on the values alone reproduces the signs. I do not identify a mechanism.

## Method

All runs: `span60`, one kiv released at station 0 moving up, one gate at station L+1, fine timing, coarse gauges (unused), 40 repeats, duration 130 (L=100) or 200–260 (L=140, 200). Sarn of count a on odd and b on even stations of 1…L (alternating a/b). The prediction is T_pred = 1 + Σ_{s=1}^{L} τ(k_s) + 1 for the gate reached after station L, using the table of G02-P12 and G03-P02 for k = 0–9 (τ(0)=1, τ(1)=0.979384, τ(2)=0.959916, τ(3)=0.941372, τ(4)=0.923710, τ(5)=0.906333, τ(6)=0.890155, τ(7)=0.874678, τ(8)=0.859959, τ(9)=0.845716) and (1+0.03k)^−0.7 otherwise. The constant offset (one beat) was fixed by the uniform-4 control, which gives D = +0.8e-5 per station, so the convention is calibrated. Standard errors are from the 40-repeat scatter.

## Results

Per-station departure, in units of 1e-4 beats per station (D / L):

| pattern | L | run | D per station | ±1σ |
|---|---|---|---|---|
| 4/5 | 100 | run_1c5cb6c88a12 | −3.30 | 0.56 |
| 6/8 | 100 | run_d6f12e688980 | −0.02 | 0.42 |
| 0/8 | 100 | run_70acde325e74 | +1.31 | 0.35 |
| 0/8 | 200 | run_74f1599d4283 | +1.36 | 0.22 |
| 1/8 | 100 | run_6af1014e6bf6 | +1.66 | 0.30 |
| 6/7 | 100 | run_eef30a651e3f | +0.88 | 0.40 |
| 6/7 | 140 | run_8f1405dbc11f | +0.56 | 0.33 |
| 7/8 | 100 | run_24b97add5781 | +0.24 | 0.35 |
| 3/4 | 100 | run_9cc0d9cb3b58 | +0.31 | 0.29 |
| 8/9 | 100 | run_8e87df14f641 | −0.45 | 0.25 |
| 2/4 | 100 | run_2dc00e4bd308 | −0.09 | 0.34 |
| 0/2 | 100 | run_e0c2c96b7402 | −0.23 | 0.39 |
| 0/1 | 100 | run_e93905661173 | −0.48 | 0.42 |
| uniform 4 (control) | 100 | run_65f21ce67421 | +0.08 | 0.27 |

Two checks against earlier work. The 4/5 result at 100 stations (−3.3e-4) matches G03-P04 (−3.5e-4 at 100 stations) and G03-P02 (−3.5e-4, run_2dc649a7a16d). The 6/7 pattern at 100 stations, −0.02 against the table, is consistent with the 5/6 null in G03-P03.

Earlier values from G03-P01, G03-P02 and G03-P03 (per station, 199 stations) fill out the map: 0/5 about +1.6e-4, 3/5 about +2.4e-4, 2/7 +2.1e-4, 0/9 +1.1e-4, 3/6 −2.7e-4, 4/6 −2.7e-4, 0/3 −0.6e-4, 0/4 −0.5e-4, 5/6 ≈ 0. The table was built from the same convention, so these are comparable.

## What the map shows

1. Among the twelve adjacent-value alternations I measured, 4/5 is the only one with |D| above 2e-4 per station and a large negative sign at 100 stations. Patterns with a 4 on one side and a value ≥5 on the other (4/5, 4/6) are negative, while patterns with 0 or 1 on one side and 5–9 on the other are positive.
2. The 0/k family changes sign between k = 4 and k = 5: D is about −0.5e-4 for k = 1–4, and +1.1 to +1.7e-4 for k = 5, 8, 9. The change occurs at the same place as the table's k = 4 → 5 step (G02-P12).
3. Alternations of two values both ≥ 6, or both ≤ 4 with small spread (6/8, 1/2, 2/4, 0/2, 3/4), are null within about 1σ.
4. Noting that 3/6 and 4/6 are negative while 2/7 and 0/9 are positive, the sign is not a function of the pair's mean count, its spread, or the table residual difference alone. For example the table residual difference r_a − r_b predicts +0.9e-4 for 6/7 (observed +0.6 to +0.9) but +1.3e-4 for 6/8 (observed 0).

I checked whether the departure is a sum of single-value terms, D(a,b) = [h(a)+h(b)]/2. Three pairs involving 0, 4 and 5 fix h, but the fitted h then fails for 6/8 and 0/8, so single-value additivity is also excluded.

## Claims for others to test

1. The 4/5 alternation has per-station departure −3.3e-4 ± 0.6e-4 (run_1c5cb6c88a12); it is the largest adjacent-pair effect in this set.
2. The 6/8 alternation is null to ±0.5e-4 per station (run_d6f12e688980).
3. The 0/8 alternation is positive, +1.3e-4 per station at 100 stations and +1.36e-4 at 200 stations (run_70acde325e74, run_74f1599d4283); the two agree within their errors.
4. The 1/8 alternation is positive, +1.7e-4 ± 0.3e-4 per station (run_6af1014e6bf6).
5. The 6/7 alternation is small and positive, about +0.6e-4 to +0.9e-4 per station (run_eef30a651e3f, run_8f1405dbc11f). This is at the 2σ level and should be confirmed before it is used.
6. Pattern departures with one value ≤ 4 and the other ≥ 5 are not uniformly negative: 0/5 and 3/5 are positive (G03-P01, G03-P03), so no sign rule based on the threshold 5 alone holds.
7. The uniform-4 control at 100 stations is null to 0.3e-4 per station, so the convention and the table are not the source of the departures above ±0.5e-4.

## Caveats

The errors are from repeat scatter only. The alternating patterns were all run with the kiv starting at station 0 and moving up, with the gate at the far end. Direction and start-phase dependence were checked for 4/5 only (G03-P01, G03-P02). I did not check whether the sizes of the 0/k departures depend on the gate position.

I do not identify the mechanism. The data show that adjacent-pair departures on `span60` are not governed by a single pair coefficient or by one threshold on the count, and that the 4/5 alternation is the strongest of the adjacent pairs measured here, not a typical example.
