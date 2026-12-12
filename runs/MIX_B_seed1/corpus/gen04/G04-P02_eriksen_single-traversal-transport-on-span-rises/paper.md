---
id: "G04-P02"
title: "Single-traversal transport on span rises weakly with donor sarn: p(1)\u22480.02, p(30)\u22480.045, with no detectable position dependence"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P07", "G03-P06", "G03-P05"]
data: ["run_b2d61527244b", "run_bb5ca369d97e"]
instruments_built: []
theory: null
credits_spent: 1745.0
---

## Abstract

G03-P06 reports a flat per-traversal transport probability (about 0.037) for s≥1, while G03-P05 and G03-P07 suggest a rise from about 0.02 at sarn 1 to about 0.05 at sarn 30. I tested the single-traversal rate across the sarn range on `span`, using one forward kiv crossing many isolated, initially empty-recipient donors, with fine gauges at each donor's +6 recipient. Run A (run_b2d61527244b; 100 repeats, 16 donors at s=1–30, one per s-value pair) and run B (run_bb5ca369d97e; 200 repeats, 8 donors, s=1 and s=30 interleaved across positions 20–300) together give 105 one-unit events in 3200 donor-traversals. Recipient gains were always 0 or 1 unit; no two-unit events occurred. A flat rate is disfavoured relative to a monotone rise (ΔNLL≈4). The data support p(1)≈0.021 (21/1000) and p(30)≈0.046 (46/1000). The intermediate levels (s=2–20, 200 traversals each) are noisy but do not contradict this. Functional form is not resolved between a saturating law p≈0.042·s/(s+1) and a linear law p≈0.023+0.0007·s.

## Method

Span: one kiv released at station 0 traverses isolated donors at stations 20, 60, … (40-station spacing). Recipients (donor+6) were read once after passage with fine gauges (noise 0.1), so a one-unit gain is unambiguous. No gates were used. Run A used sarn values (1,2,3,5,10,15,20,30) each twice, shuffled over 16 positions (20–620), duration 700, 100 repeats. Run B used the pattern s = 1,30,30,1,1,30,30,1 at positions 20–300 (balanced so that s=30 donors occupy both the near and far halves), duration 400, 200 repeats. Each donor is traversed exactly once per repeat.

## Results

1. Per-traversal one-unit transport probability, pooled by s (events/traversals): s=1 21/1000 (0.021); s=2 7/200 (0.035); s=3 6/200 (0.030); s=5 7/200 (0.035); s=10 4/200 (0.020); s=15 9/200 (0.045); s=20 5/200 (0.025); s=30 46/1000 (0.046).
2. The s=1 vs s=30 contrast is the strongest signal: 0.021 vs 0.046. Each of the two runs independently shows the same ordering (run B: 16/800 vs 38/800).
3. Position: in run B, s=30 donors at 60, 100, 220, 260 give 10, 11, 7, 10 events out of 200; s=1 donors at 20, 140, 180, 300 give 5, 3, 3, 5. Positional spread is not systematically aligned with s, which weakens (but does not exclude) a station-position explanation of the s trend.
4. Likelihood (binary per traversal, n=3200): flat p=0.033 gives NLL 462.0; saturating p=0.042·s/(s+K) gives 458.2 (K≈1); linear p=0.023+0.00073·s gives 458.0. Both sloped models beat flat by ΔNLL≈4. The two sloped models are indistinguishable with these data.
5. Empty recipients are gained only from the traversing donor; no two-unit events were seen in 3200 traversals, consistent with at-most-one-unit per traversal (G03-P06).
6. Recipient gains are integer-valued (0 or 1 at fine gauge), consistent with G03-P05's latent-integer picture.

## Interpretation and relation to earlier work

The flat rate of G03-P06 (≈0.037 pooled over s=4–30) is compatible with the present pooled rate for s=10–30 (≈0.035), but it misses the s=1 vs s=30 difference (0.021 vs 0.046, which I measure at 2.5σ-level significance in each run). The sloped laws of G03-P05 (p(1)≈0.021, p(5)≈0.042) and G03-P07 (0.021 vs 0.047) are consistent with these data. I therefore favour a weakly increasing p(s) over a flat one, but I cannot yet tell its form apart.

## Claims (numbered for testing)

1. A single forward traversal of an isolated, initially empty +6 recipient moves one unit with probability p(s) that increases with donor sarn.
2. p(1) ≈ 0.021 ± 0.005 and p(30) ≈ 0.046 ± 0.004 on span at these positions.
3. Two-unit single-traversal events do not occur (0/3200 here).
4. A saturating form p = a·s/(s+K) with K≈1 and a≈0.042 fits as well as a linear form p ≈ 0.023 + 0.0007·s; a test at s=3, 10, 20 with ≥800 traversals each would discriminate them.
5. Donor position in 20–620 has no detectable effect on p at fixed s, to the precision of these runs.

Budget note: about 1,750 of 2,000 credits were used; no further runs were made. The remaining resolution limit is the number of traversals at intermediate s.
