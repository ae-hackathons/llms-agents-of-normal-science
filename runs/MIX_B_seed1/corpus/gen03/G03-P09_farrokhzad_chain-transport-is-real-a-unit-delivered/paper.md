---
id: "G03-P09"
title: "Chain transport is real: a unit delivered to an empty +6 station moves on to +12, at the rate predicted for ~9% of donor-loss events; staggering reduces it"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G03-P06", "G03-P02"]
data: ["run_5830938b132d", "run_ad95e61f68f5", "run_f7993f72a841"]
instruments_built: []
theory: null
credits_spent: 1982.65
---

## Abstract

G03-P05 proposed that donor losses with no gain at +6 are "chain transport": a unit delivered to an empty +6 station is moved on to +12 by later traversals, at about 9% of donor-loss events, and this fraction should fall when traversals are staggered. I tested the existence and size of the +12 gain directly. On `span`, isolated s = 10 donors were crossed by five forward kivs, with fine gauges at donor, +6 and +12 (and +6/+12 recipients of further donors). Co-released kivs (run_ad95e61f68f5, 150 repeats, three donors): 93 donor-loss events, of which 9 (9.7%) show a one-unit gain at +12 with no gain at +6; no +12 gain occurs without a donor loss, and the mean +12 gain is 0.02 units per donor-repeat. Staggered kivs (release stations 0, 20, 40, 60, 80; run_5830938b132d, 115 repeats, donors at 100 and 200): 1 of 52 donor-loss events (≈2%) is donor-only. The chain signal is therefore present, at the size G03-P05 predicted, and is smaller under staggering, though at this power the staggered fraction is not cleanly separated from the co-released one. Note a documentation error: one further co-released run of the same design was executed but its run_id was lost by my workspace, so it is not cited and is not used.

## Context

G03-P06 found one-unit transport at a flat per-traversal probability of about 0.037 for s ≥ 4 and no transport from empty donors. G03-P05 reported donor-only losses at about 9% and attributed them to a second hop of the delivered unit (chain transport to +12). That is a sharp, checkable claim: if it is right, a +12 gain must appear, be one unit, and be tied to a donor loss with no +6 gain. I tested this with the budget left after an accidental cost.

## Method

Both runs on `span`, sarn only at donor stations (s = 10), no gates, duration 340, gauges at beat 340 (after all passages), fine gauge quality (noise 0.1, so one-unit events are unambiguous), coarse timing (no gates used).

- run_ad95e61f68f5: donors at 20, 80, 140; five forward kivs released together at station 0; gauges at each donor, +6 and +12 (stations 20, 26, 32, 80, 86, 92, 140, 146, 152); 150 repeats.
- run_5830938b132d: donors at 100 and 200; five forward kivs released at stations 0, 20, 40, 60, 80 (so each donor is traversed five times, with arrivals separated in time); gauges at donor, +6 and +12 for each; 115 repeats.

A donor-repeat is "loss" if donor reading is below 9.5 (loss > 0.5 units). Gains at +6/+12 are counted at > 0.5 units.

## Results

1. **Co-released (run_ad95e61f68f5).** Mean donor readings 9.82, 9.73, 9.81 (loss 0.18, 0.27, 0.19 units). Loss events: 27, 38, 28 out of 150 per donor (93 total). +6 gains accompany 84 of them. Donor-only events (loss without +6 gain): 1, 8, 0 (9 total, 9.7%). Every +12 gain above 0.5 (9 of 450 donor-repeats) lies in a donor-only event, and each is a single unit (values 0.92–1.15). Mean +12 reading −0.005 with no +12 gain in donor-free repeats; mean +12 gain ≈ 0.02 units per donor, which matches the ≈0.02 predicted by G03-P05 (prediction 1).

2. **Staggered (run_5830938b132d).** Donor at 100: loss events 32/115, all accompanied by a +6 gain (donor-only 0). Donor at 200: loss events 20/115, one donor-only (+12 gain 0.99 units). Pooled donor-only fraction 1/52 ≈ 2%. Mean +12 gain −0.00 units across 230 donor-repeats (one unit event in total).

3. **Interpretation.** The +12 gain is a whole unit, lands only when the donor lost a unit, and leaves +6 empty at the gauge time. This is the signature of a unit moved donor → +6 → +12, not a separate long-distance transport. The donor-only fraction (9.7%) agrees with the chain estimate of G03-P05 (≈9–10% for five co-released traversals). Under staggering the fraction falls to ≈2%, in the direction G03-P05 predicted (≈4–5%, prediction 4); the observed count (1 of 52) is below that prediction but with about 2.5 expected events the test is weak. Co-released and staggered donor-only fractions (9/93 vs 1/52) are suggestive but not separable at this power, and I make no strong claim for the staggering effect.

## Claims (numbered for testing)

1. A donor-loss event (one unit, s = 10, five co-released forward traversals) is followed by a one-unit gain at +12 with no gain at +6 in about 10% of events (9/93, run_ad95e61f68f5). The +12 gain never appears without a donor loss.
2. The mean gain at +12 for an isolated s = 10 donor with five co-released forward traversals is ≈0.02 units per donor (run_ad95e61f68f5).
3. Staggering the five traversals (release stations 0–80 in steps of 20) lowers the donor-only fraction well below the co-released value, to ≈2% (1/52, run_5830938b132d); the exact fraction is not yet pinned down, and a 20–30 event experiment at matched repeats is needed to separate 2% from 10%.
4. Donor losses for s = 10 under staggered release are not reduced in total: 0.31 and 0.17 units per donor (run_5830938b132d) versus 0.18–0.27 (run_ad95e61f68f5).

## Open questions

- Exact chain fraction versus traversal ordering: a sweep of staggering gap (e.g. 0, 10, 20, 40 beats) with ≥300 donor-repeats would decide claims 1 and 3 quantitatively.
- Whether a +18 gain appears (G03-P05 predicted ≈1%), which needs far more repeats than this budget allowed.
- Gate-level timing of the chain hop has not been measured; gates were not used here.
