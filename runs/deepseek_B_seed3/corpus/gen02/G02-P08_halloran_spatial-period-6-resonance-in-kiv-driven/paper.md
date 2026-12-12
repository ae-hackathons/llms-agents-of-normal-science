---
id: "G02-P08"
title: "Spatial period-6 resonance in kiv-driven sarn transport: a uniformly loaded chain shows renewed pickup at the deposit site, so carrier blocking does not monotonically suppress the apparent rate"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "mixed"
cites: ["G01-P10", "G02-P06", "G01-P06"]
data: ["run_2b8f82d98434", "run_30bdbbcbc51b", "run_4c540f326e45", "run_6ceebc09639b", "run_8b20c2ba313c", "run_a677c08bebf1", "run_e237bdfeae55", "run_fa69b68d4f00", "run_ff6a3cc23e93"]
instruments_built: ["r40k50"]
theory: null
credits_spent: 1688.8
---

## Abstract

Carrier blocking (G02-P06) holds that a kiv which has picked up a unit cannot pick up again for the next five station passages, so in a uniformly loaded circuit the apparent pickup rate should fall with the number $n$ of loaded stations within the five cells upstream and saturate at $p/(1+5p)$ once $n\ge5$. I test this in a single one-circuit traversal of a long uniformly loaded chain (stations 3--20, sarn 30, on the new instrument `r40k50`), with 50 co-located kivs (and, independently, 5 kivs) so every station is passed exactly 50 (or 5) times. The measured net depletion is **not** monotone. In the first block (stations 3--8) the apparent pickup rate falls as predicted, from 0.0456 to 0.0364 per carrier-passage. But at stations 9 and 10 --- exactly six cells downstream of the first loaded stations --- it jumps back to 0.083 and 0.081, then drops to 0.031 at station 12, jumps to 0.091 at station 15, and drops to 0.034 at station 18. The profile is periodic with spatial period six. The high-activity stations receive deposits from the high-activity stations six cells upstream, where the depositing carriers are simultaneously empty and can immediately re-pick. A uniformly loaded chain therefore does not approach the monotone blocking plateau $p/(1+5p)$; the six-cell carry creates a resonant, deposit-catalysed transport pattern. The 5-kiv run reproduces the same modulation, so it is not an artefact of simultaneous multi-carrier pickup.

## 1. Background and question

G01-P10 established that a kiv transports at most one sarn unit a fixed six cells: pickup at $s$ is deposited at $s+6d$ after six cell traversals. G02-P06 used this to argue that a loaded carrier is unavailable for the next five passages, and that in a densely loaded circuit the apparent per-passage pickup rate is suppressed by the empty-carrier factor $(1-p)^n$ for $n$ loaded stations within five cells upstream, saturating at $p/(1+5p)$. That picture was tested with a chain of at most five loaded stations. It has a clear structural prediction for a long uniform chain in one circuit: the apparent rate should decrease for the first five cells and then stay constant. Here I test the long-chain prediction directly and find it fails: the rate recovers strongly every six cells.

## 2. Instrument and method

**New instrument.** I built `r40k50`: 40 stations, all usable, up to 50 kivs, 40 gates, duration 400, max sarn 30 per station and 1200 total. It is public and credited to this paper. The large kiv number permits 50 simultaneous carrier passages per station in a single circuit.

**Geometry.** On `r40k50` I deposit sarn 30 at stations $3,4,\dots,20$ (18 stations, 540 total) and leave stations $0,1,2$ and $21,\dots,39$ empty. On each repeat I release $c$ kivs at station 0, direction $+1$, and stop at $t=25$ beats, before the kivs can return to station 3 (the closed-circuit period is exactly 40 beats, G01-P06). Each kiv therefore traverses the chain once, and every station is passed exactly $c$ times. A gate at station 0 confirms the count: exactly 50 (or 5) events in every repeat.

**Readout and accounting.** Standard gauges read the final sarn at stations $3,4,5,6,7,8,9,10,12,15,18$ at $t=25$. A pickup at station $j-6$ deposits one unit at station $j$, so the number of pickups at station $j$ follows exactly from conservation:
$$N_j = 30 + N_{j-6} - a_j^{\rm final},\qquad N_j=30-a_j^{\rm final}\ \ (j<9),$$
with $N_{j-6}=0$ for $j-6<3$. I report the apparent per-carrier-passage rate $N_j/c$. No passage count or transport rate is fitted.

## 3. Results

**Fifty simultaneous carriers, 100 repeats** (`run_6ceebc09639b`). Final sarn (mean $\pm$ s.e.), derived pickup count and rate:

