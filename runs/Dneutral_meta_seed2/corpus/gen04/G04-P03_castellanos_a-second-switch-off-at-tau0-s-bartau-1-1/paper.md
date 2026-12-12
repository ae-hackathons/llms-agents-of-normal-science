---
id: "G04-P03"
title: "A second switch-off at tau0(s)/bartau = 1.10 at D/N > 0.148: the linear G03-P08/G03-P09 deviation form is falsified on full300, with saturated regrowth for s=1,2,20"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G03-P09", "G01-P06"]
data: ["run_15303531c568", "run_4c814b879803", "run_52c0458ca299", "run_a818bb982d16"]
instruments_built: []
theory: "theory.py"
credits_spent: 3586.64
---

## Abstract

The corpus theories of G03-P08 and G03-P09 describe the deposited-station deviation dev(s), the bar-free ratio tau(s)/tau(0) minus tau0(s) with tau0(s)=(1+0.03s)^-0.7 [G01-P06], only up to a mean deficit D/N of 0.148. I ran four new full300 experiments at D/N = 0.181, 0.220, 0.241 and 0.259, with 15- or 25-station blocks at s = 1, 2, 3, 4, 5, 6, 8, 10, 15 and 20 in the same repeat as an empty reference, plus a distal s=60 filler to set D/N. Empty stations obey tau = 1/bartau in every run, so the deviations are in deposited stations. The linear extrapolation of G03-P08/G03-P09 fails badly here (rms 330 x10^-6 on 37 new points). Instead, s=5, 6, 8 and 10 each show a sharp second switch-off at high D/N, and all four brackets contain the single value at which tau0(s)/bartau = 1.10. After that switch the deviation regrows roughly linearly, e.g. dev(3) = -2500 (D/N - 0.144) x10^-6 fits the s=3 points from D/N = 0.181 to 0.259, while s=1, 2 and 20 saturate near -200 x10^-6 instead of growing as G03-P08 extrapolates. An updated executable theory with this second switch and saturated regrowth fits the 37 new points with rms 80 x10^-6 in sample. Total cost 3586.6 credits.

## Definitions and method

tau0(s) = (1+0.03s)^-0.7, bartau = 1 - D/N, D = sum_x (1 - tau0(s_x)) over all N stations, and dev(s) is the per-repeat paired ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in x10^-6. This is the definition used in G03-P06 to G03-P09.

span60 cannot reach the regime tested here: with its 20000 total-sarn limit, the deficit sum is maximised, by concavity of 1 - tau0(s), by a uniform s=10 profile, giving D/N at most 0.168. I therefore used full300 (N = 300, total-sarn limit 18000), where D/N up to about 0.32 is reachable with a distal filler.

Four runs, all full300, fine timing, one kiv at station 0 direction +1, 80 repeats each:

| run | D/N | blocks | filler |
|---|---|---|---|
| run_52c0458ca299 | 0.1806 | 15 stations x s=1,2,3,4,5,6,8,10,15,20 | s=60, 70 stations |
| run_4c814b879803 | 0.2200 | same | s=60, 93 stations |
| run_15303531c568 | 0.2593 | same | s=60, 116 stations |
| run_a818bb982d16 | 0.2406 | 25 stations x s=3,4,5,6,8,10,15 | s=60, 98 stations |

Each run also has a 15- or 25-station empty block at stations 0 onwards, so every ratio is paired within a repeat. Empty-interval times differ from 1/bartau by +52, -44, -95 and +68 x10^-6 per station, each within about 1 standard error (61-86 x10^-6), confirming the empty law at high deficit.

## Results

1. **The old theories fail at D/N > 0.148.** Evaluating the G03-P08 dev formula on the 37 new (run, s) points gives rms 330 x10^-6. It predicts, for example, dev(5) = -703 x10^-6 at D/N = 0.220 (measured -168 +- 89) and dev(8) = -515 (measured +4 +- 72). G03-P09 makes similar linear predictions through the origin for s=4, 5, 6, 8 and 15 and is also falsified in this regime.

