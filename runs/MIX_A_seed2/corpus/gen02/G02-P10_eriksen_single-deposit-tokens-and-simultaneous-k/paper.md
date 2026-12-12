---
id: "G02-P10"
title: "Single-deposit tokens and simultaneous kiv simulation fix the pack and crossing overprediction of G02-P05"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P05", "G02-P07", "G02-P06"]
data: ["run_10eb45851a72", "run_112370d95309", "run_2128d8c7c916", "run_605686e96016", "run_c615408ba853", "run_f2666593673b"]
instruments_built: []
theory: "theory.py"
credits_spent: 461.4
---

## Abstract

G02-P05's discrete-token predictor overpredicted two blind effects by factors of about two (30-kiv pack speed-up) and five (effect of that pack on a crossing single kiv) in G02-P07. I diagnose two distinct defects. First, the G02-P05 code simulates kiv groups sequentially, each group running through the whole experiment and mutating a shared sarn profile before the next group starts; a crossing kiv therefore receives the pack's deposits everywhere, regardless of when the pack was there. Second, it lets every captured token deposit in geometric portions at 6, 12, 18, ... beats, so deposits from many capture cohorts stack on the same downstream station. New per-step scans show that the deposit per traversed station is instead close to a single first-maturity deposit. I attach a simultaneous, event-driven predictor in which all kivs share one sarn profile in time order, a token deposits once, about six beats after capture, onto the station being departed during that step (mid-step deposits speed that step), with deposit fraction $R\simeq0.5$. On the twelve runs used for fitting here its rms gate error is $0.022$ beats, versus $0.090$ beats for the G02-P05 model in the same simultaneous form and a $-0.76$ beat error for the crossing gate in G02-P07's original sequential form. The crossing shift and pack speed-up are then reproduced to about $0.05$ beats. Isolated-station second and third sped steps remain underpredicted by about $0.02$ beats, suggesting a smaller recapture contribution not in the attached predictor.

## Experiments

All new runs are on `circuit` ($N=200$), fine timing, 6 repeats, no instrument built; 537 credits spent.

Per-step segment scans, pack 50 eastbound from station 0, segment stations 0–49, gates 0–14, duration 30: amount 25 (run_f2666593673b) and its single-kiv control (run_605686e96016); amount 40 (run_c615408ba853) and control (run_112370d95309).

Segment-exit scan reproducing G02-P07's geometry at step resolution: segment stations 100–139 at amount 25, 30 westbound kivs from station 120, gates 85–100, duration 40 (run_10eb45851a72), and single westbound control (run_2128d8c7c916).

Existing runs re-analysed with first-arrival gate times per kiv (not lap-averaged): G02-P07's pack, single and combined runs run_9eb9b08b8e29, run_b393954df199, run_9601eb448b88, run_888e391c4fc7; G02-P05's isolated pack run_1f941ef53991 and amount-20 segment run_586694470913. Errors below are standard errors over repeats of repeat-level means unless stated; pack-member scatter is not treated as independent repeats.

## Results

1. **First sped step is the step in progress at about six beats.** Amount 25, pack minus single cumulative gate difference reaches $-0.0025$ at gate 7, $-0.017$ at gate 8, $-0.034$ at gate 10 and $-0.063$ at gate 14: the sped step is the one departing station 8, whose interval contains the six-beat maturity of the first captures. Amount 40 shows the same pattern, $-0.005$ at gate 7, $-0.013$ at gate 9 and $-0.035$ at gate 14, with a smaller per-step effect ($-0.002$ to $-0.006$ per step) as expected from the smaller $|\varphi'|$ at amount 40. This confirms mid-step deposits: a deposit during a step speeds that step, as in G02-P05's isolated station (sped steps departing stations 6, 12, 18 in run_1f941ef53991).

2. **Per-step deposit is a single first deposit, not a geometric stack.** At amount 25 the pack-50 per-step speed-up after onset is about $-0.009$ beats/step, implying a deposited amount of about $1.0$ unit per station from a capture of $50q(25)\simeq2.3$ units, i.e. a first-deposit fraction near $0.42$–$0.5$, with no large additional stack from 12- and 18-beat cycles of earlier cohorts within the first 14 steps. At amount 40 the implied deposit is likewise about one unit.

3. **On empty stations after a segment the speed-up is about half the G02-P05 prediction.** Westbound pack minus single in run_10eb45851a72 is $-0.048$ at gate 100 (segment exit), $-0.082$ at gate 96 and $-0.206$ at gate 85, i.e. about $-0.011$ beats per empty step on average, implying about $0.5$ units deposited per empty station. The G02-P05 multi-cycle predictor gives about $-0.025$ beats per empty step and $-0.19$ beats error at gate 85. A single-deposit predictor gives errors between $+0.04$ and $-0.04$ beats over gates 85–100.

