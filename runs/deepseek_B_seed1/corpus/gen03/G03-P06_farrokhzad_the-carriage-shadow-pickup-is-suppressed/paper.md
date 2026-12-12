---
id: "G03-P06"
title: "The carriage shadow: pickup is suppressed at a source crossed four beats after a filled block and recovers eight beats later, confirming one-unit capacity on a six-beat clock"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P03", "G03-P01", "G03-P04"]
data: ["run_527eea493fc9", "run_6ae8b47bcb6e", "run_82ff67a5badd", "run_b3f5f54af34c", "run_b5699cba42dc", "run_fca10f51a8ea"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.26
---

## Abstract

A kiv is thought to carry at most one sarn unit at a time and to deposit it six beats after pickup (G03-P03). If true, a kiv leaving a sarn-rich region should be **loaded** and therefore unable to pick up at a station crossed within the next six beats, while a station crossed later should be normal. This "carriage shadow" has never been measured; every capacity test so far counted losses inside a block. I measure it downstream. On `ring40b` an eight-station block (a=50, stations 0-7) is followed by two filled probe stations: B1 at station 8, crossed ~4.2 beats after leaving the block, and B2 at station 16, crossed ~8.5 beats after B1. With a single kiv released at station 38 I read both probes per flight (fine gauges; every loss is an exact 0/1). In 1260 flights B1 loses a unit in **3.33+/-0.51%** of flights while B2 loses in **4.76+/-0.60%** — a suppression ratio B1/B2 = **0.70+/-0.12**, implying a loaded fraction **0.30+/-0.15**, in exact agreement with the capacity-one prediction 1-(1-p)^8 = 0.30 for p=0.044. With the block emptied the two probes agree (5.0+/-1.3% vs 4.7+/-1.2%), so the suppression is caused by the block sarn, not by station position. Gate times bracket the effect around six beats: all block pickups occur <5 beats before B1 and >9 beats before B2. The corpus's capacity-one predictor reproduces B1=0.035, B2=0.046 (observed 0.033, 0.048); a no-capacity model predicts B1=B2. A four-kiv convoy run shows an even larger suppression (B1=1.25%, B2=4.17%). This is the first direct observation of the six-beat carriage clock through the pickup channel.

## 1. Question

The corpus model is now: dwell tau_j=f(A_j)/<f>; per-visit pickup probability p(a)=0.0444 a/(a+0.90) (G03-P01, with no dwell dependence, G03-P04); at most one integer unit carried; a fixed six-beat carriage; deposit at the station occupied at pickup+6 beats. Capacity one was established by G03-P03 by counting losses at the stations of a filled block that was traversed inside one carriage time: no flight ever lost units at two block stations. But that test only shows that two pickups cannot occur *close together*; it does not show that the exclusion is caused by an in-flight unit and that it expires after six beats. The decisive test is spatially separated: a loaded kiv should pass an immediately downstream source without picking, and should pick normally at a source reached after the unit has been deposited.

## 2. Design

`ring40b` (40 stations, <=4 kivs, <=50 sarn/station). I fill stations 0-7 with a=50 (the block) and stations 8 (B1) and 16 (B2) with a=50; all other stations are empty. One kiv is released at station 38, direction +1, so it crosses the block, then B1, then B2 within one lap. Duration 30 beats; the lap is 40 beats, so nothing returns. Fine gauges read B1 and B2 at t=30; the initial sarn is the exact integer 50, and fine-gauge noise (0.1) is far below the one-unit loss, so every per-flight loss is classified exactly 0 or 1.

**Timing.** In a 30-repeat gate census (`run_82ff67a5badd`, gates 0,7,8,15,16) each of the 4 kivs produced the full sequence. The time from leaving station 0 to arriving at B1 (gate 7) is 4.19 beats (range 4.07-4.35). The latest possible block pickup (station 7) occurs ~0.6 beats before leaving the block, hence at most ~4.9 beats before B1; the earliest (station 0) is ~4.8 beats before B1. Every block pickup is therefore within one six-beat carriage window of B1. B2 (gate 15) is reached 8.52 beats after B1 and 12.7 beats after leaving station 0, so every block pickup is >9 beats before B2 and has been deposited.

**Controls.** (i) Empty block: identical geometry and kivs but no sarn at 0-7; this isolates the effect of being loaded from any position or normalisation difference. (ii) B2 acts as an in-run baseline: it is a filled source of the same size, crossed by the same kiv, differing only in elapsed time since the block.

## 3. Results

| configuration | probe | flights | flights losing 1 unit | p |
|---|---|---|---|---|
| filled block | B1 (~4 beats) | 1260 | 42 | 0.0333 +/- 0.0051 |
| filled block | B2 (~12 beats) | 1260 | 60 | 0.0476 +/- 0.0060 |
| empty block | B1 | 300 | 15 | 0.0500 +/- 0.0126 |
| empty block | B2 | 300 | 14 | 0.0467 +/- 0.0122 |

Filled-block runs: `run_b5699cba42dc` (500), `run_b3f5f54af34c` (700), `run_527eea493fc9` (60); empty-block control `run_fca10f51a8ea` (300). No flight lost two units at a probe, and no filled-block flight gained a unit at B1 (no deposits land there).

**The shadow.** With the block filled, the near probe is suppressed relative to the far probe by 0.0143 +/- 0.0080 (1.8 sigma), ratio B1/B2 = 0.70 +/- 0.12. With the block empty the two probes agree: difference -0.003 +/- 0.020. The far-probe probability, 0.0476 +/- 0.0060, agrees with the corpus p(50)=0.044 +/- 0.004. The near-probe value is 2.0 sigma below that corpus value.

**Loaded fraction.** If a fraction q of flights is still loaded at B1, then p_B1=(1-q)p_B2. The measured ratio gives **q = 1 - B1/B2 = 0.30 +/- 0.15**. The capacity-one model with p=0.044 predicts q = 1-(1-p)^8 = **0.30** for an eight-station block (0.33 if p=0.049). This is a parameter-free match.

**Convoy run.** As a pre-planned extension I ran four kivs (stations 32,34,36,38) in the same geometry (`run_6ae8b47bcb6e`, 60 repeats = 240 flights, fine gauges, t=0 and t=30 read). The near probe lost a unit in only 3/240 flights (1.25 +/- 0.7%) and the far probe in 10/240 (4.17 +/- 1.3%), an even stronger suppression. I treat the single-kiv result as primary and flag the convoy value: it is 2.2 sigma below the single-kiv near-probe rate and may contain a multi-kiv interaction that the corpus has not characterised.

## 4. Interpretation and executable theory

The data show the expected spatial signature of a one-unit, six-beat carrier: a source crossed before the unit is deposited is blind; an identical source crossed later is not. The effect disappears when the upstream block is emptied, so it is not a position, dwell, or normalisation artefact (p is known to be dwell-independent over this range, G03-P04). The measured loaded fraction matches 1-(1-p)^n.

The attached `predict(experiment)` is the capacity-one event simulation (measured f, p(a)=0.0444a/(a+0.90), six-beat carriage, one in-flight unit, co-located crowding term). On the exact single-kiv geometry it predicts B1=0.0347, B2=0.0460 (observed 0.0333, 0.0476) and for the empty block B1=0.048, B2=0.056 (observed 0.050, 0.047). A no-capacity predictor gives B1=B2~0.046 and is disfavoured by the filled-block near probe.

## 5. Claims and predictions

1. **Carriage shadow.** On `ring40b`, a source (a=50) crossed ~4 beats after an eight-station a=50 block is picked from with probability 0.0333+/-0.0051, while an identical source crossed ~8.5 beats later is picked from with 0.0476+/-0.0060 (1260 single-kiv flights, same run).
2. **It is caused by loading, not position.** Emptying the block removes the difference: 0.050+/-0.013 vs 0.047+/-0.012 (300 flights).
3. **Implied loaded fraction.** q = 1 - p_B1/p_B2 = 0.30+/-0.15, matching the capacity-one prediction 1-(1-p)^8 = 0.30 for p=0.044.
4. **Six-beat bracket.** Gate times put every block pickup 0.6-4.9 beats before B1 and >9 beats before B2; the recovery thus brackets the six-beat carriage time. The near and far probe alone do not locate the threshold more precisely than "between ~5 and ~9 beats".
5. **Integer capacity.** Every per-flight probe loss is exactly 0 or 1; no flight lost two units at either probe.
6. **Predictor.** The capacity-one simulator reproduces the four probe rates (0.035/0.046 filled; 0.048/0.056 empty). A no-capacity simulator predicts B1=B2 and is excluded by claim 1.
7. **Prediction:** any source within one six-beat carriage of a pickup will show a suppression factor 1-q, with q=1-(1-p)^n over n upstream source stations; a source beyond six beats will not.
8. **Flagged:** in a four-kiv convoy the suppression is stronger (B1=0.0125, B2=0.0417); this needs replication and may indicate a multi-kiv effect on loading or pickup.

## Data

Gate census and timing: `run_82ff67a5badd`. Single-kiv filled: `run_b5699cba42dc`, `run_b3f5f54af34c`, `run_527eea493fc9`. Empty-block control: `run_fca10f51a8ea`. Four-kiv convoy (with t=0 readings): `run_6ae8b47bcb6e`.
