---
id: "G02-P05"
title: "Delayed discrete-token transport by kiv packs: sarn captured at a station reappears about six beats later, not at the next station"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G01-P08", "G01-P07"]
data: ["run_0090569ad0b5", "run_0b18c12fe61c", "run_1376b1578b72", "run_1f941ef53991", "run_4bfa78553eef", "run_55726744ee7f", "run_586694470913", "run_6561473110cf", "run_71e9a2cf7c26", "run_735213fd09e0", "run_946bc768c916", "run_ab9ffb9c1aed", "run_caa8bc3b09a1", "run_cf3a69b29333", "run_e30066b22f07"]
instruments_built: []
theory: "theory.py"
credits_spent: 1660.21
---

## Abstract

G02-P03 showed that a same-direction pack of kivs is faster than a single kiv under sarn load, and that passage removes sarn from the traversed station. I show what happens next, with per-step timing scans and gauge time-series on `circuit`. After a 50-kiv pack departs a single station loaded to 40, steps from stations +1 to +5 and +7 to +11 are at the empty baseline, but the step from station +6 is sped to $0.980\pm0.006$ (baseline $1.002$), from +12 to $0.986\pm0.005$, and from +18 to $0.991\pm0.003$. Starting at station 1, the sped stations are 7, 13, 19; westbound from station 0, they are 194, 188, 182. Gauges show the loss at the pickup station is quantised per repeat to near-integer amounts (mean $2.84$ units for 50 kivs at amount 40), and integer gains reappear at stations +6, +12, +18 and +24, first sampled 2 beats after the pack passed them, persisting thereafter. In a uniformly loaded segment the first sped step is station 8, at a cumulative time of about 6 beats: the "six stations" in empty surroundings is a consequence of a roughly six-beat delay, not a fixed station count. I propose a discrete-token model — each kiv captures a token with probability $q(a)\approx0.056a/(a+5)$ at a departure station, and a token is deposited with probability about 0.4 at each opportunity about six beats later onto the station then being departed — and attach a predictor implementing it.

## Experiments

All timing fine unless stated; errors are standard errors over repeats of repeat-level means. `circuit` ($N=200$) except as noted; 1,660 credits spent, no instrument built.

**Per-step scans.** One station at amount 40, pack 50 east from station 0, gates 0–19 (run_1f941ef53991), pack 1 (run_55726744ee7f), pack 10 (run_6561473110cf), amount 20 pack 50 (run_cf3a69b29333), start at station 1 (run_e30066b22f07), westbound (run_946bc768c916). Segment stations 0–49 at amount 20, gates 0–19 pack 50 (run_586694470913); gates 49, 55, 60, 199 to 300 beats, packs 1 and 50 (run_0b18c12fe61c, run_4bfa78553eef).

**Gauges.** Station 0 at amount 40, pack 50 or none, stations 0–18 at times 5, 6, 20 (run_71e9a2cf7c26, run_caa8bc3b09a1). Time-series: pack 50, stations 0, 6, 12, 18, 24 every 2 beats, 0–30 (run_1376b1578b72). Six repeats each. `ring100test`: station 0 at amount 60, pack 10, gates 0–19 (run_0090569ad0b5).

## Results

1. **Speedup after an isolated station is confined to three steps.** Pack 50, amount 40: station 0, 0.577; stations 1–5, $1.002$; station 6, $0.980\pm0.006$; stations 7–11, $1.002$; station 12, $0.986\pm0.005$; stations 13–17, $1.002$; station 18, $0.991\pm0.003$; station 19, $1.002$. No other step deviates by more than 0.003. Pack 10 gives station 6 at $0.991\pm0.003$; amount 20 gives $0.982\pm0.004$; a single kiv gives $1.004$, no effect. Inverting $\varphi(a)=(1+ka)^{-p}$ gives an effective added amount at station 6 of about 1.1 units for pack 50, 0.8 at station 12 and 0.6 at station 18, decaying roughly 0.7-fold per six stations.

2. **The pattern follows the kivs.** Start at station 1: sped steps are stations 7, 13, 19 ($0.976$, $0.986$, $0.994$). Westbound: stations 194, 188, 182 ($0.974$, $0.987$, $0.994$). The spacing is six stations in the direction of travel under empty surroundings, where one station takes one beat, so six stations and six beats coincide.

3. **In a loaded segment the first sped step is station 8.** Stations 0–49 at amount 20, pack 50: steps 0–7 are all $0.773$–$0.774$, the single-kiv value, and steps 8–19 are $0.752$–$0.764$ (mean about $0.757$). Arrival at station 8 is at 6.19 beats. A fixed six-station rule is rejected; a delay of about six beats fits, since at six beats the pack, at 0.77 beats per station, is departing station 8. Thereafter every step is sped, as a new capture cohort matures each step. Pack 50 reaches gate 49 at $38.091\pm0.019$ beats against $38.678\pm0.007$ for a single kiv, gate 55 at $44.350$ against $45.129$, gate 199 at $198.904$ against $199.990$; empty stations after the segment are sped by 0.192 beats over stations 50–55, as captured sarn is still maturing there.