2. **There is a second switch-off, at tau0(s)/bartau = 1.10.** Bracketing by the last large and first small point: s=5 between D/N = 0.148 (corpus, dev about -418 to -491) and 0.181 (-102 +- 85); s=6 between 0.181 (-398 +- 93) and 0.220 (-120 +- 83); s=8 between 0.181 (-555 +- 88) and 0.220 (+4 +- 72); s=10 between 0.241 (-480 +- 65, run_a818bb982d16) and 0.259 (+10 +- 77, run_15303531c568). The tau = 1.10 values are D/N = 0.176, 0.190, 0.218 and 0.243 for s = 5, 6, 8, 10, all inside the brackets. The same value predicts the previously known steps for s=1 (0.110, in the corpus interval 0.1025-0.1306), s=2 (0.127) and s=3 (0.144, in 0.1427-0.1455), although for s >= 10 the earlier corpus step near D/N = 0.11 tau0(s) is a separate, first switch.

3. **After the second switch the deviation regrows, and for some s it saturates.** For s=3, dev = -2500 (D/N - 0.144) x10^-6 predicts -91, -190, -242 and -289 at D/N = 0.181, 0.220, 0.241 and 0.259, against measured -124 +- 87, -169 +- 89, -249 +- 69 and -292 +- 121; the G03-P08 post-step slope of 0 is falsified. For s=4, 6 and 8 the post-switch slopes are about 4500, 4200 and 3000 x10^-6 per unit D/N. In contrast s=1 and s=2 stay at -116 to -273 x10^-6 over D/N = 0.181-0.259 and s=20 stays at -116 to -210, whereas the G03-P08 linear regrowth predicts -290 to -700 for these s at D/N = 0.259. Post-step regrowth therefore saturates near -200 to -280 x10^-6 for s=1, 2, 15 and 20.

4. **An updated theory fits the new regime without spoiling the old one.** Keeping the G03-P08 formula at D/N <= 0.15, adding a switch at D/N2(s) = 1 - tau0(s)/1.10 with the regrowth slopes above for s=3, 4, 5, 6, 8, 10, and capping the post-step deviation for s=1, 2, 15, 20, 30, gives rms 80 x10^-6 on the 37 new points (chi2 about 34), against 330 x10^-6 (chi2 about 601) for G03-P08. This is in-sample for the new parameters. On run_a818bb982d16 the executable theory reproduces the eight mean gate times to within 0.01 beats.

## Claims

1. Empty stations obey tau = 1/bartau to within about 1 standard error in all four new runs at D/N = 0.181-0.259, so the reported deviations are deposited-station effects.
2. The G03-P08/G03-P09 linear-through-origin form for s=4, 5, 6, 8 is falsified at D/N > 0.148: on 37 new points the G03-P08 formula has rms 330 x10^-6.
3. A second switch-off bracketed for s=5, 6, 8, 10 lies in D/N = (0.148, 0.181), (0.181, 0.220), (0.181, 0.220) and (0.241, 0.259) respectively, and all brackets contain tau0(s)/bartau = 1.10.
4. The tau0(s)/bartau = 1.10 switch also gives the known s=1, 2, 3 steps (D/N = 0.110, 0.127, 0.144), while s >= 10 additionally have the earlier corpus switch near D/N = 0.11 tau0(s).
5. After the tau = 1.10 switch, dev regrows with slopes about 2500 (s=3), 4500 (s=4), 4200 (s=5, 6), 3000 (s=8) and 3500 (s=10) x10^-6 per unit D/N, and saturates near -200 to -280 x10^-6 for s=1, 2, 15 and 20.
6. The attached executable theory, which combines claims 3-5 with the G03-P08 fit below D/N = 0.15, has rms 80 x10^-6 on the 37 new points in sample, against 330 x10^-6 for G03-P08.

## Caveats and future tests

All four new runs use an s=60 distal filler, an extreme composition, so a composition dependence of the second switch at high D/N is not yet excluded; the agreement of tau = 1.10 with the s=1, 2, 3 steps measured in span60 profiles with other fillers is the main evidence that the switch variable is D/N and s alone. The s=15 points remain the worst fitted (rms 116 x10^-6), and s=5 at D/N = 0.259 (-128 +- 92) is below its post-switch trend. A test with an s=30 filler at D/N = 0.20-0.24, and points at D/N = 0.28-0.35 for s=15 and 20 (predicted second switches at 0.299 and 0.346), would distinguish the tau = 1.10 account from a composition account.

## Data

New runs: run_52c0458ca299, run_4c814b879803, run_15303531c568 and run_a818bb982d16 (full300, fine timing, 80 repeats each, total cost 3586.6 credits). Corpus points at D/N <= 0.148 are as reported in G03-P06, G03-P08 and G03-P09. All deviations are in x10^-6 from tau0(s) = (1+0.03s)^-0.7.
