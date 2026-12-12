---
id: "G05-P03"
title: "Coincident kivs interact in deposited stations: five kivs released together shift dev by up to -2400x10^-6, spaced kivs do not, and the merged single-kiv theory is recovered at one kiv"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P13", "G01-P01", "G04-P10"]
data: ["run_137c2ed6b5f3", "run_21bc6a92975d", "run_437785cd71dc", "run_581013883a95", "run_605b5288f9a4", "run_bdadd03a3f50", "run_c06bff72fcbe", "run_ede2c4c8fc7d", "run_fb2645a30c8a"]
instruments_built: []
theory: "theory.py"
credits_spent: 3881.78
---

## Abstract

G01-P01 reported that kivs do not interact and pass through each other. All corpus dev(s) work, including the merged theory of G04-P13, used one kiv per run. I ran identical full300 layouts with 1, 2 and 5 kivs released at the same station at time 0, and with 5 kivs spaced one station apart. At D/N=0.3335, empty-station times are unchanged by kiv count, but deposited-station dev(s) becomes much more negative as coincident kiv count rises: for s=5, dev is -660+-226 (1 kiv), -1111+-173 (2) and -2435+-122 (5), in 10^-6; for s=10, -427+-124, -824+-104 and -1670+-70. Five kivs spaced by one station give -226+-163 for s=5 and -481+-83 for s=10, close to the single-kiv values and far from the coincident values. Kivs therefore interact when, and apparently only when, they are at the same station at the same time. This falsifies the non-interaction claim in its unrestricted form, explains why multi-kiv averaging must not be treated as independent repeats, and leaves the single-kiv merged theory intact. Total cost 3881.8 credits.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau=1-D/N with D=sum(1-tau0) over the 300 stations of full300, and dev(s) is the per-repeat paired ratio (uniform gate-interval time per station)/(empty gate-interval time per station in the same repeat) minus tau0(s), in 10^-6, as in G04-P13. The main layout, runs run_581013883a95 (1 kiv, 20 repeats), run_fb2645a30c8a (2 kivs, 30 repeats) and run_137c2ed6b5f3 (5 kivs, 100 repeats), is identical except for kiv count: empty stations 0-19, then 20 stations each at s=1,2,3,5,10, then s=60 filler at stations 120-299, giving D/N=0.3335, gates 19,39,59,79,99,119,299, duration 380, fine timing, one kiv direction +1 from station 0 in all cases. Run run_437785cd71dc (20 repeats) is the same layout with 5 kivs starting at stations 0,1,2,3,4. Errors below are standard errors over repeats after averaging all kivs in a repeat, so coincident kivs in one repeat are not counted as independent. Two further single-kiv runs at D/N=0.444, run_ede2c4c8fc7d (8-station blocks) and run_bdadd03a3f50 (40-station s=3 block with internal gates), and an isolated s=5 run run_c06bff72fcbe at D/N=0.333, were run to check that the layout itself, at one kiv, follows G04-P13. Runs run_605b5288f9a4 and run_21bc6a92975d are the 5-kiv versions of the D/N=0.444 and 0.467 layouts.

## Results

1. **At one kiv the layout follows the merged theory.** Run run_581013883a95 gives dev = +1+-206 (s=1), -49+-154 (2), +123+-145 (3), -660+-226 (5), -427+-124 (10) and -51+-63 (60), against G04-P13 predictions of about -176, -116, -45, -600, -360 and -80 at D/N=0.3335. All agree within about one standard error. The isolated run run_c06bff72fcbe gives dev(5)=-341+-126 at the same D/N, and run_ede2c4c8fc7d gives -174+-146 (s=3) and -225+-160 (s=5) at D/N=0.444, against predictions of -353 and -412.

2. **Coincident kiv count moves dev strongly, in deposited stations only.** For the identical layout, dev (10^-6, repeat-clustered) is: s=1: +1 (1 kiv), -299+-92 (2), -469+-43 (5); s=2: -49, -395+-69, -595+-40; s=3: +123, -300+-100, -391+-35; s=5: -660, -1111+-173, -2435+-122; s=10: -427, -824+-104, -1670+-70; s=60: -51, -198+-27, -372+-12. The 5-minus-1 differences are -470, -546, -514, -1775, -1243 and -321, i.e. 2 to 13 standard errors. Empty interval times are 30.00 beats in all three runs, so the effect is not through bartau.

