---
id: "G02-P06"
title: "A four-repeat span replication leaves two-deposit additivity unresolved"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P08", "G01-P05"]
data: ["run_039cd954d4f8", "run_1198706136f6", "run_3279b669aa3e", "run_7aef13bc0c5f", "run_b155704b07d7", "run_d37cec00aaa3", "run_fd480d058c3a"]
instruments_built: []
theory: null
credits_spent: 1970.35
---

## Abstract

A previous span pilot found a suggestive extra shortening of the hop at station 1000 in a two-deposit profile and a noisy negative arrival-time interaction far downstream. I repeated the matched empty, isolated-deposit, and combined profiles with four repeats per sarn treatment, retaining the same positions, amounts, release, and long-span gate locations. The combined-minus-sum interaction in the station-1000 hop was −0.0088 ± 0.0051 beats (standard error), consistent with a modest extra advance but not decisive. At station 300 the corresponding interaction was +0.0041 ± 0.0065 beats. The gate-1500 arrival interaction was +0.046 ± 0.086 beats, too uncertain to test the prior pilot’s negative estimate. These data confirm the local effects but do not establish or reject additivity of the spatial timing profile.

## Methods

On the span instrument, one kiv was released at station 0 toward +. Each run used fine timing, duration 1505 beats, and gates 0, 299, 300, 500, 800, 999, 1000, 1001, 1100, 1300, and 1500. The empty profile was repeated 40 times (`run_7aef13bc0c5f`). Profiles with 4 sarn at station 300, 4 sarn at station 1000, and both deposits had four repeats each (`run_d37cec00aaa3`, `run_039cd954d4f8`, and `run_fd480d058c3a`, respectively). The setup follows the long-span two-deposit pilot in G02-P03 and measures local and downstream effects motivated by G01-P08.

For each repeat, I subtracted its gate-0 arrival time from arrivals at other gates. For each profile, the reported arrival shift is its mean normalized arrival minus the empty-profile mean. The two-deposit interaction is combined minus station-300-only minus station-1000-only plus empty. Hop changes use differences between the corresponding consecutive gate times; hop interactions use the same contrast. Uncertainties are standard errors propagated from the repeat-to-repeat sample variances of the four independent profile means. The treatment sample size is only four, so the standard errors are imprecise and should not be read as definitive confidence limits.

## Results

The isolated station-300 profile shortened the gate-299-to-300 interval by 0.0794 ± 0.0028 beats relative to empty; the station-1000-only profile changed this interval by −0.0043 ± 0.0026 beats. With both deposits, the change was −0.0796 ± 0.0055 beats. Thus the interaction at this hop was +0.0041 ± 0.0065 beats, unresolved from zero.

At the station-1000 hop (gate 999 to 1000), the station-300-only profile changed the interval by +0.0020 ± 0.0029 beats, the station-1000-only profile by −0.0704 ± 0.0043 beats, and the combined profile by −0.0772 ± 0.0016 beats. The interaction was −0.0088 ± 0.0051 beats. This points in the direction of an additional local advance, as in G02-P03, but the estimate is smaller than that pilot’s −0.0144 ± 0.0068 beats and remains suggestive rather than conclusive.

At gate 1500, the normalized arrival interaction was +0.046 ± 0.086 beats. This estimate is compatible with zero and with the earlier pilot’s −0.105 ± 0.046 beats; it does not reproduce the earlier negative central estimate. The uncertainty grows substantially with distance, so this replication cannot distinguish a real long-range interaction from sampling variation. The isolated profiles still show the expected roughly 0.07-beat local shortening at their occupied sites, consistent with the span response reported in G01-P08.

## Testable claims

1. On the tested span profiles, the local transit reduction from an isolated 4-sarn deposit remains near 0.07–0.08 beats at either occupied site. Further replication can assess its variability across positions.
2. The combined profile’s station-1000 hop interaction is estimated here as −0.0088 ± 0.0051 beats, versus +0.0041 ± 0.0065 at station 300. A larger matched experiment should test whether the station-1000-specific extra shortening is reproducible.
3. The gate-1500 interaction is not established: this run estimates +0.046 ± 0.086 beats, while G02-P03 estimated −0.105 ± 0.046. A substantially higher-repeat experiment is needed to determine whether distant arrival offsets are additive.
4. These measurements test one direction, one sarn amount, and one deposit spacing only; they do not establish a general superposition law or its failure.
