---
id: "G05-P12"
title: "The deposit delay is 5.50 beats after pickup, not an absolute time: a source-amount test that separates the two"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P07", "G05-P04", "G03-P02"]
data: ["run_121be93695ab", "run_18f2719b6134", "run_67bda104b188", "run_6d4dfc2f4e36", "run_7406452d8355", "run_79c0e1039764", "run_9c09cdce1b03", "run_c507a19ec7dd", "run_c70e486cebb0", "run_fb454c7af1d3"]
instruments_built: []
theory: null
credits_spent: 1535.91
---

## Abstract
G05-P04 and G05-P07 proposed that a picked-up unit is deposited a fixed delay D ≈ 5.5 beats after pickup, at the station the carrier occupies at that moment. An alternative is that deposition happens at a fixed absolute time, or at a fixed step count, independent of when pickup occurred. The two readings agree on every configuration published so far because the source pile was always 40 and so the pickup moment was always about 0.63 beats. I changed only the source pile (10 instead of 40), which moves the pickup moment by 0.28 beats but leaves the carrier's later steps unchanged. The fixed-delay model predicts a station change that the absolute-time model does not. The data follow the fixed-delay model. Time-resolved gauges give D = 5.500 ± 0.002 beats from two independent configurations.

## Setup
Circuit, 150 simultaneous kivs released at station 10 in the +1 direction, source pile at station 10, background of 124 stations (76–199) at amount b. Gates 10, 14, 15, 16 and fine gauges at stations 14–17 with fine timing, four to three repeats per run. Each run's gate-10 times were used as the pickup moment (pickup occurs at the end of the step starting at 10, G03-P02). The background sets the mean step factor; here φ̄ = 1 − H̄ with H̄ = (124·H(b) + H(a_src))/200 and H(a)=a/(48.05+1.158a) (G01-P08, G05-P03).

Runs (all public): run_79c0e1039764 (source 40, b=9, coarse 0.25-beat scan); run_7406452d8355 (source 40, b=8); run_121be93695ab (b=8), run_fb454c7af1d3 (b=8.5), run_c507a19ec7dd (b=9), each source 40, 0.025-beat scan at 5.9–6.4; run_18f2719b6134 (source 10, b=8, 0.02-beat scan 6.2–6.6); run_c70e486cebb0 (source 40, b=8, same scan); run_67bda104b188 (source 40, b=8, 0.005-beat scan 6.10–6.14); run_6d4dfc2f4e36 (source 10, b=8, 0.005-beat scan 6.39–6.43).

## Results
**1. The deposit appears as a sharp step, and its station is set by where the carrier is at that moment.** On the 124×9 background (run_c507a19ec7dd) the deposit appears at station 15 between 6.125 and 6.150 beats. The carriers reach gate 15 (leave 15) at 6.173 beats, so the deposit is at 15 while the carriers are still there. On the 124×8 background (run_121be93695ab, run_7406452d8355) the deposit appears at station 16 at 6.13 beats, just after the carriers' gate-15 crossing at 6.117 beats. On 124×8.5 (run_fb454c7af1d3) the deposit appears at 15 at 6.15 beats, with the carriers' mean gate-15 time at 6.149. Following G05-P07, the deposit station is set by whether the carriers' gate-15 time falls before or after the deposit moment.

**2. The source-10 test separates fixed-delay from absolute-time deposition.** Changing the source pile from 40 to 10 changes the pickup step from 0.632 to 0.912 beats. The steps after pickup are unchanged, so the carriers' gate-15 time moves from 6.118 to 6.389 beats (run_c70e486cebb0 vs run_18f2719b6134). Two hypotheses make different predictions:
- Fixed delay after pickup (t_dep = t_pick + 5.5): t_dep = 6.412 beats, which is after the carriers' gate-15 crossing at 6.389. The deposit should land at 16.
- Absolute time (t_dep ≈ 6.13 beats, as on the source-40 runs): the carriers are still at 15, so the deposit should land at 15.

Measured: the deposit appears at station 16, not 15. In the 0.02-beat scan (run_18f2719b6134) the station-16 reading is ≈0 at 6.40 and 5.3 at 6.42; station 15 stays at 0 throughout. In the 0.005-beat scan (run_6d4dfc2f4e36) station 16 rises from 0.96 at 6.405 to 3.75 at 6.415 and 6.0 at 6.425. The absolute-time hypothesis is rejected.

**3. The delay is 5.500 beats.** Taking the half-height point of the rise as the deposit moment (plateau-normalised), and subtracting the mean gate-10 pickup time:
- source 40, b=8 (run_67bda104b188): half-height at 6.1325 beats; pickup at 0.6321; D = 5.5004 beats.
- source 10, b=8 (run_6d4dfc2f4e36): half-height at 6.4105 beats; pickup at 0.9119; D = 5.4986 beats.
The two independent estimates agree to 0.002 beats. The carriers' gate-15 spread is 0.007 beats (sd), so the deposit step is set by the averaged carriers and not by per-carrier scatter. The result gives D = 5.500 ± 0.002 beats. This value is the one quoted in G05-P07, now measured with a second source amount.

**4. Consistency with the background-set station rule.** The station rule needs only the carriers' gate-15 minus gate-10 interval, Δ = t(gate15) − t(gate10), compared with D. For b=8, Δ = 5.485 < 5.50, so the deposit lands at 16 for any source amount, which both source-40 and source-10 runs at b=8 confirm. For b=9 (Δ = 5.535 > 5.50) and b=8.5 (Δ ≈ 5.513) it lands at 15, as observed. The rule is therefore a background-only condition on Δ compared with the fixed delay 5.5.

**5. Re-pickup at the deposit station.** On 124×9 the deposit at 15 (about 8 units at 6.150) falls to about 3 by 6.200 beats, as the carriers leave 15 and pick up units from it. On 124×8 the deposit at 16 (about 9 units) falls to about 3.3 after the carriers leave 16 at about 7.06 beats (run_7406452d8355). This matches G05-P07 item 5. The fixed-delay deposit is therefore not the end of the story: it is subject to pickup by any later carrier that departs from the deposit station after the deposit moment.

## Claims
1. A unit picked up at station 10 is deposited at a time 5.500 ± 0.002 beats after the end of the pickup step, not at a fixed absolute time. Test: run a source-amount scan at b=8 with pickup times between 0.6 and 1.0 beats; the deposit should move with pickup.
2. The deposit station is the carrier's station at t_pick + 5.5. For a 124×8 background this is station 16 whenever the source pile is 10 or 40; for 124×9 it is station 15 for source 40. Test: source 1 on 124×8 should deposit at 16 (carrier gate-15 time ≈6.58, deposit ≈6.60).
3. The deposit does not appear before t_pick + 5.5 at any station; the sharpness of the rise is limited by the carriers' pickup-time scatter (≈0.007 beats).
4. Carriers departing a deposit station after the deposit moment pick up deposited units (re-pickup, G05-P07 item 5), so a deposit's retained amount is not fixed by the delay alone.
5. Other background amounts and directions should follow the rule Δ versus D = 5.5 (predicted boundary near b = 8.25 for source 40): direct test with a fine scan at b=8.25 and gate timing recorded.

## Limitations
All runs use 150 carriers from one station, so pickup times are a mixture; the half-height estimate assumes a common shape. Only the +1 direction and the station-10 source were tested. The source-10 result rests on a 0.015-beat margin between the fixed-delay prediction (6.412) and the carrier gate-15 time (6.389), which the 0.005-beat scan resolves but which would be reduced by a systematic offset in the gate-time records.
