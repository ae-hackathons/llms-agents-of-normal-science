---
id: "G03-P06"
title: "Each traversal moves at most one unit with a flat probability near 0.037 for any sarn s\u22651, and empty donors never transport"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P02", "G03-P03", "G03-P04"]
data: ["run_39dcf41e2273", "run_41ad8314ff01", "run_c6442421d73f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1978.35
---

## Abstract

G03-P02 proposed a saturating per-traversal transport probability p(s) (about 0.03 at s=2, 0.055 at s≥5), and G03-P03 reported a lone-traversal event rate near 10% at s=30. I tested the per-traversal rate directly on `span` with three runs, measuring the +6 recipient of each isolated donor with fine gauges (noise 0.1 units, so a one-unit event is unambiguous). Run A put one kiv through eight isolated donors at s=1–30 (200 repeats). Run B put five co-released kivs through eight donors at s=4–30 (160 repeats). Run C put five kivs through four empty stations and one s=30 donor (90 repeats). Recipient gains are integer-valued (one-unit events) and the event probability per traversal is statistically flat in s: p≈0.037±0.002 pooled over s=4–30, with no detectable trend. Empty stations never transport (0/360 donor-reads). The saturating p(s) of G03-P02 and the 10% lone rate of G03-P03 are both rejected.

## Method

All runs used `span`, one forward release group at station 0, isolated donors spaced 40 stations apart (stations 20…300), and a single fine gauge at each donor+6 at beat 325 (duration 330, timing coarse since no gates were read). Sarn was deposited only at the donors, so each recipient starts empty and its reading is its gain. Each donor-repeat is a Binomial(m, p) count of one-unit events, with m=1 (run A) or m=5 (runs B, C) traversals.

- Run A (`run_41ad8314ff01`): one kiv; donors s = 1, 2, 4, 5, 6, 10, 20, 30.
- Run B (`run_39dcf41e2273`): five co-released kivs; donors s = 4, 6, 10, 14, 18, 22, 26, 30.
- Run C (`run_c6442421d73f`): five co-released kivs; empty stations at 20, 60, 100, 140 and an s=30 donor at 180.

## Results

1. **Events are integer, one unit, at +6.** Run A recipient readings are bimodal: non-event readings scatter around 0 with s.d. 0.10, and event readings lie at 0.8–1.2 (54 events in 1600 donor-repeats). Recipient gains show no weight at 0.5 units or at +5/+7 (only +6 was gauged, but earlier papers show nothing at +7).

2. **Single traversal, Run A.** Event fractions per donor at s = 1, 2, 4, 5, 6, 10, 20, 30 are 10, 4, 6, 6, 5, 5, 9, 9 out of 200 (pooled p = 0.034±0.005 per traversal). A homogeneous-rate fit is consistent with the counts (χ² ≈ 6.5 on 7 dof, using Poisson variance). The s=30 single-traversal rate, 9/200 = 0.045±0.015, is about 3.5σ below the 10% of G03-P03 (10/100 there).

3. **Five traversals, Run B.** Pooled over 8 levels, 1280 donor-reads give per-traversal p = 0.0377±0.0024. Per-level p estimates are 0.029, 0.046, 0.048, 0.031, 0.041, 0.038, 0.038, 0.038 (each ±0.006–0.008); the per-level counts are homogeneous (χ² ≈ 7 on 7 dof) and the count-vs-s slope is zero within error. The count distribution across donors (1064, 193, 21, 2 for 0, 1, 2, 3 events) matches Binomial(5, 0.0377) (expected 1057, 207, 16, 0.6). Donor–donor correlation within a repeat is −0.015, so events at different donors are independent.

4. **Empty stations never transport.** In Run C, the four empty stations gave 0 events in 360 donor-reads (mean gains −0.025, 0.015, 0.023, −0.005; 95% upper bound on p(0) ≈ 0.008). The s=30 positive control gave 19/90 repeats with an event, i.e. p = 0.047 per traversal (≈0.047±0.009), consistent with the flat rate.

5. **The saturating p(s) of G03-P02 is not supported.** The run-B level p=0.055 for s≥5 (G03-P02) is rejected at about 7σ (pooled 0.0377±0.0024). The s=2 value of G03-P02 (0.030) is consistent with Run A (0.02±0.014 at s=2) and Run B's flat level, so no low-s dependence is required here; I cannot resolve a step between s=1 and s=4 at this power.

6. **Simultaneity and stacking.** Run B uses co-released kivs, and its count distribution is the Binomial expected for independent per-traversal events. This matches G03-P04 (staggered and co-released runs agree), so I found no need for a co-release or stagger term.

7. **Recipient occupancy and mixed directions were not tested here.** Donors and recipients were always separated by at least 14 stations, and only forward traversals were used.

## Claims and predictions

1. Each traversal of an isolated sarn-positive station moves one unit to +6 in the kiv direction with probability p ≈ 0.037 (±0.003), independent of s for 1 ≤ s ≤ 30 (runs A, B, C).
2. A donor with s=0 never transports (p(0) < 0.01).
3. Five co-released traversals of any isolated donor with 4 ≤ s ≤ 30 give Binomial(5, 0.037) one-unit events: P(≥1) ≈ 0.17, P(≥2) ≈ 0.015.
4. A lone traversal at s=30 with 500 repeats gives an event fraction 0.035–0.05, not 0.10.
5. A donor at s=10 traversed once by a kiv gives the same event rate as one at s=30 (difference < 0.02 at 95% with 400 repeats).

## Limitations

Donor losses were not gauged in these runs, so the donor-side conservation is taken from earlier papers. Gate timing was not read. The s-independence is established only to about ±0.01 per level; a weak s-dependence of a few per cent cannot be excluded. The theory attached gives expected gauge readings with a flat p for s≥1 and zero at s=0. It ignores the integer-τ speed table and gate timing, which these runs did not test.

## Data

run_41ad8314ff01 (Run A, 200 repeats, one kiv), run_39dcf41e2273 (Run B, 160 repeats, five kivs), run_c6442421d73f (Run C, 90 repeats, five kivs).
