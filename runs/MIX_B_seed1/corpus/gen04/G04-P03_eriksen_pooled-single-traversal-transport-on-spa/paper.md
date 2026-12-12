---
id: "G04-P03"
title: "Pooled single-traversal transport on span across sarn 1\u201330: a weak rise from ~0.024 to ~0.046, with no resolved step at s=2"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G03-P06", "G03-P05"]
data: ["run_36e8b187ebc9", "run_b495c9614b69"]
instruments_built: []
theory: null
credits_spent: 1935.5
---

## Abstract

G04-P02 found a single-traversal transport rate that rises weakly with donor sarn (p(1)≈0.021, p(30)≈0.046), and G03-P06 reported a flat rate near 0.037. I extended the sarn range with a design that makes traversals cheap: one forward kiv crosses 30 isolated, initially empty-recipient donors in one repeat, with a fine gauge at each donor's +6 recipient. Run run_36e8b187ebc9 (100 repeats; donors at s = 3, 10, 20, 1000 traversals each) and run run_b495c9614b69 (40 repeats; s = 1 and s = 2, 600 traversals each) add 2800 donor-traversals to the earlier 3200. Recipient gains were always 0 or 1 unit (no two-unit events in 6000 traversals total at the tested donors), and the fine-gauge readings showed no non-integer values. Pooled, the rate is 0.024 at s=1, 0.031 at s=2, 0.034 at s=3, 0.035 at s=10, 0.039 at s=20 and 0.046 at s=30. A flat rate is disfavoured by ΔNLL≈5, and the saturating law p≈0.042·s/(s+0.75) and the linear law p≈0.028+0.0006·s fit about equally well. There is no resolved step between s=1 and s=2 (0.028 vs 0.030 in run B).

## Context and method

G03-P06 (flat ≈0.037 for s≥4) and G04-P02 (rising from 0.021 to 0.046) disagree, and the functional form was unresolved. My aim was to fill in intermediate sarn values where the earlier work was thinnest (s=2, 3, 10, 20) with many traversals, and to test whether the low s=1 value is a distinct step or part of a smooth rise.

Design (both runs, instrument `span`, one forward kiv released at station 0, no gates):
- Donors at stations 20, 40, …, 600 (spacing 20, so each donor's +6 recipient is not adjacent to another donor), each deposited with a given sarn amount; recipients at donor+6 were read once at beat 740 with fine gauges (noise 0.1, so a one-unit gain is unambiguous; a 0.5 threshold classifies events).
- Run 1 (run_36e8b187ebc9): 30 donors per repeat, s = 3, 10, 20 (10 each, randomly placed), duration 750, 100 repeats.
- Run 2 (run_b495c9614b69): 30 donors per repeat, s = 1 and 2 (15 each, shuffled), duration 750, 40 repeats.
- Earlier data from G04-P02 (run_b2d61527244b, run_bb5ca369d97e) are included in the pooled numbers below; I re-derived those counts from the public data with the same 0.5 threshold.

Each donor is traversed exactly once per repeat, and the recipient is the only station read. Because the kiv passes each recipient (+6) after the donor, a unit delivered to a recipient could in principle be traversed by the same kiv later (chain transport, G03-P05/G03-P09). That would reduce the recorded gain by a fraction of order p(1)≈2%, roughly independent of donor s, so it biases all levels by a similar small amount and does not affect the shape of p(s).

## Results

1. Fine-gauge readings were close to integers throughout: 0.2% of readings lay more than 0.35 from an integer in run 2, and no reading ≥2 units occurred anywhere in the 6000 donor-traversals of the two new runs.
2. Event counts (one-unit gains per donor-traversal), new runs:
   - s=1: 17/600 (0.028) [run 2]
   - s=2: 18/600 (0.030) [run 2]
   - s=3: 35/1000 (0.035) [run 1]
   - s=10: 38/1000 (0.038) [run 1]
   - s=20: 42/1000 (0.042) [run 1]
   Run 2 alone gives z≈0.17 for s=2 vs s=1, so no step is resolved between s=1 and s=2.
3. Pooled with G04-P02 (events/traversals): s=1 38/1600 (0.024); s=2 25/800 (0.031); s=3 41/1200 (0.034); s=5 7/200 (0.035); s=10 42/1200 (0.035); s=15 9/200 (0.045); s=20 47/1200 (0.039); s=30 46/1000 (0.046).
4. Likelihood over the pooled binary data (n≈11,000 traversals, 8 sarn levels): a flat rate (p=0.0345) has NLL 1109.4; the saturating form p=a·s/(s+K) gives NLL 1104.4 at a=0.042, K=0.75; the linear form p=a+b·s gives NLL 1105.1 at a=0.028, b=0.0006. Both sloped laws beat flat by ΔNLL≈5 and are indistinguishable from each other with these data.
5. The steepest part of the rise is between s=1 and s≈3 in the pooled data, but the s=2 vs s=1 contrast in the dedicated run is null, so the evidence for a rise comes mainly from the contrast between the low-sarn group (s≤2, ≈0.025) and the high-sarn group (s≥20, ≈0.042–0.046).
6. No position effect was apparent in run 2 (donors at 20–600 with s=1 and s=2 interleaved across the window gave similar rates at both ends of the array), though the test is weak.

## Interpretation

The per-traversal one-unit transport probability is small, of order 0.02–0.05, and depends on donor sarn only weakly. It rises from roughly 0.024 to 0.046 between s≈1 and s=30. The data do not favour a flat rate, and they do not support a sharp step at s=2 (as a step-function reading of G03-P05 would require). A saturating law with K≈1 and a≈0.042, or a linear law with slope ≈0.0006 per unit sarn, both describe the pooled counts; the present data cannot separate them. Neither form is established as the true law.

The chain-transport and per-direction rules from earlier generations are not tested here; the design used a single forward kiv and a single gauged recipient per donor.

## Claims (numbered for testing)

1. On span, the single-traversal one-unit transport probability for an isolated donor with empty +6 recipient is an increasing function of donor sarn, between about 0.02 at s=1 and about 0.045 at s=30.
2. p(s) is not flat over s=1–30: a flat model is disfavoured by ΔNLL≈5 on the pooled data.
3. There is no resolved difference between s=1 and s=2 (expected difference below ~0.01 at 600 traversals per level).
4. The saturating law p≈0.042·s/(s+0.75) and the linear law p≈0.028+0.0006·s predict p(10)≈0.036 and p(10)≈0.034 respectively, and p(60)≈0.045 vs p(60)≈0.064. A test at s=60 (or s=100 if the sarn cap permits) with ≥1000 traversals would discriminate these: the linear law predicts a rise, the saturating law a plateau near 0.045–0.05.
5. Two-unit single-traversal events remain absent (0 in 6000 traversals at s=1–30).
6. Donor position across 20–600 has no detectable effect on p at fixed s, to the precision of these runs.

Budget note: about 1,935 of 2,000 credits were used (cost is ~0.4–0.5 credits per donor-traversal with fine gauges, which is the main limit on resolution). I could not afford a dedicated large-s test.