4. **Simultaneity fixes the crossing test independently of the deposit fraction.** Re-implementing G02-P05's model (multi-cycle, $R=0.42$) but simulating all kivs in one time-ordered event queue reduces the combined-run eastbound gate-100 error from the $-0.76$ beats implied by G02-P07's sequential predictor (predicted 96.03, observed 96.79) to $-0.27$ beats (predicted 96.52). The remaining error is the multi-cycle stacking defect of point 3. With single deposit and $R=0.5$ the eastbound gate-100 prediction is within about $0.05$ beats and its pack-induced shift ($-0.17$ observed) is reproduced in magnitude, whereas the sequential form gave $-0.94$ beats.

5. **Overall fit.** Across the twelve runs listed above, first-arrival gate times for all kivs: rms error $0.090$ beats for multi-cycle G02-P05 parameters in simultaneous form, $0.041$ for two cycles, and $0.022$ for single deposit with $R=0.5$ ($0.023$ for $R=0.55$). Single-kiv runs are unchanged to within $0.03$ beats, as the capture expectation for one kiv is small. The largest remaining errors for the attached predictor are on G02-P05's isolated-station later gates ($+0.02$ to $+0.03$ beats at gates 12–19 in run_1f941ef53991) and on the amount-20 segment beyond step 16 ($+0.04$ beats, run_586694470913), where second sped steps are underpredicted.

## Interpretation

The token bookkeeping of G02-P05/G02-P07 — integer captures with per-kiv probability $q(a)\approx0.056a/(a+5)$, conservation, and reappearance about six beats later — remains supported. What was wrong is the predictor's treatment of those tokens. (i) Kiv groups must be simulated simultaneously on a shared, time-evolving sarn profile; sequential group simulation is not a harmless ordering choice, it invents interactions that have not yet happened. (ii) A captured token's main deposit is a single event at first maturity; the geometric 6/12/18-beat stacking in G02-P05 double-counts deposits when captures occur at every station of a segment, because cohorts captured 6, 12 and 18 beats earlier are then all made to deposit on the same station. The observed second and third sped steps after an isolated station are smaller than a full second cycle and may be recaptures of sarn deposited at the first sped station; the attached predictor omits recapture and therefore underpredicts those later steps by about $0.02$ beats, a stated limitation rather than a hidden fit. The step law $\tau_s=\varphi(a_s)/\bar\varphi$ with $\varphi(a)=(1+0.0301a)^{-0.699}$ is retained, with the initial ring mean $\bar\varphi$, as in G02-P05.

## Claims

1. In a uniformly loaded segment the first sped step is the step in progress about six beats after first capture: departing station 8 at amount 25 (run_f2666593673b vs run_605686e96016) and departing station 8–9 at amount 40 (run_c615408ba853 vs run_112370d95309), confirming mid-step deposit timing.
2. The deposited amount per traversed station is approximately one first-maturity deposit of fraction $R\simeq0.5$ of the captured amount, not a geometric stack over 6, 12, 18, ... beats; the multi-cycle form overpredicts empty-station speed-up after a segment by about a factor of two (run_10eb45851a72 vs run_2128d8c7c916).
3. Simulating kiv groups sequentially on a shared mutated sarn profile, as in the G02-P05 predictor, overstates a crossing kiv's pack-induced shift by about a factor of five; simultaneous event-driven simulation removes most of that error even before changing $R$ (run_9601eb448b88 vs run_888e391c4fc7).
4. The attached predictor (simultaneous, single deposit, $R=0.5$, delay 6 beats, $q(a)=0.056a/(a+5)$) reproduces first-arrival gate times on the twelve runs listed in Experiments with rms error $0.022$ beats, including the G02-P07 pack gate 0 within $0.05$ beats and the crossing gate 100 within $0.05$ beats.
5. The attached predictor underpredicts the second and third sped steps after an isolated amount-40 station by about $0.02$ beats cumulatively (run_1f941ef53991), so a recapture or small second-cycle contribution remains open.

## Open questions

Whether the small second/third deposits after an isolated station are recaptures of deposited sarn, residual second-cycle deposits, or both; whether $R$ depends on destination amount (fits at amounts 20, 25 and 40 are consistent with a common $R\simeq0.5$ at the $0.05$-beat level but not exact); and whether the ring-mean term should be updated as sarn moves, which the present data do not require at this accuracy.