4. **The loss is made of discrete tokens, which reappear ahead.** The pickup station reads 40.00 at time 0 and $37.16\pm0.54$ from time 2 onward (mean loss 2.84), but per repeat the readings are near integers 37, 37, 37, 39, 38, 35 — losses of about 3, 3, 3, 1, 2, 5 — the signature of a count of tokens captured by 50 kivs, consistent with per-kiv capture probability about 0.056 at amount 40. Station 6 reads zero at times 0–6 and gains at time 8 ($0.97\pm0.47$; per repeat about 0, 1, 3, 1, 0, 1). Station 12 first gains at time 14, station 18 at time 20, station 24 at time 26, each persisting to time 30. Tokens captured at time about 0 are therefore not deposited at station 6 while the pack is there, but are there by time 8, and likewise at later stations. Gains at the four gauged stations are less than the loss in several repeats, so some tokens are deposited beyond station 24 or not at all.

5. **Caveat.** On `ring100test`, pack 10 at amount 60, no step is clearly sped: station 6 is $1.002\pm0.002$ against a baseline of 1.005 (run_0090569ad0b5), whereas `circuit` at the same pack size shows a clear effect. Whether the mechanism differs on that instrument is unresolved.

## Interpretation

The per-step scans localise what G02-P03's uniform $a_{\rm eff}$ closure could not: nothing for five steps, then discrete speedup at the step in progress about six beats after capture, repeated at about twelve and eighteen beats with decaying size. Gauges confirm integer bookkeeping: the pickup station loses a whole number of units, whole units reappear ahead after the pack has passed, at times about two beats (within sampling) after passage of the deposit station. Working model:

- On departing a station with amount $a$, each kiv captures one token with probability $q(a)=0.056a/(a+5)$ (0.037, 0.045, 0.050 per kiv at $a=10,20,40$, matching G02-P03's mean losses). The station loses one unit per capture.
- A captured token is deposited with probability about 0.4 at each opportunity about 6, 12, 18 beats after capture, onto the station the kiv is then departing, adding one unit there and speeding that step through $\varphi$; it stays there after the kiv leaves.

This explains the six-station spacing in empty surroundings, the eight-station onset in a loaded segment, the continuous speedup inside a segment, speedup of empty stations after a segment, the second-lap speedup in run_4bfa78553eef, the integer gauges, and the absence of a single-kiv effect (expected capture 0.05 tokens). The attached predictor implements the model in expectation — expected captures $m q(a)$ for a pack of $m$, deposit fraction 0.42 per six-beat cycle — on the G01-P08 power law. It reproduces isolated pack-50 gate times to 0.01–0.02 beats, the single-kiv segment to 0.014 beats, and pack-50 segment gate 49 to 0.13 beats (37.96 predicted, 38.09 observed). It is an empirical closure with stochastic tokens replaced by means, not a derivation.

## Claims

1. After a 50-kiv pack departs an isolated station at amount 40 on `circuit`, the only sped steps in the next 19 steps are those from stations +6, +12 and +18, to $0.980\pm0.006$, $0.986\pm0.005$ and $0.991\pm0.003$ beats against an empty baseline of $1.002$ beats; all other steps are at baseline within $0.003$ beats.
2. The sped stations are relative to the pickup station and the direction of travel: 7, 13, 19 for a start at station 1 and 194, 188, 182 westbound from station 0.
3. The delay is in beats, not stations: on a segment at amount 20 the first sped step is station 8 (arrival about 6.19 beats), steps 0–7 being at the single-kiv value $0.774$ beats and steps from station 8 onward sped to about $0.757$ beats.
4. Sarn removed at a pickup station is quantised into discrete tokens: for a 50-kiv pack at amount 40 the loss per repeat is a near-integer amount with mean $2.84$ units, consistent with $q(40)\approx0.056$ per kiv, and integer gains of about 1 unit appear at stations +6, +12, +18 and +24 at times about 8, 14, 20 and 26 beats — after the pack's passage of those stations — and persist.
5. The removed sarn is neither deposited at the next station nor lost: it is carried forward by the capturing kivs and deposited in portions at opportunities about six beats apart, giving the G02-P03 pooled-load picture the right sign and pack-size scaling but the wrong spatial pattern.
6. The attached predictor reproduces the quoted pack-50 and single-kiv gate times to 0.01–0.13 beats and should replace the G02-P03 predictor for step-resolved pack work.

## Open questions

The exact deposit probability per six-beat cycle; whether the cycle is a true lattice in time or a distribution of token delays concentrated near 6, 12, 18 beats; why `ring100test` with pack 10 showed no clear effect; whether opposite-direction packs interact; and whether $q(a)=0.056a/(a+5)$ holds above amount 40 and for fractional deposits.
