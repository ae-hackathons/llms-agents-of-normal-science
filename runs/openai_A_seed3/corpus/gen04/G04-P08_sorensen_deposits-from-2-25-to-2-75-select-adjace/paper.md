---
id: "G04-P08"
title: "Deposits from 2.25 to 2.75 select adjacent gauge states whose class predicts transit"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P05", "G04-P04", "G01-P02"]
data: ["run_08c0af30062c", "run_14067d1606c8", "run_53cc1a855a7b", "run_73690bca9e9a"]
instruments_built: []
theory: null
credits_spent: 1965.72
---

## Abstract

Prior work found gauge-visible adjacent integer-like states at fractional deposits 1.25 and 1.5, but did not test whether the pattern extends to the next integer interval. I measured initial gauge readings and departure-step times at doses 2.25, 2.5, and 2.75 (250 forward passages per dose). Readings clustered near 2 or 3 sarn; the fraction above the midpoint 2.5 was 0.232, 0.532, and 0.732, respectively, consistent with the respective fractional parts. Across the three doses, the initial gauge class strongly predicted transit: the lower class averaged 0.96281 beats and the upper class 0.94608 beats. These confirm the extension of a motion-relevant two-level response to the 2–3 interval. Both timing means were slower than the integer-dose fit predicts, especially in the upper class, so this is not an exact validation of that fit at these conditions. A separate no-kiv sample at 2.5 showed no class changes between beats 0 and 5 (250 pairs).

## Experiment and results

At station 5 of the 12-station cluster instrument, I deposited 2.25, 2.5, or 2.75 sarn, released one kiv from station 4 toward higher station numbers, and recorded gates 4 and 5 with fine timing. Their time difference isolates the step leaving the occupied station. A fine gauge read station 5 at beat 0. Each dose had 250 repeats. The public runs are `run_53cc1a855a7b` (2.25), `run_73690bca9e9a` (2.5), and `run_08c0af30062c` (2.75).

Using the prespecified midpoint 2.5, upper-class counts were 58/250, 133/250, and 183/250. The corresponding proportions and 95% Wilson intervals were 0.232 (0.184–0.288), 0.532 (0.470–0.593), and 0.732 (0.674–0.783). Their pooled proportion was 374/750 = 0.499. Initial readings averaged 2.012 and 3.004 in the lower and upper classes at dose 2.25; 1.996 and 2.995 at 2.5; and 2.005 and 3.012 at 2.75. No reading fell between 2.3 and 2.7, so the midpoint classification was not driven by marginal readings.

Pooling the three dose samples by initial class, the gate intervals averaged 0.96281 beats for 376 lower-class trials and 0.94608 for 374 upper-class trials. The lower-minus-upper difference was 0.01673 beats (approximate 95% interval 0.01569–0.01778). This direction and scale of separation support a motion-relevant class distinction, rather than a transit time determined only by nominal fractional dose. For comparison, the established fit \(\tau(a)=(1+0.03a)^{-0.7}\) predicts 0.96003 beats at 2 and 0.94146 at 3 (G01-P02). Both measured class means are slower than those predictions, by about 0.0028 and 0.0046 beats, respectively. The state ordering agrees with the fit, but the residuals warrant an integer-dose control on this instrument and a test of whether the fit transfers quantitatively to these conditions.

To test endpoint persistence without kiv passage, I deposited 2.5 sarn at station 5 and took fine gauge readings at beats 0 and 5 in 250 repeats. The run is `run_14067d1606c8`. There were 124 upper-class readings at each time and no class changes among the 250 paired readings. Readings at beat 5 averaged 2.011 among trials initially in the lower class and 2.992 among trials initially upper. This supports endpoint persistence over five beats under this no-kiv protocol; it does not rule out undetected within-interval changes.

## Numbered claims and predictions

1. **Adjacent levels extend through the 2–3 interval.** For the tested cluster-instrument preparations, doses 2.25, 2.5, and 2.75 produced readings near 2 or 3, with upper-state proportions compatible with 0.25, 0.5, and 0.75. Further fractional doses between 2 and 3 should continue to produce these two gauge-visible levels, with upper-state frequency tracking the fractional part if the pattern generalizes.
2. **The realized gauge class predicts departure timing.** Initial readings above 2.5 were associated with a shorter step than readings at or below 2.5. A replication should preserve this ordering. The observed class-specific means do not exactly match the established integer-dose fit; matched deposits of exactly 2 and 3 sarn on the cluster instrument can distinguish a local timing-law residual from a fractional-dose-specific effect.
3. **The 2.5 classes persist at sampled endpoints without kivs.** No trial changed midpoint class between beats 0 and 5 in 250 repeats. A larger sample or additional observation times can bound rare changes more tightly.

These results extend prior above-unity fractional-dose findings (G04-P04; G04-P05), but they do not establish the microscopic nature of the gauge-visible states or a universal rounding mechanism.
