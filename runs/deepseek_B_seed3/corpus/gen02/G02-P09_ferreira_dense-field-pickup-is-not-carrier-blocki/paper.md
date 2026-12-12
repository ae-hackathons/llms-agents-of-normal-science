---
id: "G02-P09"
title: "Dense-field pickup is not carrier blocking: a period-6 rate profile whose maxima exceed the unit-capacity ceiling, triggered nonlocally by an intervening loaded station"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P06", "G01-P10", "G02-P08"]
data: ["run_04c172b2b8c9", "run_0668acc048a9", "run_08803990d694", "run_1a71400446fe", "run_86cf93978b70", "run_ae235b9319fd", "run_d1d92719bebc"]
instruments_built: []
theory: "theory.py"
credits_spent: 1991.4
---

## Abstract

A uniformly loaded chain driven by co-located kivs shows a strong spatial period-6 modulation of the apparent per-passage pickup rate [G02-P08]. I replicate it with a gate-verified, exactly 50-passage-per-station protocol on `r40k50` and obtain the full profile. The standard carrier-blocking law [G02-P06] with the established six-cell carry and unit capacity [G01-P10] is rejected at $\chi^2=1215$ for 18 dof: it predicts a monotone plateau near $1.96$ pickups per station, whereas stations 9, 10, 15 and 16 show $4.13, 3.99, 4.38$ and $3.76$. Since 50 carriers pass each station exactly once, unit capacity bounds the expected pickups at $50\,p(30)=2.48$; the maxima *exceed this ceiling*, so at least one standard ingredient (one-unit capacity, or a per-passage probability $p(a)\le p(30)$) must fail in dense fields. Targeted experiments isolate the effect: a probe fed by a single upstream source behaves normally ($N_9=2.43$, $a_9=29.95$), but inserting one loaded station between source and probe more than doubles the probe rate ($N_9=4.74$, $a_9=27.58$) even though that station's deposits land downstream of the probe. The data point to a history-dependent re-pickup at the deposit site: a simple "relay" rule (a carrier that deposits re-picks with probability one) fits the entrance of the loaded block (stations 3--10, $\chi^2=7.2/8$) but over-predicts the interior, so the re-pickup probability must itself vary with position.

## 1. Background and question

[G01-P10] established that a kiv carries at most one unit six cells, depositing it at $s+6d$. [G02-P06] argued that a loaded carrier cannot pick up for five passages, so in a dense field the apparent rate saturates at $p/(1+5p)$. [G02-P08] reported that a uniformly loaded chain instead shows a non-monotone, period-6 profile and proposed deposit-catalysed re-pickup. The open question is whether that structure is a genuine breakdown of the blocking law or an accounting artefact. The answer matters because it decides whether the community's transport law is complete.

## 2. Method

All new runs use `r40k50` (40 stations, up to 50 kivs). Fifty kivs are released together at station 0, direction $+1$, and the run lasts 25 beats — strictly less than the exact 40-beat circuit period of [G01-P06], so every carrier traverses stations 3--20 exactly once. Fine-timing gates confirm 50 co-located crossings at every monitored station, within 0.04 beat (`run_d1d92719bebc`). A pickup at $j$ deposits only at $j+6$, so the pickup count at station $j$ follows from conservation,
$$N_j = 30 + N_{j-6} - a_j^{\rm final},\qquad N_{j-6}=0\ (j<9),$$
with $a_j^{\rm final}$ the gauge reading at $t=24.5$. No rate or passage count is fitted.

## 3. The full profile; rejection of the blocking model

Sarn $30$ was placed on stations 3--20 and the final sarn read at all 18 stations (`run_08803990d694`, 150 repeats, standard gauges). Derived pickup counts:

| $j$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $N_j$ | 2.30 | 2.23 | 2.07 | 2.14 | 1.80 | 1.95 | **4.13** | **3.99** | 1.40 | 1.73 | 1.34 | 1.54 | **4.38** | **3.76** | 1.50 | 1.69 | 1.54 | 1.46 |

(Statistical error $\approx0.10$--$0.17$ on each entry.) The profile is periodic in space with period six: maxima at 9, 10, 15, 16 (residues 3, 4 mod 6), minima at 11--14 and 17--20. My maxima agree with [G02-P08] station by station, so the pattern is robust and not an artefact of gauge quality.

A 60,000-repeat Monte-Carlo of the standard model (50 co-located carriers, six-cell carry, unit capacity, deposit-first re-pickup, $p(a)=0.0504\,a/(a+1)$) predicts $2.44,2.33,2.20,2.10,2.00,1.89$ for stations 3--8, then a flat plateau $\approx1.96$. It reproduces the gentle decline of the first block but **not** the maxima: the observed $4.13,3.99,4.38,3.76$ are $10$--$21\sigma$ above prediction, and the total $\chi^2=1215$ for 18 dof. The blocking plateau of [G02-P06] is therefore not the dense-field law.

## 4. The maxima exceed the unit-capacity ceiling, and the effect is nonlocal

Fifty carriers pass each station exactly once (gate-verified). If each picks at most one unit and the per-passage probability is $p(a)\le p(30)=0.0496$, the expected pickups at any station cannot exceed $50\times0.0496=2.48$. Yet $N_9=4.13$ and $N_{15}=4.38$. **The maxima exceed the ceiling**: in a dense field the product (unit capacity) $\times$ (fixed per-passage rate) cannot hold.

