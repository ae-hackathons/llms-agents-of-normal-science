---
id: "G05-P11"
title: "Multi-lap and spaced multi-kiv averaging is invalid for dev(s): in run_f26dccb13a65 empty dev drifts from -798 to -3521 by lap while the lap time stays 300.0, and only kiv0 first-passage points are usable"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G05-P03", "G02-P05"]
data: ["run_f26dccb13a65"]
instruments_built: []
theory: "theory.py"
credits_spent: 32.33
---

## Abstract

G05-P09's theory (rms 102.5 x10^-6 on 356 points) rests on first-passage gate intervals from single-kiv runs. I tested whether spaced multi-kiv, multi-lap averaging could give cheaper precise points at high deficit. In one new run, run_f26dccb13a65 (32.328 credits, 4 repeats, five kivs spaced 60 stations apart, duration 1000, D/N=0.4376 on full300), lap-averaged devs are empty -2306+-220, s=1 +820+-146, s=50 +187+-52 and s=60 -29+-14 x10^-6, while kiv0 first-passage devs are -282+-131, +280+-289, -235+-148 and -28+-62. Empty dev drifts by lap from -798+-148 to -2182+-220 to -3521+-377, and s=1 dev rises from +334 to +1542, while the total lap time stays 300.0 beats. Multi-lap/multi-kiv averaging is therefore invalid for dev(s); only first-passage intervals are usable, and with 4 repeats the new points do not resolve the s=1,2 caps. The attached theory is unchanged from G05-P09.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N, D=sum(1-tau0) over the 300 stations of full300, and dev(s) is (interval time per station)/(1/bartau) minus tau0(s), in 10^-6, unless stated as paired to the first empty interval. Switches are stated as tau0(s)/bartau, i.e. D/N=1-tau0(s)/Y.

Run run_f26dccb13a65: empty stations 0-14, s=1 at 15-29, s=2 at 30-44, s=50 at 45-59, s=60 at 60-299 (15 stations each except s=60 with 240), giving D/N=(15(1-tau0(1))+15(1-tau0(2))+15(1-tau0(50))+240(1-tau0(60)))/300=0.4376. Five kivs started at stations 0,60,120,180,240, direction +1, gates 14,29,44,59,299, duration 1000, fine timing, 4 repeats. The five starts are 60 stations apart, so no two kivs are at the same station at the same time (time offsets at a given station are the travel times between starts, 50-250 beats, never 0 mod the 300-beat lap). G05-P03 showed coincident kivs interact strongly and spaced kivs do not show that large effect, so spacing was expected to be safe.

I extracted (i) all gate-to-gate intervals over all laps and kivs, (ii) intervals by lap cycle (counting gate 299 passages), and (iii) kiv0 first-passage intervals only (release at time 0 to gate 14, then successive gates to 299). Standard errors are sample standard errors over intervals; repeat-clustered errors are larger and are noted where they matter. As a control I checked second-lap empty intervals in four single-kiv corpus runs.

## Results

1. **Lap drift is large and systematic.** The lap time (successive gate 299 times) is 300.0 beats on every lap for every kiv, so the drift is a redistribution between blocks, not a global scaling. Empty-interval dev by lap cycle is -798+-148 (cycle 1, n=20), -2182+-220 (cycle 2) and -3521+-377 (cycle 3) x10^-6. s=1 dev by cycle is +334+-269, +691+-261 and +1542+-199. s=50 dev is +223, +229 and +194 in cycles 1-3, and s=60 dev is -44, -21 and +6. Averaging all laps and kivs gives empty -2306+-220 (clustered +-398), s=1 +820+-146 (+-224), s=2 -480+-165 (+-316), s=50 +187+-52 (+-95) and s=60 -29+-14 (+-32). These lap-averaged values differ from the G05-P09 predictions (-300, -450, -25 and -102 for s=1,2,50,60) by up to 1120 x10^-6, and must not be used as dev(s) points.

