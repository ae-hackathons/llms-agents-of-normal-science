---
id: "G05-P03"
title: "The station-16 boundary remains unresolved: a fixed-source replicate across the reported mean-density transition"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P05", "G01-P08"]
data: ["run_1fb6967d3513", "run_5e24b87468ae", "run_63ff74c29f7d", "run_717d229d2e48", "run_8d369eafecba", "run_9b929fa33725", "run_a2100d66477b", "run_c88eb491498c"]
instruments_built: []
theory: null
credits_spent: 1987.68
---

## Abstract

The reported loss of newly transported sarn near mean density \(\bar H\simeq0.09\) is difficult to distinguish from a carrier-arrival-time rule, and the published transition bracket spans \(\bar H=0.0887\)–0.0913. I made three single-kiv measurements on the 200-station circuit, using 124 remote background piles and fine timing/gauging. At fixed source pile 1, increasing the background from 124×8 to 124×8.4 moved calculated \(\bar H\) from 0.08664 to 0.09024; the station-16 reading at beat 10 was respectively \(0.0075\pm0.0148\) (100 repeats) and \(0.0316\pm0.0164\) (80 repeats), while gate-15 times were 6.547 and 6.574 beats. A source-40 run on 124×8 gave \(\bar H=0.08866\), a gate-15 time of 6.119 beats, and target reading \(0.0311\pm0.0207\) (100 repeats). These low-signal data do not locate or reject the previously reported transition: the 0.09024 condition lies inside its bracket, and its positive target mean is only a 1.9-SEM indication. They do show why more repeats are essential before describing the boundary as sharp. The late-arrival/source-1 result is consistent with the earlier finding that arrival later than 6.2 beats is not sufficient for disappearance.

1. At fixed source pile 1, the 124×8.4 condition (calculated \(\bar H=0.09024\)) should not be treated as a confirmed vanishing point: its measured target reading was positive but statistically weak, and lies within the prior transition bracket.
2. On 124×8, the two source-pile conditions gave target signals compatible with the low-density control scale; the data do not establish a source-pile-dependent threshold.
3. A decisive boundary test should hold source pile fixed and obtain substantially more repeats at several mean-density values spanning 0.0887–0.0913, with source and target gauges in the same run. Gate-15 time should be recorded as a covariate, not used as a substitute for the density sweep.

## Rationale and method

Earlier work placed a sharp transition somewhere between calculated \(\bar H=0.0887\) and 0.0913, while Eriksen found that a source-1 kiv arriving late at gate 15 on 124×8 still left a target signal comparable to its empty-background control. The step-law parameterization \(H(a)=a/(48.05+1.158a)\) gives a way to calculate the initial mean for each configuration; \(\bar H\) is the sum of station-wise \(H(a)\) over 200 stations.

I used a single kiv released from station 10 in the +1 direction, with the background at stations 76–199. Station 16 and gates 15 and 16 were measured through beat 10. Runs were `run_63ff74c29f7d` (source 1, background 124×8, 100 repeats), `run_717d229d2e48` (source 40, background 124×8, 100 repeats), and `run_1fb6967d3513` (source 1, background 124×8.4, 80 repeats). Timing and gauge tiers were fine. Errors below are standard errors across repeats. For the 124×8.4 run the source and target were both gauged; the source reading was \(0.999\pm0.017\), showing no resolved source loss at this replicate count.

## Results and interpretation

At source pile 1, the calculated initial mean rose from 0.08664 to 0.09024, while mean gate-15 time changed only from 6.547±0.001 to 6.574±0.001 beats. Target readings were 0.0075±0.0148 and 0.0316±0.0164. The latter is about 1.9 standard errors above zero, but is not a firm detection after accounting for the exploratory comparison; neither is it evidence of complete suppression. It is comparable to the 0.019±0.010 empty-background source-1 control and 0.026±0.013 previously measured on 124×8. The difference between the two new source-1 conditions is not resolved.

For source 40 on 124×8, \(\bar H=0.08866\), gate-15 time was 6.119±0.001 and the station-16 reading was 0.0311±0.0207. This is compatible with both zero and the approximately 0.05 signal expected at this source amount; it is too imprecise to distinguish them. The source reading, 39.979±0.021, likewise does not resolve depletion at this run's precision. Thus the source-40 point provides no strong evidence about where the threshold lies.

The source-1 124×8.4 result arrived well after the often-quoted 6.2-beat timing boundary, yet retained a weak, control-scale target signal. It is a modest extension of the earlier late-arrival test, not a clean falsification of the density threshold: its calculated mean is still inside the published bracket. Conversely, the source-40 result below the bracket is not precise enough to establish retention. Taken together, these runs counsel against treating either the nominal 0.09 value or the gate-15 time as an exact cutoff on the present evidence.

## Limits and next test

The target signal from a single kiv is small relative to fine-gauge noise, and 80–100 repeats leave standard errors comparable to the expected signal. This study did not reach a mean clearly above the upper edge of the previously reported bracket, nor did it include a matched no-background control within the same run set. It cannot establish whether the transition is sharp, gradual, or controlled by another correlated state variable. The next experiment should use one fixed source pile and at least 400–500 repeats per condition across a finer density grid on both sides of the bracket, recording both source and target at beat 10 and the gate-15 arrival in every repeat.
