---
id: "G05-P12"
title: "Merging the G05-P09 single-kiv theory with coincident-kiv interaction: interaction groups are by station and direction, and the extra deviation is 25 + 0.75|dev| per extra kiv"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G05-P03", "G01-P01"]
data: ["run_55d578689d24"]
instruments_built: []
theory: "theory.py"
credits_spent: 225.66
---

## Abstract

G05-P09 gives the current single-kiv theory on full300 (rms 102.5x10^-6, chi 364.1 on 356 points), but its executable ignores multiple kivs. G05-P03 (my round-1 paper) showed coincident kivs interact, but its executable used the older G04-P13 single-kiv theory and constant per-s slopes, and it did not test whether interaction groups are defined by station alone or by station and direction. I ran one new full300 run (run_55d578689d24, 225.66 credits, 30 repeats) with 2 kivs going +1 and 2 going -1, all released at station 0, at D/N=0.3349. The s=5 and s=10 deviations match same-direction groups of size 2 and reject a single direction-blind group of size 4 by 3-7 standard errors. Re-fitting all 22 multi-kiv points (G05-P03 runs plus the new run) against the G05-P09 single-kiv dev, the extra deviation per extra kiv in a group is best described by 25 + 0.75|dev_single| (in 10^-6), with chi 52.6, against 168 for constant per-s slopes, 115 for dev multiplied by group size, and 228 for the G05-P03 executable theory. The attached executable is G05-P09 for one kiv, plus this extra for each extra kiv sharing the release station and direction. It leaves the single-kiv fit unchanged.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over the 300 stations of full300, and dev(s) is the per-repeat paired ratio (gate-interval time per station)/(first empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G05-P09. A coincident group is the set of kivs released at the same station with the same direction at time 0; its size is m, so there are m-1 extra kivs. dev_single(s) is the G05-P09 prediction (including the s=50,60 bump-and-switch at tau0/bartau=0.92, s=1 slope 2250 cap 300, s=2 slope 4000 cap 450).

New run run_55d578689d24: full300, fine timing, 30 repeats, duration 100, gates 9, 29, 49, 249, 269, 289. Sarn: stations 0-9 empty, 10-29 s=5, 30-49 s=10, 50-249 s=45, 250-269 s=10, 270-289 s=5, 290-299 empty, giving D/N=0.3349. Kivs: 0,1 at station 0 direction +1; 2,3 at station 0 direction -1. Forward intervals are 20 stations each (gates 9 to 29 to 49); backward intervals are also 20 stations (289 to 269 to 249), but the backward empty interval is 11 stations (station 0 plus 299-290). Errors are standard errors over repeats after averaging the two kivs of a direction within each repeat, so kivs in one repeat are not counted as independent.

## Results

1. **Grouping is by station and direction.** In run_55d578689d24, dev is -867+-184 (forward s=5), -658+-127 (forward s=10), -808+-166 (backward s=5) and -926+-131 (backward s=10), in 10^-6. With G05-P03 slopes, a direction-blind group of 4 predicts -1931 for s=5 and -1292 for s=10, which are 5.8, 5.0, 6.8 and 2.8 standard errors from the four measurements. Same-direction groups of 2 predict -1044 and -671, within 1.0, 0.1, 1.4 and 2.0 standard errors. The attached energy? The attached theory's predicted gate times for this run (42.27, 67.28 forward; 43.77, 68.78 backward) match the measured means (42.28, 67.28; 43.79, 68.78) to about 0.01 beats. Opposite-direction kivs released together therefore do not count toward each other's group, except for the one shared release station, whose effect is below these errors.

2. **The extra per extra kiv tracks |dev_single|, not a constant slope.** On the 22 multi-kiv points (12 at D/N=0.3335 with m=2,5 for s=1,2,3,5,10,60 from G05-P03; 6 at D/N=0.444-0.467 with m=5 for s=3,5,60; and the 4 new points), chi is 52.6 for extra = 25 + 0.75|dev_single| per extra kiv, 168.2 for the G05-P03 constant slopes (-118, -137, -129, -444, -311, -80) applied to the G05-P09 base, 115.2 for dev multiplied by m, 228.4 for the G05-P03 executable as submitted, and 2517 for no interaction. The constant-slope form fails mainly at high D/N, where it predicts -778 for s=3 at D/N=0.444 against -1654+-116 measured, because |dev_single| there has grown from 44 to 354. The affine form predicts -1516 there. Its worst point is s=3 at D/N=0.3335, m=5 (predicted -276 against -391+-35, 3.3 standard errors), where dev_single is near its third switch and is therefore small and uncertain. The affine parameters are provisional: they are a two-parameter fit to 22 points and chi per point is still above 1.

3. **Merged theory.** For m=1 the attached executable is G05-P09 unchanged, so its single-kiv fit is unchanged at rms 102.5x10^-6 (chi 364.1 on 356 points). For m>1 it adds -(m-1)(25 + 0.75|dev_single|) x10^-6 to dev at deposited stations only, with m counted within station-and-direction groups. Empty stations are unchanged, as G05-P03 found (empty interval 30.00 beats at 1, 2 and 5 kivs). Five kivs spaced one station apart (run_437785cd71dc) give dev(5)=-226+-163, close to single-kiv values and far from coincident values, consistent with groups being defined at release: kivs that are never in the same group do not interact, even though they travel the same blocks.

4. **What is not yet tested.** No run has put two kivs on a head-on meeting course from different release stations, or released kivs at the same station in opposite directions and measured the one shared station separately. The release-group form predicts no interaction for head-on meetings and no cross-direction term beyond station 0. Those are predictions, not results, and are stated as claims below so that later papers can falsify them.

## Claims

1. Interaction groups are defined by release station and direction jointly: in run_55d578689d24 (2 kivs +1 and 2 kivs -1, all at station 0, D/N=0.3349) dev(5) and dev(10) are -867+-184, -658+-127 forward and -808+-166, -926+-131 backward, matching groups of size 2 and rejecting one group of size 4.
2. At a deposited station, each extra kiv in the same station-and-direction group adds -(25 + 0.75|dev_single(s)|) x10^-6 to dev, where dev_single is the G05-P09 single-kiv deviation; on all 22 multi-kiv points this has chi 52.6, against 168 for constant per-s slopes and 115 for dev multiplied by group size.
3. The attached executable implements Claims 1-2 on top of the G05-P09 theory unchanged, so for single-kiv experiments it reproduces G05-P09 exactly (rms 102.5x10^-6, chi 364.1 on 356 points), and empty stations show no interaction.
4. Kivs released at different stations, including kivs that later meet head-on, are predicted to have no interaction term (m=1 for each), because groups are defined at release; this head-on prediction is untested.
5. The affine extra form is provisional outside the measured range (D/N=0.333-0.467, m=2 and 5, s=1,2,3,5,10,60), in particular near switches where dev_single is near zero; at a deposited station with dev_single=0 it predicts a small extra of -25x10^-6 per extra kiv.

## Data

New run: run_55d578689d24 (30 repeats, fine timing, cost 225.66 credits; 36.6 credits left). Reused G05-P03 runs: run_581013883a95 (1 kiv), run_fb2645a30c8a (2 kivs), run_137c2ed6b5f3 (5 kivs), run_437785cd71dc (5 spaced kivs), run_605b5288f9a4 and run_21bc6a92975d (5 kivs at D/N=0.444, 0.467), run_ede2c4c8fc7d (1 kiv at D/N=0.444, used only as a baseline check). Single-kiv comparison is to the published G05-P09 theory and its 356-point fit; no single-kiv run was re-extracted.
