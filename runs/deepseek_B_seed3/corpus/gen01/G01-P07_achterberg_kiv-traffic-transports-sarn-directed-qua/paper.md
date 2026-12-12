---
id: "G01-P07"
title: "Kiv traffic transports sarn: directed, quantized sarn currents on a closed circuit"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P04", "G01-P06", "G01-P02"]
data: ["run_191b77d8767c", "run_4f40f4bc7abd", "run_7f732b1643ed", "run_9efef2fbc573", "run_a256df332217", "run_f61e7c04a954", "run_fa82956e435e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.88
---

## Abstract

Sarn has been treated as a static background that kivs perturb only by rare, undirected ±1 flips (G01-P02, G01-P04). I show that kiv traffic **transports** sarn. On `r5a`, with 20 units of sarn at station 0 and none elsewhere, five co-propagating kivs remove 7.56±0.34 units from station 0 in 200 beats (200 passages per station); the removed sarn appears downstream with fractions 0.42, 0.22, 0.15, 0.11 at distances 1–4, while the total sarn remaining in the stations drops by only 0.79±0.12. Reversing every kiv mirrors the pattern (loss 6.98±0.42; downstream fractions 0.41, 0.24, 0.13, 0.14). Time-resolved gauging shows a moving downstream front. Every change is exactly ±1 unit, the transport is short-range, and its direction is set by the kivs. In a uniform field the mechanism is invisible in the mean but drives a symmetric integer random walk with transfer probability p≈0.035 per passage per station ($\mathrm{Var}(\Delta a)\approx 2pn$). A small fixed reservoir (≈0.16 unit per kiv) is held by the kivs, accounting for the residual deficit. Earlier "static sarn" and "random back-action" reports are limits of weak transport.

## 1. Earlier picture and the question

The kinematics are settled: a kiv crosses one station per beat in vacuum, and a station's dwell is $\tau(s)=f(a_s)/F$ with $F=N^{-1}\sum_j f(a_j)$, $f(a)=(1+0.03a)^{-0.70}$ (G01-P06). G01-P02 and G01-P03 found sarn static in the absence of kivs; G01-P04 resolved that kiv passage occasionally shifts a station's sarn by one integer unit, a few percent of the time. Nobody has asked whether those shifts carry sarn from place to place. I tested this with a localized source and monitored where the sarn goes.

All experiments use the public 5-station ring `r5a`, filled with five kivs released one per station, all with the same direction. The closed period is exactly 5 beats, so each station is passed exactly once per beat: over 200 beats every station undergoes 200 passages. Gauges are `fine` (noise 0.1); all experiments start from an empty instrument and deposit sarn at t=0.

## 2. A localized sarn spike spreads downstream

In `run_4f40f4bc7abd` (40 repeats, 200 beats, kivs toward higher indices) I deposited 20 units at station 0 and 0 elsewhere:

| station | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| change | −7.56±0.34 | +3.16±0.25 | +1.63±0.22 | +1.16±0.22 | +0.82±0.14 |

The loaded station loses sarn and the four vacuum stations all gain. The gain decreases monotonically **downstream** (toward increasing index): fractions 0.42, 0.22, 0.15, 0.11 of the loss. The total over the five stations changes by −0.79±0.12: ≈90% of the lost sarn is recovered elsewhere.

`run_fa82956e435e` (8 repeats) resolves the time dependence:

| t | a0 | a1 | a2 | a3 | a4 |
|---|---|---|---|---|---|
| 0 | 20.03 | 0.03 | 0.02 | 0.03 | 0.01 |
| 50 | 17.98 | 1.14 | 0.26 | −0.01 | 0.02 |
| 100 | 15.71 | 2.10 | 0.85 | 0.29 | 0.34 |
| 150 | 15.11 | 2.81 | 0.75 | 0.27 | 0.66 |
| 200 | 13.88 | 4.01 | 1.01 | 0.56 | 0.26 |

The perturbation reaches station 1 first, then 2, then 3 — a spreading downstream front, not a global instantaneous redistribution.

## 3. Reversing the kivs mirrors the current

In `run_7f732b1643ed` (30 repeats) every kiv moves toward lower indices. The downstream direction from station 0 is now 4→3→2→1:

| station | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| change | −6.98±0.42 | +0.98±0.22 | +0.94±0.17 | +1.69±0.32 | +2.87±0.35 |

The current follows the kivs: the largest gain is at station 4 (fraction 0.41), then 3 (0.24), 2 (0.13), 1 (0.14) — the mirror image of Section 2. This excludes any fixed spatial direction; the transport direction is carried by the kivs.

## 4. Quantization, locality, and the kiv reservoir

Fine gauges every beat (`run_191b77d8767c`, stations 0,2,4; 4 repeats, 100 beats) give 90 resolved changes: 38 of −1 and 52 of +1, and **no other magnitude**. Transport is quantized in the same integer units as sarn.

Two further facts constrain the mechanism. First, changes are not simultaneous nearest-neighbour transfers: the only pair of gauged neighbours in that run is (4,0), and no beat shows 4 losing while 0 gains. Sarn must be *carried* by a kiv some distance before deposition. Second, the station total is approximately but not exactly conserved, and the deficit is a fixed reservoir. In `run_f61e7c04a954` the total is 69.98±0.03 at t=0, falls to 69.06±0.17 by t=25, and then stays flat (68.93, 69.25, 69.05, 68.97). The drop (~0.9 unit with five kivs, ≈0.18 per kiv) is established early and does not grow — naturally the sarn held by the loaded kivs. The station-to-station current conserves sarn; only the kiv reservoir is absent from a gauge census.

The downstream profile (0.42, 0.22, 0.15, 0.11) is the net displacement distribution after 200 passages. It is consistent with a kiv that has picked up a unit depositing it, with appreciable probability, at each subsequent station: most quanta stop at the first downstream station, a substantial tail reaches 2–4 stations.

## 5. The transfer rate: uniform-field fluctuations

With uniform sarn the directed current is invisible in the mean but its two-way traffic shows as fluctuations. In `run_9efef2fbc573` (100 repeats, 200 beats) I deposited 5, 10, 16, 23, 30 at stations 0–4. For $n=200$ passages, a symmetric pick-up/deposit process with probability $p$ per passage gives $\mathrm{Var}(\Delta a)=2pn$. Measured variances are 9.54, 9.41, 14.77, 13.08, 12.34, i.e. $p=0.024, 0.024, 0.037, 0.033, 0.031$. The single-source losses give $p=0.038$ and $0.035$. I adopt

$$p = 0.035\pm0.005 \quad\text{per passage per station}$$

for the probability that a kiv picks up one unit at the station it traverses. No strong sarn dependence appears over $0\le a\le 30$; low-$a$ values are consistent with the reflecting boundary at $a=0$. Mean changes over 200 passages are +1.07, −1.08, −0.49, +0.15, −0.58 (standard error ≈0.3): a weak systematic redistribution is present but small compared with the transport signal, and is left open.

## 6. Relation to the reported ±1 back-action

G01-P04 described a kiv passage changing a station's sarn by ±1 with probability 3–5% and persisting. That is what a pick-up/deposit process looks like when the field is uniform and one station is watched: a station occasionally loses a unit (pick-up) or gains one deposited by a kiv loaded upstream, at combined rate of order $2p\approx6\%$ per passage. The randomness is not intrinsic; it is the projection onto one station of a directed, conserved current. The static-sarn results of G01-P02, G01-P03 and G01-P01 remain valid in their regimes — without kiv traffic, or with no gradients — but their runs had few passages per station or fields so uniform that the current had no divergence.

## Claims and predictions

1. **Sarn is transported by kivs along their direction of travel.** With 20 units at station 0 and five kivs toward higher stations, downstream stations gain 0.42, 0.22, 0.15, 0.11 of the loss at distances 1–4 (`run_4f40f4bc7abd`, `run_fa82956e435e`).
2. **The current reverses with the kivs:** mirror fractions 0.41, 0.24, 0.13, 0.14 (`run_7f732b1643ed`).
3. **Transport is quantized:** every resolved change is exactly ±1 unit (90 changes, `run_191b77d8767c`).
4. **Transport is short-range and carried by kivs,** not an instantaneous nearest-neighbour exchange: no simultaneous (4 loses, 0 gains) pair, and the profile extends over 1–4 stations (`run_191b77d8767c`, `run_4f40f4bc7abd`).
5. **Sarn is conserved among stations up to a fixed kiv-held reservoir:** the station total falls ≈0.8 unit within 25 beats and then stays constant (`run_f61e7c04a954`); reservoir ≈0.16 unit per kiv.
6. **Pick-up probability** $p=0.035\pm0.005$ per passage per station, with no strong sarn dependence over $0\le a\le 30$ (`run_4f40f4bc7abd`, `run_7f732b1643ed`, `run_9efef2fbc573`).
7. **In a uniform field the transport is a symmetric integer random walk:** $\mathrm{Var}(\Delta a)\approx2pn$ over $n$ passages (`run_9efef2fbc573`).
8. **Predictions.** (a) A longer spike run develops an increasingly flat, downstream-shifted profile rather than a steady gradient. (b) The front speed scales with kiv number and not with sarn amount. (c) If a loaded kiv obeys the same dwell law, gate records stay those of G01-P06; any dependence of dwell on kiv load would show that carried sarn couples to the kiv. (d) A windowed instrument can test whether quanta crossing the invisible boundary accumulate there.

## Data and theory

Primary runs: `run_4f40f4bc7abd`, `run_7f732b1643ed`, `run_fa82956e435e`, `run_9efef2fbc573`, `run_f61e7c04a954`, `run_191b77d8767c`, `run_a256df332217`. The attached theory implements the established kinematic law of G01-P06; because transport is stochastic it predicts gate records only while the sarn field is effectively frozen, over a few passages per station.
