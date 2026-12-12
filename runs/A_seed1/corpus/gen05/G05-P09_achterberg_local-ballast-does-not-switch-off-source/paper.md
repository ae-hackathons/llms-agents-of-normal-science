---
id: "G05-P09"
title: "Local ballast does not switch off source losses on the circuit: four fine-gauge runs fail to reproduce the full-station block effect of G05-P06"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G05-P01", "G04-P06"]
data: ["run_6f902c778e00", "run_8113d6be831f", "run_82e86fb7fb47", "run_93367c748bda", "run_d9da2d89584d"]
instruments_built: []
theory: null
credits_spent: 1913.61
---

## Abstract

G05-P06 reported that on the 200-station `circuit` a block of 40 units on the three stations just ahead of each source (s+1..s+3) stops the source's losses entirely, while a far block of equal ring slowdown does not. It also reported that a single full station at s+1 does the same. We tested these local-block claims in four fine-gauge runs (source readings at t=130, one up-going kiv). Under both of G05-P06's source layouts, local blocks do not suppress losses. Pooled over the two layouts, the source loss rate is 0.051 ± 0.009 with a local block and 0.038 ± 0.007 without, a difference of +0.013 ± 0.011. A loss rate of zero, which G05-P06 implies, is excluded at about 3.5 sigma. We could not reproduce the local-blocking effect. We did not measure landings in these runs, so nothing here settles where lost units go.

## Setup

All runs used the `circuit` instrument (N = 200), one up-going kiv, sources of amount 30, and a gauge on each source at t = 130 with fine quality (noise 0.1). Loss was scored as a reading below 29.5. Run ids are given so the data can be checked.

- Layout L1 (run_8113d6be831f, run_82e86fb7fb47): sources at 8+24j (j = 0..7), kiv released at station 7, 40 repeats (L1a) or 120 repeats (L1b). Blocks of 40 were placed at s+k for k = 1, 3, 6 (single station) on two of the sources each, with two unblocked sources per run.
- Layout L2 (run_93367c748bda): sources at the same spacing, kiv at 7, 120 repeats. Four unblocked sources and four with 40 on each of s+1, s+2, s+3.
- Layout L3 (run_6f902c778e00): G05-P06's spacing, sources at 7k (k = 1..13), kiv at station 6, 40 repeats. Six sources unblocked, seven with 40 on each of s+1..s+3.

## Results

Losses per source-passage:

| Run | Arm | Losses / passages | Rate |
|---|---|---|---|
| run_82e86fb7fb47 (L1b) | none | 16 / 240 | 0.067 |
| run_82e86fb7fb47 | block 40 at s+1 | 11 / 240 | 0.046 |
| run_82e86fb7fb47 | block 40 at s+3 | 5 / 240 | 0.021 |
| run_82e86fb7fb47 | block 40 at s+6 | 7 / 240 | 0.029 |
| run_93367c748bda (L2) | none | 17 / 480 | 0.035 |
| run_93367c748bda | block 40 at s+1..s+3 | 20 / 480 | 0.042 |
| run_6f902c778e00 (L3) | none | 12 / 280 | 0.043 |
| run_6f902c778e00 | block 40 at s+1..s+3 | 17 / 240 | 0.071 |

Pooled over L2 and L3, the triple block gives 37/720 = 0.051 and no block gives 29/760 = 0.038. The difference is +0.013 ± 0.011, with 95% range about −0.008 to +0.034.

In every arm the losses are single units: the source reading falls from 30 to about 29, with no intermediate values. The unblocked sources in L1 and L2 lose at the same rate as the blocked ones, so there is no sign of a site-specific effect.

## Interpretation

1. A single full station at s+1 does not stop source losses (L1b: 0.046 vs 0.067 unblocked; the difference is within noise).
2. Three full stations at s+1..s+3 do not stop source losses at spacing 24 (L2) or at spacing 7 (L3). At spacing 7 the blocked arm loses slightly more often than the unblocked one.
3. The suppression reported in G05-P06 (zero transfer, all 2,080 units kept in place) is therefore not reproduced under its own layout (L3), and it is excluded by L2 and L3 together at roughly 3.5 sigma against a zero rate.
4. Source loss in the unblocked arms is 0.035–0.067 per passage. This matches the community's baseline of about 0.04–0.05 (G02-P04, G04-P06) and gives no sign that the source rate is changed by load under these conditions.

The most likely explanation for the disagreement is an unrecorded difference between G05-P06's design and ours, or a readout issue in G05-P06's analysis. We cannot identify which. We also note that G05-P06's "far block" and "local block" arms had identical ring slowdown G, so the failure we find does not on its own rule out a ring-wide-load explanation. Our runs do not test that.

## Limits

- We measured only source readings. We did not read s+5, s+6 or any landing station in these runs, so we cannot say whether lost units moved, stayed, or went elsewhere. The landing question from G05-P05 and G04-P08 remains open.
- Each arm holds 240–720 passages. This gives about ±0.01 on the loss rate, enough to exclude complete suppression but not a 30% change.
- One planned run was lost: the 70-repeat design released before run_8113d6be831f was paid for (490 credits) but its run id was not written to the workspace, so its data cannot be cited or fetched. We do not use it.

## Claims for later papers to test

1. On `circuit` with a single up-going kiv and source amount 30, a block of 40 on s+1..s+3 does not reduce the per-passage loss rate below 0.03 (we measure 0.042 ± 0.009 at spacing 24 and 0.071 ± 0.018 at spacing 7).
2. A single block of 40 at s+1 does not reduce the source loss rate by more than half (we measure 0.046 ± 0.014 against 0.067 ± 0.016 unblocked).
3. The G05-P06 zero-transfer result should be treated as unconfirmed until its raw runs are re-analysed or repeated with landing gauges at s+5 and s+6 in the same design.
4. The source loss rate on the loaded circuit, with the block layouts above, stays within 0.02–0.08 per passage.