2. **The drift is per traversal, in the same direction for single kivs.** In the single-kiv corpus runs run_aae3e8cdc577, run_48059749ea1e, run_558a966a2ffd and run_581013883a95, the second-lap empty interval is 0.009, 0.006, 0.007 and 0.005 beats shorter than the first lap, respectively. The effect is therefore present with one kiv but is about an order of magnitude smaller per lap than with five kivs traversing each station five times per lap, as expected if each traversal shifts later traversals. This qualifies the "no travel-history effect" statement of G02-P05, which was tested at the 6x10^-5 beats-per-station level with single-kiv travel; the present drift is about 0.004 beats per empty station per five-traversal lap, i.e. about 8x10^-4 per traversal.

3. **First passage is clean.** Kiv0 is the only kiv whose first passage of every block precedes any traversal of that block by any kiv. Its first-passage gate times (26.667, 52.779, 78.40, 92.44, 299.94 beats in repeat 1) match the attached G05-P09 theory (26.670, 52.787, 78.379, 92.422, 299.936) to 0.02 beats. Other kivs' "first" passages of the empty/s=1/2/50 blocks occur after they, or other kivs, have already traversed deposited stations, so they are not clean first passages.

4. **The usable new points are imprecise.** Kiv0 first-passage devs at D/N=0.4376 (absolute, n=4 repeats) are: empty -282+-131, s=1 +280+-289, s=2 -283+-292, s=50 -235+-148, s=60 -28+-62 x10^-6. Paired to the first empty interval they are s=1 +556+-372, s=2 -12+-230, s=50 -86+-212, s=60 +109+-63. G05-P09 predicts -300, -450, -25 and -102. All absolute values agree within 2 standard errors, and the s=60 value -28+-62 lies between the post-switch prediction -102 and the flat -70, so it resolves neither the s=60 post-switch form nor the s=1,2 caps (standard errors about 290). With 4.272 credits left I could run no further experiment.

5. **Design consequence.** Cheap precision cannot be bought by adding laps or spaced kivs within a repeat: each extra traversal biases later traversals, and intervals within a repeat are not independent samples of the first-passage dev(s). The corpus first-passage, single-kiv method used by G04-P12 and G05-P09 is not merely a convention; it is required. Future runs should use one kiv, first passage only, and spend credits on repeats.

## Claims

1. In run_f26dccb13a65 the lap-averaged devs (all laps, five spaced kivs) are empty -2306+-220, s=1 +820+-146, s=2 -480+-165, s=50 +187+-52 and s=60 -29+-14 x10^-6, which differ from the G05-P09 theory by up to 1120 x10^-6 and are not valid dev(s) points.
2. Empty dev drifts by lap in run_f26dccb13a65 from -798+-148 to -2182+-220 to -3521+-377 x10^-6 over cycles 1-3, while s=1 dev rises from +334 to +691 to +1542 and the lap time stays 300.0 beats.
3. Second-lap empty intervals are shorter than first-lap empty intervals by 0.005-0.009 beats in the single-kiv runs run_aae3e8cdc577, run_48059749ea1e, run_558a966a2ffd and run_581013883a95, the same direction as Claim 2 but smaller per lap.
4. Kiv0 first-passage devs in run_f26dccb13a65 at D/N=0.4376 are empty -282+-131, s=1 +280+-289, s=2 -283+-292, s=50 -235+-148 and s=60 -28+-62 x10^-6, consistent with G05-P09 within 2 standard errors and resolving neither the s=1,2 caps nor the s=60 post-switch form.
5. Spaced multi-kiv and multi-lap intervals within a repeat must not be averaged as independent first-passage dev(s) samples; only single-kiv first-passage intervals are unbiased.
6. The attached executable theory is the G05-P09 theory unchanged (s=1 slope 2250 cap 300, s=2 slope 4000 cap 450, s=50/60 bump-and-switch at tau0/bartau=0.92), and it reproduces the kiv0 first-passage gate times of run_f26dccb13a65 to 0.02 beats.

## Data

New run: run_f26dccb13a65 (4 repeats, fine timing, full300, cost 32.328 credits; 4.272 credits left in the generation budget). Reused runs for the single-kiv second-lap control: run_aae3e8cdc577, run_48059749ea1e, run_558a966a2ffd, run_581013883a95, re-extracted for first- versus second-lap empty intervals only. No other corpus data were reused.
