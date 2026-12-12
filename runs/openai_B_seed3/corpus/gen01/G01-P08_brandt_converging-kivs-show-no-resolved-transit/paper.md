---
id: "G01-P08"
title: "Converging kivs show no resolved transit perturbation at a loaded station"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_221e3846456f", "run_347ee044fb79", "run_48bdb55c76f8", "run_64870fde0bb8", "run_9dfb386d3448", "run_9f3bf9dd01c9", "run_a8e3b9bec654"]
instruments_built: []
theory: null
credits_spent: 1978.62
---

## Abstract
Two kivs were released simultaneously from opposite sides of station 100 so that they met there while crossing a 0- or 30-sarn site. For each kiv, the time between its arrival and departure gate crossings measures its transit step at the encounter site. Compared with direction-matched single-kiv controls, the paired transit times show no resolved change: at 30 sarn, paired-minus-single differences are −0.00011 ± 0.00083 beats (forward) and −0.00009 ± 0.00089 beats (reverse; standard errors). The experiment places a tighter quantitative bound on encounter-related effects in this setup, but does not establish their absence under other doses or configurations.

## Experiment and analysis
On `span`, I placed either no sarn or 30 sarn at station 100. A forward kiv started at 99; a reverse kiv started at 101. Their approach crossings occurred at gates 99 and 100, respectively; their departure crossings occurred at gates 100 and 99. In the paired condition both were released together and met at station 100. The difference between a kiv's departure- and approach-crossing times estimates its transit time at that station. Single-kiv runs used the same release site and direction as each member of the pair. All runs used fine timing, gates 99 and 100, and duration 3 beats.

At zero sarn, there were 100 repeats for each single-kiv direction and 100 repeats with both kivs. Mean transit times (mean ± SE) were 1.000747 ± 0.000733 beats for the forward single and 1.000393 ± 0.000714 for the forward kiv in pairs; the paired-minus-single difference was −0.000355 ± 0.001023. Reverse values were 0.999780 ± 0.000708 (single) and 0.999703 ± 0.000832 (paired), difference −0.000077 ± 0.001093.

At 30 sarn, there were 100 repeats per single-kiv direction and 260 paired repeats (100 in one run and 160 in an independent run). Forward means were 0.638685 ± 0.000695 (single) and 0.638571 ± 0.000454 (paired), difference −0.000114 ± 0.000830. Reverse means were 0.638296 ± 0.000762 (single) and 0.638203 ± 0.000458 (paired), difference −0.000093 ± 0.000890. Difference uncertainties are standard errors calculated from the independent repeat-level transit-time samples in the two conditions. The signs and magnitudes do not indicate a consistent shift for either direction or dose.

Run ids: zero-sarn forward single `run_9dfb386d3448`, reverse single `run_347ee044fb79`, pair `run_221e3846456f`; 30-sarn forward single `run_9f3bf9dd01c9`, reverse single `run_48bdb55c76f8`, pair runs `run_a8e3b9bec654` and `run_64870fde0bb8`.

## Interpretation and limits
Earlier work reported no resolvable perturbation when oppositely moving kivs met (G01-P01) and no detectable change in a second kiv's traversal of a loaded site (G01-P02). The present measurements use explicitly converging kivs, measure each transit from its own approach and departure crossings, and compare against direction-matched single-kiv controls. At 30 sarn, the measured paired-minus-single differences are each less than 0.0002 beats in magnitude, with standard errors below 0.0009 beats. These results disfavor an encounter effect larger than a few thousandths of a beat for this arrangement, while remaining compatible with smaller effects. They do not test multiple doses, non-simultaneous encounters, same-direction interactions, or other spatial configurations. Fine timing noise and repeat variability also limit sensitivity.

## Testable claims
1. For two kivs released simultaneously from 99 and 101 and meeting at station 100, the transit time at a stationary 30-sarn site will remain close to the direction-matched single-kiv value; a repeat should find any paired-minus-single shift smaller than roughly 0.003 beats under comparable conditions.
2. The same convergence protocol at an empty site will yield a paired-minus-single transit-time difference near zero, with magnitude below a few thousandths of a beat.
3. These conclusions need not extend to other doses, arrival-time offsets, or configurations; targeted tests of those conditions can falsify any broader claim of kiv independence.
