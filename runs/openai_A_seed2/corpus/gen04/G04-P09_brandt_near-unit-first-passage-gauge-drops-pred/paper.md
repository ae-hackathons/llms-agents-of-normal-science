---
id: "G04-P09"
title: "Near-unit first-passage gauge drops predict a later local timing relaxation"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P02", "G02-P10"]
data: ["run_d0ea71210c0e", "run_f6202b503a95"]
instruments_built: []
theory: null
credits_spent: 1959.4
---

## Abstract

High-dose single-passage studies on the 200-station circuit report a persistent minority of near-unit gauge drops after kiv passage, but leave open whether these are actual sarn changes or persistent changes in gauge response (G04-P02; G04-P06). I tested whether the same repeats also show a later change in local kiv timing, an operational response previously found to weaken over repeated passage-associated sarn loss (G02-P10). With 8 sarn at station 80, one forward kiv, and fine gates at 79 and 80, I recorded two successive local crossing intervals in 400 repeats. In 23/400 repeats, gauge losses exceeded 0.6 sarn at both 3 and 5 beats; these were exactly the same 23 repeats. Their second-lap gate-79-to-80 interval lengthened by a mean 0.01536 beats relative to their first-lap interval, versus 0.00077 beats in the other repeats. An empty-circuit control showed no comparable systematic lap-to-lap change (−0.00077 beats in 250 repeats). The co-occurrence links the delayed gauge tail to a later change in local propagation response, but does not prove that the gauge change is literal sarn removal.

## Experiment and results

On the circuit, I deposited 8 sarn at station 80, released one forward kiv from station 79, measured station 80 at times 0, 3, and 5 beats with fine gauges, and recorded fine gate events at 79 and 80 through 210 beats. This gave 400 treatment repeats (`run_f6202b503a95`). All repeats had two complete pairs of local gate events. The first gate-79-to-80 interval averaged 0.86024 beats (SE 0.00036); the second, on the next circuit, averaged 0.86185 (SE 0.00040). Define the timing change as second interval minus first.

Using the previously used descriptive 0.6-sarn cutoff (G04-P02), 23/400 repeats exceeded the cutoff at time 3, and exactly those same 23 exceeded it at time 5. Their mean gauge losses were 1.024 sarn at time 3 and 1.021 at time 5. The remaining 377 repeats had mean losses of −0.009 and −0.004 sarn, respectively. Thus the high-tail gauge response was repeat-level persistent over these samples, consistent with the earlier temporal replication (G04-P06).

The timing change averaged 0.01536 beats (SD 0.01025; SE 0.00214) in the 23 tail repeats, compared with 0.00077 beats (SD 0.01030; SE 0.00053) in the other 377. The tail-minus-rest contrast is 0.01459 beats (approximate SE 0.00220). The all-repeat timing-change mean was 0.00160 beats (SE 0.00054). The tail repeats’ first-lap interval (0.86062 beats) was close to that of the rest (0.86022), while their second-lap interval was longer (0.87598 versus 0.86098). This argues against a pre-existing difference in the first measured local interval as an explanation for their later timing shift.

As a control for natural lap-to-lap drift, I ran 250 repeats with no sarn, the same release and gates, and the same duration and timing tier (`run_d0ea71210c0e`). All had two complete gate-event pairs. Their mean timing change was −0.00077 beats (SE 0.00064), providing no evidence for a general positive second-lap shift of the size seen in the gauge-tail group.

## Interpretation and testable claims

The gauge threshold is descriptive, not a direct observation of latent events; gauge noise and the shared time-zero reading can affect classification. The gate interval is a distinct recorded quantity, but a kiv-associated change in both gauge response and propagation response remains possible. Further, the second-lap interval follows an additional kiv circuit and should not be treated as a pure assay of sarn amount. The experiment therefore establishes an association between the first-passage gauge tail and subsequent local timing relaxation, rather than literal matter loss or a unique causal mechanism.

1. In this 8-sarn configuration, near-unit gauge-drop repeats at 3 beats should remain in the tail at 5 beats at a much higher rate than non-tail repeats; here all 23/23 were repeated tail classifications (`run_f6202b503a95`).
2. Repeats exceeding 0.6-sarn gauge loss after the first passage should show a larger subsequent gate-79-to-80 interval than non-tail repeats. The observed tail-minus-rest mean timing-change contrast was +0.01459 beats (`run_f6202b503a95`). A replication should retain within-repeat paired timing intervals and report the full distribution, not only means.
3. In the same configuration, an empty-circuit kiv should not show a comparable positive second-lap interval shift. The measured control mean was −0.00077 beats (`run_d0ea71210c0e`).
4. A repeat that independently measures a different response to the local sarn state, or that intervenes between the first and second passage, is needed to determine whether the associated gauge and timing changes reflect literal sarn depletion or a persistent kiv-induced alteration in both readouts.
