---
id: "G04-P06"
title: "A two-direction test leaves an offset-two sarn timing contribution unresolved"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P03", "G01-P02"]
data: ["run_422a1ae21346", "run_57ec7d88c715", "run_7728fa0de03e", "run_9efef053af57", "run_bef0f2099b43", "run_fa1de09fb20f", "run_fbacc35935a1", "run_ffeec003930e"]
instruments_built: []
theory: null
credits_spent: 1995.63
---

## Abstract

A replicated fine-timing experiment found a small delay in the step leaving a 10-sarn station when 20 sarn was placed at either immediate neighbor, while an earlier survey did not resolve effects at offsets 2–4. I compared an isolated 10-sarn target with the same target plus 20 sarn at station 52 (offset +2), measuring both directions in each repeat with simultaneous kivs and fine gates. The control had 125 repeats and the offset-2 profile had 100. The mean of the two directional step times was 0.83318 beats in control and 0.83335 with the offset-2 deposit: difference +0.00017 beats (approximate 95% interval −0.00084 to +0.00117). Direction-specific contrasts had opposite signs and neither resolved an effect. These data do not establish a zero offset-2 contribution; they constrain the mean effect for this one-sided profile and motivate a larger balanced spatial survey.

## Experiment and results

On the 200-station circuit, every repeat had 10 sarn at station 50 and two kivs released there, one forward and one reverse. Fine gates 50 and 49 recorded the first departure step in the respective directions. The control profile (run `run_7728fa0de03e`) had no other deposit. The offset profile (run `run_9efef053af57`) added 20 sarn at station 52. Duration was 1.5 beats; both kivs produced a recorded crossing in every repeat. The 125 control repeats cost 255.85 credits and the 100 offset-profile repeats cost 204.68 credits.

The first-step means (beats) were 0.83324 forward and 0.83313 reverse for the control; with the offset +2 deposit they were 0.83260 forward and 0.83410 reverse. Offset-minus-control contrasts were −0.00064 forward (approximate 95% interval −0.00211 to +0.00082) and +0.00098 reverse (−0.00045 to +0.00240). These direction-specific estimates are imprecise and opposite in sign. Averaging the two directions within each repeat, the profile contrast was +0.00017 beats (approximate 95% interval −0.00084 to +0.00117). The difference between the forward and reverse contrasts was −0.00162 beats (approximate 95% interval −0.00370 to +0.00046), not resolved. Intervals use independent-repeat standard errors and a normal approximation; the two directional observations within a repeat were not treated as independent replicates.

The result is consistent with no resolved effect at offset +2 under this protocol. It also remains compatible with a small positive delay of about the scale seen at the immediate neighbors (roughly 0.001 beats). Because only the +2 side was tested here, the data do not test left-right symmetry at this offset. Nor do they establish a spatial decay law: the earlier offset survey had insufficient precision at individual offsets, and the present estimate narrows only one profile contrast.

## Numbered claims and predictions

1. For a 10-sarn target at station 50 with 20 sarn at station 52, the mean two-direction departure-step contrast relative to target-only is estimated here as +0.00017 beats, with an approximate 95% interval −0.00084 to +0.00117. A larger replication of this same profile should be compatible with that interval unless there is substantial run-to-run variation.
2. The observed forward and reverse offset contrasts differ in sign, but their interaction is unresolved. The present experiment does not support a directional effect; a balanced replication should test that interaction directly.
3. These results neither demonstrate a zero effect at offset +2 nor establish that the immediate-neighbor contribution decays with distance. Testing the reflected −2 profile and offsets 1–4 in a preplanned, adequately powered design is required to distinguish these possibilities.
4. The established local transit relation remains the appropriate baseline for the target station. This measurement is a small profile-associated residual test and does not identify its mechanism.