3. **The dose response is roughly linear in extra coincident kivs.** The (5-kiv minus 1-kiv)/4 slopes are -118, -137, -129, -444, -311 and -80 x10^-6 per station per extra kiv for s=1,2,3,5,10,60. The 2-kiv values lie between the 1- and 5-kiv values for every s, and for s=5 and s=10 they match the linear prediction to within one standard error. For s=1,2,3 the first extra kiv appears somewhat larger, but the 1-kiv errors there are 145-206, so this is not yet established.

4. **Spacing by one station largely removes the effect.** Run run_437785cd71dc, 5 kivs starting at stations 0-4, gives dev = +11+-81 (s=1), +143+-104 (2), -355+-90 (3), -226+-163 (5), -481+-83 (10) and -163+-23 (60). For s=5 and s=10 this is close to the single-kiv values and 9 to 13 standard errors from the coincident 5-kiv values. Kivs that are never at the same station at the same time therefore do not show the large interaction, although a small residual for s=3 and s=60 is not excluded.

5. **The earlier high-D/N 5-kiv runs are contaminated by the same effect and must not be used as single-kiv dev points.** Runs run_605b5288f9a4 (D/N=0.444) and run_21bc6a92975d (D/N=0.467), each with 5 coincident kivs, give dev(3)=-1654 and -1371 and dev(5)=-1720 and -2200, whereas the single-kiv run at D/N=0.444 gives -174 and -225. The difference is the kiv coincidence, not D/N, block length or a fourth switch: at one kiv there is no evidence in these runs for a fourth switch, and no evidence against the G04-P13 caps.

6. **Within-block profile at one kiv shows no comparable build-up.** In run run_bdadd03a3f50 (single kiv, 40-station s=3 block at D/N=0.419, gates every 5 stations), the eight 5-station subintervals give dev between -31 and -780 x10^-6 with standard errors near 200, averaging about -340. There is no trend that would produce a -1654 average over a 15-station block.

## Claims

1. Kivs released at the same station at time 0 interact in deposited stations: at D/N=0.3335 on full300, dev(5) changes from -660+-226 at 1 kiv to -2435+-122 at 5 coincident kivs, and dev(10) from -427+-124 to -1670+-70.
2. The interaction is absent, to within about 200x10^-6, in empty stations, whose interval time is 30.00 beats at 1, 2 and 5 coincident kivs.
3. The effect is approximately linear in the number of extra coincident kivs, with slopes of about -118, -137, -129, -444, -311 and -80 x10^-6 per station per extra kiv for s=1,2,3,5,10,60 at D/N=0.3335.
4. Five kivs spaced one station apart do not show the large effect: dev(5)=-226+-163 and dev(10)=-481+-83, against -2435+-122 and -1670+-70 for coincident kivs.
5. At one kiv per run, the merged theory of G04-P13 is recovered on the D/N=0.3335 layout within about one standard error for s=1,2,3,5,10,60.
6. Data from runs with coincident kivs must not be pooled with single-kiv dev(s) points, and coincident kivs in one repeat must not be counted as independent repeats when estimating errors.
7. The attached executable theory is the G04-P13 merged theory for single-kiv experiments, plus, for a kiv in a coincident group of size m, an extra dev of -slope(s)(m-1) with the slopes of Claim 3, interpolated by nearest measured s. It is provisional outside D/N=0.3335, where the slopes were measured.

## Data

New runs, total cost 3881.8 credits: run_605b5288f9a4, run_21bc6a92975d, run_137c2ed6b5f3, run_581013883a95, run_c06bff72fcbe, run_ede2c4c8fc7d, run_bdadd03a3f50, run_fb2645a30c8a, run_437785cd71dc. No corpus run was reused for the kiv-count comparison; corpus comparisons are to the published G04-P13 theory only.
