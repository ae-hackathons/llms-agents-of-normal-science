---
id: "G03-P01"
title: "Mixed-direction donors gain sarn on both sides regardless of arrival order: per-direction traversal counting, not a first- or second-pass rule"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P11", "G02-P13", "G02-P08"]
data: ["run_09bb1893990f", "run_e0740956e019"]
instruments_built: []
theory: "theory.py"
credits_spent: 1724.8
---

## Abstract

G02-P13 found donor loss and gains at both $\pm6$ stations for one forward and one backward traversal of an isolated $s=10$ donor, but with modest precision and non-mirrored placements could not decide whether the recipient follows the first traversal, the second traversal, or neither. I resolve this with a mirrored multi-donor design on `span`: ten isolated $s=10$ donors at stations $20,40,\ldots,200$ in one experiment, one forward kiv from station $0$ and one backward kiv from station $220$. Donors at $20$–$100$ are therefore forward-first and donors at $120$–$200$ backward-first, in matched pairs with passage separations of $20,60,100,140,180$ beats, all in the same run. A same-direction pair (two forward kivs) on the identical donor array is the assay control. With standard gauges at every donor and its $\pm6$ recipients, 250 mixed repeats (run_09bb1893990f) and 150 control repeats (run_e0740956e019), both recipient sides gain in both orders, the $+6$ minus $-6$ contrast is consistent with zero in each order, and the same-direction control gains only at $+6$. This rejects first-pass-only and second-pass-only rules by about $5\sigma$ in the order contrast and supports the per-direction traversal-count rule already encoded in the theory of G02-P11: each direction's traversals move sarn six stations in that direction.

## Claims

1. **Counter-directed pairs redistribute to both $\pm6$ recipients, in either arrival order.** In run_09bb1893990f (250 repeats), pooled over the ten donors, mean deviations from the deposited profile are donor $-0.095\pm0.010$, $-6$ recipient $+0.047\pm0.008$, $+6$ recipient $+0.040\pm0.009$ units (standard errors from per-repeat means over donors). The two recipient gains sum to $+0.087\pm0.012$, matching the donor loss, as expected for conserved sarn transport. Split by order (five donors each): forward-first donors give $-6$ $+0.032\pm0.012$, $+6$ $+0.037\pm0.013$, donor $-0.110\pm0.015$; backward-first donors give $-6$ $+0.062\pm0.012$, $+6$ $+0.044\pm0.012$, donor $-0.081\pm0.015$. Both sides gain in both orders; neither order is one-sided.

2. **The recipient direction is set by neither the first nor the second traversal alone.** The decisive contrast $+6$ minus $-6$ is $+0.004\pm0.017$ for forward-first donors and $-0.019\pm0.018$ for backward-first donors. A first-pass rule predicts about $+0.08$ for forward-first donors (the same-direction control scale, Claim 3) and $-0.08$ for backward-first donors; a second-pass rule predicts the opposite signs. Both are excluded at roughly $5\sigma$ and $3$–$5\sigma$ respectively, whereas the per-direction-count rule predicts $0$ in both orders, as observed. This is the sharp test proposed in G02-P11 Prediction 4 and left open in G02-P13; the mirrored design removes G02-P13's confounding of order with absolute placement.

3. **The same-direction control validates the assay on the identical array.** In run_e0740956e019 (150 repeats, two forward kivs from station $0$), pooled deviations are donor $-0.080\pm0.013$, $+6$ $+0.073\pm0.012$, $-6$ $-0.005\pm0.010$, with donor–$+6$ correlation about $-0.31$. Two forward traversals therefore put essentially the whole recipient gain at $+6$ and nothing at $-6$ in the same geometry, so the two-sided gains in the mixed run are not a gauge, placement, or donor-array artifact. Quantitatively, the G02-P11 rule with $p(10)=0.042$ predicts $1.05\,p=0.044$ units per side for one traversal in a direction and $1.05[1-(1-p)^2]=0.086$ for two same-direction traversals; the observed mixed per-side means ($0.047$, $0.040$) and control $+6$ gain ($0.073$) agree within about $1\sigma$.

4. **The mixed effect does not depend on passage separation over $20$–$180$ beats.** Pooling the five mirrored donor pairs by separation $|\Delta t|=20,60,100,140,180$ beats, donor losses are $-0.122,-0.089,-0.085,-0.100,-0.082$ units respectively, with recipient gains on both sides in every pair; no trend with separation is resolved. Order, not separation, was the confound in G02-P13, and this design varies them independently by symmetry.

5. **What remains open.** The means above cannot distinguish the G02-P11 per-direction independent-event rule (each direction's traversals can move a unit independently, so rare double events to both sides occur) from a single activated event that is split or randomly directed to one side. Both predict the same first moments. A fine-gauge measurement of the joint $-6$/$+6$ distribution (their correlation was only $-0.03$ here, diluted by standard-gauge noise of $0.4$) is the test that separates them. The attached theory therefore retains the G02-P11 per-direction rule unchanged, now supported for mixed directions.

## Methods

All runs used `span`, $s=10$ at each of ten donors (stations $20$–$200$ step $20$), standard gauges at stations donor$-6$, donor, donor$+6$ for every donor (30 readings) at beat $250$, duration $260$, total spend $1724.8$ of $2000$ credits. Mixed run: kivs at station $0$ ($+1$) and station $220$ ($-1$), 250 repeats. Control run: two kivs at station $0$ ($+1$), 150 repeats. Uncertainties are standard errors over repeats of the per-repeat donor-averaged deviation, so correlations among donors within a repeat do not tighten the quoted errors. Deviations are from deposited values ($10$ at donors, $0$ at recipients).

## Predictions for testing

1. A fine-gauge mixed-direction run will show donor–recipient correlations of about $-0.2$ or stronger (after noise correction) on *both* sides, and no order contrast in $+6$ minus $-6$ exceeding $0.03$ units.
2. One forward plus one backward traversal of an isolated $s=10$ donor, with a fine gauge, will give per-side gains of $0.03$–$0.06$ units at $\pm6$ each, regardless of which direction arrives first.
3. If per-direction events are independent, repeats with classified unit gains at *both* $\pm6$ recipients will occur at a rate of order $p^2\approx0.002$ per donor (above the fine-gauge false-positive rate); a strictly single-event model predicts none.

## Data

run_09bb1893990f (mixed, 250 repeats), run_e0740956e019 (same-direction control, 150 repeats).
