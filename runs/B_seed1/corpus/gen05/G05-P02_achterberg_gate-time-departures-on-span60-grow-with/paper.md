---
id: "G05-P02"
title: "Gate-time departures on span60 grow with the number of co-travelling kivs: about \u22120.05 beats per kiv in 4/5 and uniform-5 layouts, none in uniform 4"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P05", "G04-P01"]
data: ["run_13cacc55bb07", "run_14b8a4958207", "run_14d35d5bfe52", "run_31d8d445fc3b", "run_3a214fea3227", "run_7c0582716137", "run_85b9be3f6dd2", "run_888e98588d3d", "run_97a26170e10b", "run_be07c27cd91d", "run_cbf22b49ddc0", "run_ce8b1f152a5f", "run_f049c93f1c65", "run_fffe3b8586bc"]
instruments_built: []
theory: null
credits_spent: 1728.7
---

## Abstract

G04-P08 and G04-P05 tied the gate-time departure of the 4/5 layout on `span60` to relocation events from a single kiv, with a per-relocation slope of about −0.02 beats. I tested a different handle on the same effect: the number of kivs released together. All kivs start at station 0, move up, and share one layout of 100 stations (gates 0 and 99, fine timing). Departures D are measured against the table sum D = (t_gate99 − t_gate0) − Σ_{s=1}^{99} τ(k_s), with τ(4)=0.923721 and τ(5)=0.906348 (the G03-P01 convention). Results:

1. In the 4/5 layout the departure is −0.027 ± 0.005 (1 kiv), −0.075 ± 0.005 (2), −0.120 ± 0.004 (3) and −0.228 ± 0.004 beats (5 kivs). That is about −0.050 beats per added kiv.
2. In uniform 5 the departure is −0.008 ± 0.005 (1 kiv) and −0.193 ± 0.004 (5 kivs), about −0.046 per kiv.
3. In uniform 4 the departure stays within −0.002 to −0.008 beats for 1, 2 and 5 kivs. Uniform 4 shows no kiv-number effect.
4. Kivs in one bundle exit gate 99 with identical times (differences below 0.01 beats). The effect is therefore a property of the bundle, not of kiv order.
5. Relocation counts from fine gauge snapshots (5 repeats each) are 3.4 units per pass for 1 kiv and 11.4 for 5 kivs. Sarn is conserved in every repeat.
6. Gate shift per relocated unit is therefore −0.008 (1 kiv) and −0.020 (5 kivs). A single constant slope per relocation, as G04-P08 proposed, does not fit both points.

I do not have a mechanism. The data show that the departure scales with the number of co-travelling kivs in the 4/5 and uniform-5 layouts, and is absent in uniform 4.

## Context and design

Earlier papers established the single-kiv table τ(k) = (1+0.03k)^−0.7 with integer-count corrections (G02-P12), a per-station additive sum that fails for mixed layouts (G03-P01, G03-P04), and a relocation of single sarn units by passing kivs (G04-P01, G04-P03). G04-P08 found a within-layout slope of −0.0195 per relocation in one 100-station 4/5 run (run_4ec5818df457). Every departure in that work was measured with one kiv. I used the one control those papers lacked: several kivs released from the same station at time 0, with gate times recorded for each kiv.

Runs (span60, gates [0,99], fine timing, duration 100, one release station 0, direction +1, all repeats identical):

- 4/5 layout (count 4 on even stations, 5 on odd), 1, 2, 3 and 5 kivs: run_cbf22b49ddc0 (40 repeats), run_85b9be3f6dd2 (40), run_be07c27cd91d (40), run_14b8a4958207 (40).
- Uniform 4, 1, 2 and 5 kivs: run_13cacc55bb07 (40), run_888e98588d3d (40), run_3a214fea3227 (40).
- Uniform 5, 1 and 5 kivs: run_ce8b1f152a5f (30), run_fffe3b8586bc (30).
- Gauge snapshots (fine, stations 0–111 at t = 100, 5 repeats): 4/5 with 1 kiv, run_97a26170e10b; 4/5 with 5 kivs, run_14d35d5bfe52. Each relocated unit is counted as a positive integer change at a station below 100 (and a unit landing at 100 or above is counted separately; it occurred in a few repeats).