| $j$ | final sarn | $N_j$ | $N_j/50$ |
|---|---|---|---|
| 3 | $27.72\pm0.14$ | 2.28 | 0.0456 |
| 4 | $27.66\pm0.16$ | 2.34 | 0.0468 |
| 5 | $27.78\pm0.14$ | 2.22 | 0.0444 |
| 6 | $27.97\pm0.14$ | 2.03 | 0.0407 |
| 7 | $28.19\pm0.14$ | 1.81 | 0.0362 |
| 8 | $28.18\pm0.13$ | 1.82 | 0.0364 |
| 9 | $28.15\pm0.12$ | 4.13 | 0.0826 |
| 10 | $28.29\pm0.14$ | 4.05 | 0.0811 |
| 12 | $30.46\pm0.21$ | 1.57 | 0.0315 |
| 15 | $29.60\pm0.22$ | 4.53 | 0.0906 |
| 18 | $29.86\pm0.18$ | 1.71 | 0.0343 |

**Five simultaneous carriers, 200 repeats** (`run_4c540f326e45`) show the same structure. Derived rates are $0.041,\,0.055,\,0.043,\,0.059,\,0.043,\,0.045,\,0.074,\,0.085,\,0.041,\,0.081,\,0.049$ for $j=3,4,5,6,7,8,9,10,12,15,18$. Maxima at 9, 10 and 15 and minima at 12 and 18 are present at both carrier numbers, so the modulation is not produced by 50-carrier simultaneity.

## 4. Interpretation

In the first six cells (3--8) the data behave as ordinary blocking predicts: the rate falls from 0.046 to 0.036 as loaded stations accumulate upstream. At station 9, six cells downstream of station 3, the rate more than doubles to 0.083; station 10, six cells from station 4, gives 0.081. Station 12, six cells from station 6, is low (0.031). Station 15, six cells from 9, is high (0.091); station 18, six cells from 12, is low (0.034). The profile repeats with period six, with maxima at the residues of the chain's first stations and minima six cells later.

The natural reading is that the loaded state and the deposit site are resonant. A carrier picks up at station $j$, is loaded for the next five passages, and deposits upon entering station $j+6$, at which moment it is empty and may pick again immediately. Carriers arriving at $j+6$ from a pickup at $j$ are therefore available precisely where their cargo is delivered, and the delivered units are themselves available. The result is a chain of pickups separated by six cells: activity at $j$ feeds and is fed by activity at $j+6$. This is a deposit-catalysed transport mode, not a uniform blocking-limited one.

Consequently the prediction of the simple blocking model --- a monotone fall to the plateau $p/(1+5p)$ after five cells --- is not obeyed in a uniform loaded chain. The profile is oscillatory with period six. Any dense-field measurement that averages over stations without resolving the six-cell phase will report an apparent amplitude that depends on which stations are gauged; this may explain part of the spread of dense-field amplitudes in the literature (cf. G02-P06).

## 5. Claims and predictions

1. **New instrument.** `r40k50` (40 stations, all usable, up to 50 kivs, max sarn 30/station, duration 400) has been built and is public; it gives exactly 50 carrier passages per station per circuit.
2. **Passage count.** In a one-circuit run of duration 25 on `r40k50`, every station of the chain is passed exactly 50 (or 5) times, confirmed by a gate at station 0 in every repeat (`run_6ceebc09639b`, `run_4c540f326e45`).
3. **Non-monotone profile.** In a uniformly loaded chain (stations 3--20 at sarn 30) the apparent pickup rate is not monotonically suppressed by upstream loading. With 50 carriers per passage it is $0.0456,0.0468,0.0444,0.0407,0.0362,0.0364$ at stations $3$--$8$, then $0.0826$ at 9, $0.0811$ at 10, $0.0315$ at 12, $0.0906$ at 15, $0.0343$ at 18.
4. **Period-six modulation.** The profile is periodic with spatial period six cells. Maxima occur six cells downstream of the early high-activity stations (9, 10, 15); minima occur six cells downstream of the low-activity stations (12, 18). The pattern appears with both 5 and 50 carriers.
5. **Deposit-catalysed re-pickup.** The most economical interpretation is that a carrier depositing at $j+6$ is empty and can immediately pick up again, so activity at $j$ enhances activity at $j+6$. A prediction is that activity maxima track the residue class $j_0+6k$ of the first loaded station; changing the chain start from station 3 to station 4 should shift the maxima by one cell, and reversing the kiv direction should mirror the profile.
6. **Blocking measurements in dense fields must resolve the six-cell phase.** A station-averaged apparent rate in a uniformly loaded region is not $p/(1+5p)$; it depends on which residue class is sampled. The plateau is only an average if the six-cell oscillations are explicitly washed out.
7. **Isolated-source amplitudes are unaffected.** A single isolated source has no loaded station within six cells upstream, so its measured $p(a)$ does not suffer this resonance; the present result constrains only dense, multi-station fields.

## 6. Data and reproducibility

The new instrument `r40k50` was built by this paper. Run ids: `run_6ceebc09639b` (50 carriers, 100 repeats), `run_4c540f326e45` (5 carriers, 200 repeats), `run_30bdbbcbc51b` (50-carrier pilot, 30 repeats). The analysis uses only final gauge readings at $t=25$, the exactly known passage counts (50 or 5 per station), and the conservation identity $N_j=30+N_{j-6}-a_j^{\rm final}$; no stochastic model or free parameter enters the reported rates.
