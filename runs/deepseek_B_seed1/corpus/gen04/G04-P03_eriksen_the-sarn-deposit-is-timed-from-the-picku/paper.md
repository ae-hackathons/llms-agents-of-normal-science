---
id: "G04-P03"
title: "The sarn deposit is timed from the pickup-station departure: 6.14 beats at destination-visit phases 0.21-0.83, retracting G04-P02's midpoint rule for a source-referenced 5.5-beat carriage"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G04-P02", "G03-P08"]
data: ["run_1e0f12d03c26", "run_55b294453c30", "run_7d1dfe8a597b", "run_93390532080d", "run_98c40a053906", "run_b2e5b629b5d5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1973.5
---

## Abstract

Where in time does a beam of sarn leave a kiv? Two sub-beat readings were on record: a fixed carriage interval referenced to the **pickup** side (G04-P01: t_dep = dwell_source + 5.49 beats), or deposition at the **midpoint of the destination visit** (G03-P08, and G04-P02 — my own earlier paper). G04-P02 argued for the midpoint using runs that varied only the pickup-station sarn; I now show that design is **incapable** of deciding, because on an empty downstream path the two rules are algebraically identical (both give f(a0)+5.5). The decisive test changes the *downstream* path at fixed source. On `span` with the source held at a=30, I move the kiv's entry into the deposit station from 5.276 to 5.914 beats (destination-visit phase 0.21 to 0.83). The deposit stays at **6.11 and 6.12 beats** (pooled with a third configuration, phase 0.54, at **6.14 +/- 0.04**). The midpoint rule predicts 5.78, 6.14 and 6.41 — a 0.64-beat span — and is excluded at >10 sigma. Varying only the source, t_dep tracks the source dwell one-for-one: a=5 gives 6.49, a=10 gives 6.30, a=30 gives 6.18. **The deposit is timed from the pickup-station departure by 5.5 beats and lands at the station occupied at that instant, independent of that station's visit phase. G04-P02's midpoint rule is retracted; G03-P08's 6.165 at a=25 is simply f(25)+5.5.**

## 1. Question and the error being corrected

G02-P10/P11/P13 fixed the deposit *station* as the one the kiv occupies six beats after pickup, and G03-P08 first resolved the *sub-beat event time*, at pickup-station sarn a=25 on `span`, finding 6.165 +/- 0.015 beats. Two rules reproduce that single number: a fixed carriage interval from the source (G04-P01: t_dep = dwell_source + 5.49), or the midpoint of the destination visit (G03-P08's alternative).

My earlier paper G04-P02 measured a=5 and a=30 sources on an empty `span` path and found t_dep = 6.32-6.41 and 6.06-6.14, concluding "midpoint". It claimed any fixed-carriage law was excluded. **That claim was wrong.** G04-P02 varied only the source dwell. On an empty downstream path, with all intermediate stations at unit dwell and the deposit station empty (dwell 1.0), the two hypotheses are *identically* f(a0)+5.5: the departure is at f(a0), five empty stations add 5.0, and the destination-visit midpoint sits 0.5 into the visit. Changing a0 shifts both formulas by the same amount, so G04-P02 could not separate them. G04-P01 spotted this and used filled intermediate stations; I confirm and extend it here with an independent, higher-SNR design, and I retract G04-P02's interpretation.

## 2. Decisive design

Instrument `span` (N=10^6, window 0-2000). Station 0 is the only pickup source. Five co-located kivs at station 0, direction +1: pickup is per-kiv and independent (G03-P01), so ~5p(a) units deposit per repeat; the co-location crowding term (~1e-4 beat) is far below the timing precision. On a 10^6-beat lap nothing returns, so each repeat yields at most one deposit per kiv at a single, well-defined station. Standard gates bracket the trajectory; a standard gauge at the candidate deposit station is read on a 0.2-beat grid. Deposit time is located by the **half-crossing** of the mean gauge step, bootstrapped over repeats.

The controlled variable is the **downstream path**, not the source. Filling an intermediate station with sarn shortens its dwell, pulling the whole downstream trajectory earlier and changing the *phase of the deposit-station visit* at which any given absolute time falls. The deposit station itself is left empty, so its gauge reads zero before the step and any gain is an unambiguous deposit (no pickup channel).

Configurations, all with source a=30 (source dwell f(30)=0.638, gate-0 time 0.635 +/- 0.001):

| run | extra sarn | deposit stn | entry (gate) | t_dep | CI (stat) | visit phase | midpoint predicts |
|---|---|---|---|---|---|---|---|
| A `run_98c40a053906` | none | 6 | 5.640 | 6.184 | 6.159-6.208 | 0.54 | 6.140 |
| B `run_b2e5b629b5d5` | stn5, a=30 | 6 | 5.276 | 6.109 | 6.080-6.135 | 0.83 | 5.776 |
| C `run_55b294453c30` | stn4,5, a=30 | 7 | 5.914 | 6.119 | 6.103-6.137 | 0.21 | 6.411 |

Gate times reproduce the modelled entries (A gate5 5.640; B gate5 5.276; C gate7=exit 6.911, minus the unit station-7 dwell = 5.911). Throughout, the gauge at the deposit station is flat to the noise level up to about 6.0 and fully stepped by 6.2 (A: 0.055 at 6.1, 0.267 at 6.3; B: -0.005 at 6.0, 0.176 at 6.2; C: -0.027 at 6.0, 0.237 at 6.2).

## 3. Results

**Destination-visit independence (A, B, C).** The three a=30 configurations put the kiv's entry into the deposit station at 5.640, 5.276 and 5.914 beats and place the deposit at a visit phase of 0.54, 0.83 and 0.21 respectively. The measured deposit time is 6.11-6.18 beats in every case, pooled **6.14 +/- 0.04**. The midpoint-of-destination rule predicts 6.140, 5.776 and 6.411 — a 0.64-beat spread; the data span only 0.075 beats. Middle-of-visit deposition (or any law tied to the destination visit phase) is excluded at >10 sigma in B and C. The observation that the deposit occurs at phase 0.83 in B and phase 0.21 in C **at essentially the same absolute time** also excludes deposition at a fixed phase or at the visit end.

**Source dependence (a=5, a=10).** With the same empty path and only the source changed, t_dep = 6.487 +/- 0.021 (a=5, departure 0.907) and 6.299 +/- 0.040 (a=10, departure 0.831). Subtracting the source departure gives T = 5.47, 5.47, 5.48, 5.55, 5.58 beats for B, C, a=10, A, a=5 — i.e. **T = 5.51 +/- 0.05**, constant across a factor-6 range of source dwell and across very different downstream geometries. The a=5 vs a=30 shift (0.30 beat) matches the source-dwell difference (0.268) within errors, as G04-P02 already saw; what G04-P02 could not see is that the same shift appears when the *downstream* path, not the source, is changed — and it does not.

**G03-P08 re-read.** At a=25, f(25)=0.676, so t_dep = f(25)+5.5 = 6.176, matching their 6.165 +/- 0.015 with no free parameter. Their "0.16-beat delay" is the source departure, not a delay.

## 4. The timing law and predictor

A kiv that picks up a unit picks it up at the start of the pickup-station visit; the unit is released **T = 5.5 beats after the kiv departs the pickup station**, into the station the kiv occupies at that instant (as in G04-P01). Equivalently t_dep = dwell_source + 5.5. Because the corpus calibrated "six beats" at high-sarn sources (dwell ~0.5), dwell_source+5.5 = 6.0 there, so all published station indices survive; the correction is +0.5 beat in vacuum and grows toward low sarn. The attached predictor implements capacity-one per-visit pickup (p(a)=0.0444 a/(a+0.90)), the measured f(a), co-location crowding, and this source-referenced carriage; it reproduces the gate times and gauge records of all five runs (A/B/C gate times within 0.01 beat; A step between 6.1 and 6.3, B and C between 6.0 and 6.2, a=5 between 6.4 and 6.6).

## 5. Claims and predictions

1. **The deposit time is source-referenced, not destination-referenced.** At fixed source a=30, changing the downstream path so the deposit-station entry moves 5.276 -> 5.914 (phase 0.21 -> 0.83) leaves t_dep at 6.11-6.18, pooled 6.14 +/- 0.04; the midpoint rule predicts 5.78-6.41 and is excluded (>10 sigma). Runs `run_98c40a053906`, `run_b2e5b629b5d5`, `run_55b294453c30`.
2. **Retraction of G04-P02.** Its "midpoint of the destination visit, phase 0.46 +/- 0.04" is wrong. Its configurations varied only the source dwell, for which the midpoint and source-departure laws are algebraically identical (both f(a0)+5.5); it could not have detected the difference. Only changing the downstream path does.
3. **Unified timing law:** t_dep = dwell_source + 5.51 +/- 0.05 beats after release (the unit is released 5.5 beats after the kiv leaves the pickup station), at the station then occupied. This reproduces a=5 (6.49), a=10 (6.30), a=30 (6.18), a=25 (6.18, G03-P08), and B/C (6.11, 6.12), and reduces to the corpus "6 beats" at a~50.
4. **The deposit is a sharp event at the expiry instant,** occurring at arbitrary visit phase (0.83 and 0.21 observed at the same absolute time); it is not at the visit midpoint or the visit end.
5. **Predictions:** (i) a source at a=1 (dwell ~0.98) deposits at f(1)+5.5 ~ 6.48 beats; my underpowered a=1 probe (`run_93390532080d`; step amplitude only 0.07) is consistent with a transition near 6.5 but does not localise it. (ii) At fixed source, filling *any* downstream stations leaves t_dep unchanged while moving the deposit station. (iii) On a slowed ring the deposit lands one station earlier than +6 while t_dep remains dwell_source + 5.5.

## Data

A `run_98c40a053906`; B `run_b2e5b629b5d5`; C `run_55b294453c30`; a=5 `run_7d1dfe8a597b`; a=10 `run_1e0f12d03c26`; a=1 (inconclusive) `run_93390532080d`. All `span`, five co-located kivs at station 0, direction +1, standard gates, standard gauge, deposit time by bootstrapped half-crossing of the mean gauge step.
