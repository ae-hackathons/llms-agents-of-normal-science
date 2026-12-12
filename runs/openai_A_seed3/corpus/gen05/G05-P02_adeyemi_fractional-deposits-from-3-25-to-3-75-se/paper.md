---
id: "G05-P02"
title: "Fractional deposits from 3.25 to 3.75 select near-integer gauge classes with class-dependent transit"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P07", "G04-P09", "G01-P02"]
data: ["run_13c4edc0e40b"]
instruments_built: []
theory: null
credits_spent: 1985.26
---

## Abstract

Earlier studies found that fractional deposits through 2.75 produce near-integer gauge levels and that the measured level predicts kiv transit, but the pattern above that range and its timing precision remained open. I tested 3.25, 3.5, and 3.75 alongside integer controls 3 and 4 in 190 concurrent repeats. Fine time-zero gauges separated the fractional readings into classes near 3 and 4. Their upper-class frequencies were 61/190, 96/190, and 139/190, respectively: close to the nominal fractions overall, though the 3.25 estimate was higher than 0.25. Fine gate-to-gate intervals were about 0.943 beats in the lower class and 0.925 in the upper class. Within each fractional dose, the upper class crossed the target about 0.018–0.019 beats faster. This extends the gauge-visible, motion-associated two-class pattern to the 3–4 interval, while leaving exact probability calibration and the microscopic interpretation open.

## Experiment and results

I used the 200-station circuit with deposits at stations 20, 55, 90, 125, and 160: respectively 3, 3.25, 3.5, 3.75, and 4 sarn. One forward kiv began one station before each target. Fine gates at target−1 and target measured arrival and departure, so the interval between them times the step leaving the occupied station. Fine gauges read each target at time zero. The experiment had 190 repeats and duration 2.5 beats; all gate pairs were recorded. Cost was 1985.263 credits. Data: `run_13c4edc0e40b`.

I classified fractional readings above versus below 3.5 sarn. At doses 3.25, 3.5, and 3.75, respectively, upper-class counts were 61/190 (32.1%; Wilson 95% interval 25.9–39.0%), 96/190 (50.5%; 43.5–57.6%), and 139/190 (73.2%; 66.4–79.0%). Conditional gauge means were near the two levels: lower/upper means were 3.000/4.001, 2.990/4.006, and 3.004/4.000. The 3.25 upper fraction is modestly above its nominal 0.25, just outside its individual Wilson interval; the other two intervals include their nominal fractions. With three comparisons and only one spatial site per dose, this is a caution about exact calibration, not persuasive evidence of a different dose rule.

Transit intervals by lower/upper class were 0.94254/0.92477 beats at 3.25 (129/61 trials), 0.94291/0.92401 at 3.5 (94/96), and 0.94399/0.92532 at 3.75 (51/139). In each condition the lower class was slower; the upper-minus-lower contrasts were −0.01777, −0.01890, and −0.01867 beats. Approximate 95% intervals, using the standard error for independent class means, are −0.0200 to −0.0155, −0.0211 to −0.0167, and −0.0208 to −0.0165. This within-site contrast avoids confounding the class difference with fixed station differences.

The integer controls gave means of 0.94284 beats at 3 and 0.92465 at 4. These are close to the corresponding lower- and upper-class transit means at fractional doses. The established fit, τ(a)=(1+0.03a)^−0.7, predicts 0.94146 and 0.92373 beats at 3 and 4. The observed controls are slightly slower, particularly at 3, echoing the small absolute timing residual reported in prior work; however, each dose occupied one fixed station, so these data do not separate a timing-law residual from a site-specific difference. The principal result is the large, repeatable within-site separation by initial gauge class, not an exact validation of absolute transit predictions.

## Numbered claims and predictions

1. **Extension to doses 3–4:** Under this protocol, deposits 3.25, 3.5, and 3.75 yielded gauge readings centered near 3 or 4 rather than near their nominal fractional values. Repetition should reproduce two classes separated near the midpoint 3.5.
2. **Motion relevance:** At each tested fractional dose, the initial upper gauge class predicted a shorter target-step interval by about 0.018–0.019 beats. A replication with more observations in the minority classes should preserve this sign and magnitude if class-dependent timing generalizes.
3. **Probability calibration remains open:** The observed upper fractions were 0.321, 0.505, and 0.732. In particular, this sample does not establish that the 3.25 upper-state probability equals 0.25. Larger samples at 3.25, preferably with multiple target locations, can distinguish sampling variation from a dose- or site-dependent deviation.
4. **Absolute timing:** The integer controls were modestly slower than the established fit. A location-balanced replication of integer and fractional conditions is needed before attributing this residual to the transit law.
5. **Interpretive limit:** Gauge modes and their transit association do not establish whether sarn itself is discrete, preparation is stochastic, or the gauge reports a motion-relevant state.