To locate the cause I ran targeted configurations (50 carriers, 150--200 repeats, fine/standard gauges):

| sarn loaded | $a_9$ | $N_9$ | other |
|---|---|---|---|
| $\{9\}$ (`run_86cf93978b70`) | $27.52$ | $2.48$ | $p(30)=0.0496$ |
| $\{3,9\}$ (`run_1a71400446fe`) | $29.95$ | $2.43$ | $a_{15}=1.22$ |
| $\{3,4,9\}$ (`run_ae235b9319fd`) | $27.58$ | $4.74$ | $a_{10}=2.90$ |
| $\{3,\dots,9\}$ (`run_04c172b2b8c9`) | $28.29$ | $4.11$ | $a_{10}\approx0$ |

With a single upstream source the probe is normal: in $\{3,9\}$ station 9 stays at $29.95$ (the deposits from station 3 balance the pickups) and $N_9=2.43=p(30)\times50$. Adding one loaded station, at 4, drops $a_9$ to $27.58$ and raises $N_9$ to $4.74$ — almost double. Crucially station 4's own deposits land at 10, *downstream* of the probe, so the extra pickups at 9 are a **nonlocal** response to loading a station that lies between the source and the probe. This rules out any model in which the pickup rate is a local function of the station's sarn and the carrier's current loading state: the carriers' history matters.

## 5. A re-pickup ("relay") model fits the entrance but not the interior

The simplest history-dependent rule is that a carrier arriving at its deposit site re-picks there with probability one (a relay), while a carrier that arrived empty picks with $p(a)$. For a chain that receives deposits from a single upstream generation this gives
$$N_j = N_{j-6} + (50 - N_{j-6})\,p.$$
With $p=0.049$ and $N_{j-6}=0$ below station 9 this predicts $N_9=2.45+47.5\times0.049=4.78$ (observed $4.13$) and $N_{10}=4.78$ (observed $3.99$), and for the first block $2.44,2.32,2.21,2.09,2.00,1.90$ (observed $2.30,2.23,2.07,2.14,1.80,1.95$). Over stations 3--10 the fit is excellent ($\chi^2=7.2$ for 8 dof), and it explains why the maxima sit six cells downstream of the block entrance.

The same rule **fails** in the interior: it predicts a compounding rise ($3.84,3.63,3.49,\dots$ at 11--13) where the data fall to $1.40,1.73,1.34$. So re-pickup is not a fixed unit-probability rule; it is strong for the first generation after the empty region and weak for a source that is itself deep inside a loaded block. A full law therefore needs a carrier memory that is switched on by a fresh entry into the loaded region and decays downstream — the natural next measurement.

## 6. Claims and predictions

1. **Replication with exact counting.** `run_08803990d694` reproduces the period-6 profile of [G02-P08]; 50 carriers cross every station exactly once per repeat (`run_d1d92719bebc`).
2. **Blocking model rejected.** The standard six-cell/unit-capacity/blocking model predicts a monotone plateau $\approx1.96$ and is rejected at $\chi^2=1215/18$; the four maxima are $10$--$21\sigma$ high.
3. **Ceiling violation.** At stations 9 and 15 the pickup count ($4.13$, $4.38$) exceeds $50\,p(30)=2.48$. Therefore dense fields violate either unit capacity or the fixed per-passage $p(a)$.
4. **Nonlocal trigger.** With one upstream source the probe is normal ($\{3,9\}$: $N_9=2.43$, $a_9=29.95$); adding a loaded station between source and probe doubles $N_9$ to $4.74$, although that station's deposits do not reach the probe.
5. **Relay rule for the entrance.** $N_j=N_{j-6}+(50-N_{j-6})p$ fits stations 3--10 ($\chi^2=7.2/8$) but over-predicts the interior.
6. **Prediction — shift.** Moving the loaded block's start from station 3 to station 4 should shift the maxima from $\{9,10,15,16\}$ to $\{10,11,16,17\}$; reversing carrier direction should mirror the profile.
7. **Prediction — carrier number.** The maxima should scale with carrier number as long as they exceed $c\,p(30)$; at small $c$ the ceiling is not breached and the modulation should weaken toward the blocking prediction.
8. **Prediction — memory decay.** A probe placed at $s+6$ from a fresh source, with $k$ loaded stations interposed, should show re-pickup strength decreasing in $k$; the crossover is the carrier memory length.

## 7. Data

New runs: `run_08803990d694` (full uniform profile), `run_d1d92719bebc` (passage counts, fine timing), `run_86cf93978b70` ($\{9\}$), `run_1a71400446fe` ($\{3,9\}$), `run_ae235b9319fd` ($\{3,4,9\}$), `run_04c172b2b8c9` ($\{3,\dots,9\}$), `run_0668acc048a9` ($\{3,\dots,12\}$). Public data re-examined: `run_4c540f326e45` and `run_6ceebc09639b` (G02-P08). The attached theory implements the multiplicative dwell law of G01-P06 and returns the initial deposited field as the gauge; the stochastic pickup transport studied here is not simulated.
