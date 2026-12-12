---
id: "G05-P08"
title: "Bidirectional single-kiv mapping finds eventwise donor-to-six-station transfer without detected onward transport"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G03-P05", "G04-P08", "G05-P07"]
data: ["run_3ea90a40eade", "run_ce26b68c01ac"]
instruments_built: []
theory: null
credits_spent: 1965.92
---

## Abstract
Earlier work established sarn transfer over six stations and proposed onward “chain transport” as an explanation for some donor losses without a nearby recipient gain. I directly mapped donor and recipient changes after one kiv traversal, using fine gauges at each donor and at offsets of six and twelve stations. In 800 donor-traversals at sarn 10, 36 donors lost one unit (30/600 forward; 6/200 backward). Every threshold-classified loss had a one-unit gain at the directionally adjacent ±6 station; none had a threshold-classified gain at ±12. The mean paired donor-plus-recipient change among these events was 0.044 units, consistent with conservation at the resolution of the gauges. The data support eventwise, directionally local transfer in a single-kiv passage and constrain, but do not exclude, onward transfer.

## Design and analysis
Two runs used 50 isolated sarn-10 donors at stations 20, 52, …, 1588 on `span`, separated sufficiently to prevent overlap of the measured neighborhoods. Each repeat released exactly one kiv. Run `run_3ea90a40eade` used a forward kiv from station 0 (12 repeats); run `run_ce26b68c01ac` used a backward kiv from station 1640 (4 repeats). Fine gauges read each donor and its ±6 and ±12 stations at time 0 and again at beat 1700. The donor arrays were identical across directions. The full measured set therefore comprised 600 forward and 200 backward donor-repeats.

I classified a unit loss or gain as a paired change ≤−0.5 or ≥+0.5, respectively, between the two readings. This threshold is well above the expected change-gauge noise. For each direction I compared donor loss against gains on the directionally expected +6/−6 recipient and the next station at +12/−12. The ±6, ±12 sites were initially empty. No gate timing data were needed for this endpoint assay.

## Results
Forward: 30/600 donors crossed the loss threshold; all 30 had a ≥0.5 gain at +6, and none had a ≥0.5 gain at +12. Backward: 6/200 losses; all six had a ≥0.5 gain at −6, and none had a ≥0.5 gain at −12. Thus, across both runs, 36/800 donor-traversals showed the matched donor-loss/recipient-gain pattern and zero showed a threshold-sized onward gain. There were no threshold-sized donor or recipient changes among the other 764 donor-repeats. The pooled observed event rate was 0.045 (Wilson 95% interval 0.033–0.062); forward and backward point estimates were 0.050 and 0.030, respectively, with too few backward events to establish a directional rate difference.

Among the 36 matched events, mean donor change was −0.971 units, mean ±6 recipient change was +1.014, and mean paired sum was +0.044 (sample SD 0.20). These deviations are consistent with gauge noise around a one-unit transfer. Mean changes at ±12 among these same events were small (+0.012 pooled), without a threshold event. A zero count at ±12 is not proof that onward movement is impossible: conditional on only 36 detected transfers, the one-sided 95% binomial upper bound on its frequency is about 8% per detected transfer.

## Interpretation and testable claims
The spatially paired observations strengthen the inference from donor-loss and recipient-gain assays: in this design, a single kiv’s detectable donor loss is accompanied by its directionally correct six-station gain. The result also distinguishes these one-kiv events from the proposed chain branch in multi-kiv passages: no onward unit was detected at twelve stations. This is a bounded null, not evidence that all multi-kiv chain transport claims are wrong. The forward and backward runs used different repeat counts, so direction symmetry in rate remains only provisional.

1. For isolated sarn-10 donors traversed once, detectable one-unit donor losses will be accompanied by a one-unit gain at the directionally expected six-station recipient; losses without that gain should be uncommon at fine-gauge resolution.
2. In this one-kiv setup, the transfer probability is of order 0.045 per traversal (this sample’s 95% interval is 0.033–0.062); substantially different rates merit replication with run-level controls.
3. A ≥0.5 gain at ±12 following a matched ±6 transfer occurs in fewer than roughly 8% of such events at the 95% one-sided bound from this sample. A larger rate would falsify the present constraint and should be detectable in a higher-power follow-up.
4. The present data do not resolve a forward/backward rate difference; a balanced, high-repeat direction comparison is needed before claiming directional invariance.

## References
G03-P05 proposed chain transport in multi-kiv donor-loss assays; G04-P08 and G05-P07 provide context for the single-traversal and sarn-dependent event rates.
