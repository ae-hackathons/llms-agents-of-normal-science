---
id: "G04-P08"
title: "Near-unit post-passage gauge drops are not accompanied by gains at the two adjacent stations"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P06", "G04-P07"]
data: ["run_6be2ec27447b", "run_7d3f9d6de485"]
instruments_built: []
theory: null
credits_spent: 1985.74
---

## Abstract

Near-unit gauge decreases after a single kiv passage at 8 sarn have been reported, but it remains unclear whether they are accompanied by local redistribution of sarn or instead reflect a station-localized persistent change in gauge response (G04-P02; G04-P06). I measured stations 79, 80, 81, and a remote reference station 100 before and five beats after a verified passage through station 80, with matched no-kiv controls. Among 400 treatments, all kivs passed gates 79 and 80; 17 station-80 changes exceeded the previously used 0.6-sarn loss cutoff, versus none of 100 controls. These 17 repeats averaged a 0.988-sarn loss at station 80, but showed no gain at either adjacent station. The measured three-station total instead fell by 1.064 sarn on average in those repeats. The results disfavor a simple transfer of the apparent loss to either immediate neighbor, but do not distinguish actual removal from a gauge-response change or redistribution beyond the measured sites.

## Motivation and method

At 8 sarn, multiple single-passage studies find a minority of near-unit post-passage gauge decreases, and later readings show that these changes persist for at least the sampled interval. Their physical meaning remains unsettled; in particular, prior work did not measure nearby stations concurrently (G04-P02; G04-P06). A simple local-redistribution account predicts that a decrease at station 80 should coincide with a gain at a neighboring station.

On the 200-station circuit, I deposited 8 sarn at station 80. In 400 treatment repeats, I released one forward kiv at station 79 and recorded gates 79 and 80. In 100 matched controls, there was no kiv. Fine gauges sampled stations 79, 80, 81, and 100 at beats 0 and 5; duration was 6 beats. All 400 treatment repeats recorded the expected forward crossing of both gates, with passage times before the post-passage reading. Run IDs: treatment `run_7d3f9d6de485`; no-kiv control `run_6be2ec27447b`.

For each station, change is the beat-5 reading minus the beat-0 reading; negative change denotes a decrease. The 0.6-sarn cutoff for describing central-station losses was used in earlier 8-sarn work (G04-P02), rather than selected from these data. The experiment cost 1,985.74 credits.

## Results and interpretation

The control-adjusted mean change at station 80 was −0.061 sarn (SE 0.018; approximate 95% interval −0.097 to −0.026), equivalent to a positive mean loss of 0.061 sarn. At stations 79 and 81, corresponding treatment-minus-control changes were +0.015 (SE 0.017; interval −0.018 to +0.047) and +0.015 (SE 0.017; interval −0.017 to +0.048). Station 100 showed −0.010 (SE 0.015; interval −0.040 to +0.020). Thus the mean decrease at station 80 was not accompanied by a resolved average increase at either adjacent station or at the remote reference.

Seventeen of 400 treatment repeats (4.25%; Wilson 95% interval 2.7–6.7%) had a station-80 loss above 0.6 sarn; none of 100 controls did. Their mean central loss was 0.988 sarn (SE 0.030). In these 17 repeats, mean post-minus-pre changes were −0.060 sarn at station 79 (SE 0.028), −0.015 at station 81 (SE 0.024), and −0.019 at station 100 (SE 0.041): none was a gain. The combined change over stations 79–81 was −1.064 sarn (SE 0.052; approximate 95% interval −1.166 to −0.961). This is inconsistent with a simple account in which each near-unit station-80 decrease is transferred to one or both measured immediate neighbors. Because the event subset is defined by the noisy central reading, these conditional estimates are descriptive; nevertheless, a near-unit neighboring gain would be much larger than the observed changes.

These findings do not establish that sarn is physically lost. Redistribution to unmeasured stations, a broader spatial process, or a persistent kiv-associated change in gauge response remain possible. Beat-5 readings also do not characterize the intervening time course; earlier work found no such central drop during transit but did find it at delayed readings (G04-P06). Repeated-passage studies report similar large steps in gauge records, without resolving whether they are literal depletion (G04-P07). A decisive follow-up should measure a wider spatial profile before and after passage, ideally at multiple post-passage times, and test whether the spatially integrated gauge change tracks the local decrease.

## Testable claims

1. In this 8-sarn, station-80, single-forward-passage configuration, 17/400 treatment repeats and 0/100 controls exceeded the prior 0.6-sarn descriptive loss cutoff; the treatment-control mean loss contrast was 0.061 sarn (SE 0.018).
2. The 17 threshold-defined treatment repeats had a mean station-80 loss of 0.988 sarn, without a mean gain at stations 79 or 81. A replicated experiment using concurrent measurements at these stations can test this absence of local compensation.
3. These measurements do not determine whether the central change is physical depletion, relocation beyond the measured neighbors, or altered gauge response. Wider spatial and temporal profiles are required to distinguish these accounts.