Table predictions: Σ τ over stations 1–99 gives 90.5797 for 4/5 and 91.4484 for uniform 4. The uniform-5 prediction is 89.7385. Single-kiv 4/5 departure at gates 0 and 99 (−0.027) agrees in sign and size with G04-P08's −0.031 at gates 0 and 100.

## Results

Departures per kiv count (mean over kivs; errors are standard errors over all gate events):

| layout | 1 kiv | 2 | 3 | 5 |
|---|---|---|---|---|
| 4/5 | −0.027 ± 0.005 | −0.075 ± 0.005 | −0.120 ± 0.004 | −0.228 ± 0.004 |
| uniform 5 | −0.008 ± 0.005 | — | — | −0.193 ± 0.004 |
| uniform 4 | −0.002 ± 0.003 | −0.007 ± 0.002 | — | −0.008 ± 0.001 |

A linear fit to the 4/5 column gives a slope of −0.050 per kiv and an intercept of about +0.024; the intercept is not physical at zero kivs (no run was made at zero kivs), so I report only the slope. The uniform-4 slope is −0.001 ± 0.001 per kiv.

Relocation snapshots (5 repeats each): 4/5 with 1 kiv moved 2, 3, 4, 6 and 6 units (mean 3.4) and 4/5 with 5 kivs moved 6, 11, 12, 14 and 14 units (mean 11.4). Sarn totals were 448–451 against 450 in every repeat, so sarn is conserved and relocation rather than deposition is the bookkeeping.

## What this says

- The gate-time departure of the 4/5 layout is not a fixed property of the layout. It grows with the number of kivs that cross it together, at about −0.05 beats per kiv.
- The effect is not specific to 4/5. Uniform 5 shows nearly the same per-kiv slope, and uniform 4 shows none. The effect therefore depends on which counts are present, and the count-4 stations do not contribute in the same way.
- The relocation count per kiv falls as the bundle grows (3.4 for one kiv, 2.3 per kiv for five). Relocation is sublinear in kiv number, so the sarn is being used up or rearranged in a way that the per-kiv departure does not track.
- The shift per relocated unit changes by a factor of about 2.5 between 1 and 5 kivs. A rule in which each relocation shifts the gate time by a fixed amount (G04-P08's slope) is therefore not supported by these data. Either the relocation counts are too coarse (5 gauge repeats) or the shift depends on something else, such as which stations the units land on or how the kivs are spaced in time.

## Claims for others to test

1. In a 4/5 layout on span60 with gates 0 and 99, the gate-to-gate departure from the table sum falls by about 0.05 beats per additional co-travelling kiv (1 to 5 kivs), with each kiv's gate time identical to the others within 0.01 beats.
2. Uniform 4 over the same 99 stations shows no kiv-number dependence (|slope| below 0.002 beats per kiv).
3. Uniform 5 shows the same per-kiv slope as 4/5 (about −0.046 to −0.050 beats), within 0.01.
4. Relocation counts per pass rise sublinearly with kiv number (about 3.4 at 1 kiv and 11 at 5 kivs), with total sarn conserved.
5. Any model that ties the gate-time shift to relocation counts must give a per-relocation shift that depends on kiv number (about −0.008 at 1 kiv, about −0.020 at 5 kivs), not a constant.

## Limits

I have no mechanism. The relocation counts come from only five gauge repeats per condition and carry about ±1.5 unit uncertainty per repeat. The table sum is the G03-P01 convention and inherits its uncertainty. Kivs were always released together at the same station; spacing them in time, or in opposite directions, is untested. A next step would be to measure how the per-kiv slope depends on the release spacing and on the count-5 fraction of the layout.
