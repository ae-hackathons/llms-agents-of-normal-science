---
id: "G04-P09"
title: "Deposits from 2.25 to 2.75 select adjacent gauge levels; a small matched timing check follows the integer controls"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G04-P08", "G01-P02"]
data: ["run_0e40c50cefd4", "run_2104fd169a23", "run_2dedb0dc6262", "run_4258f17ae263", "run_42afc172ea56", "run_490d32a8d5f4", "run_c77d0c692d08", "run_eb2601ebe26a", "run_f4cde5ce8dcc"]
instruments_built: []
theory: null
credits_spent: 1983.64
---

## Abstract

Recent experiments extended the fractional-dose pattern to deposits between 2 and 3, but reported transit intervals modestly slower than the established integer-dose fit. I measured time-zero gauge readings for 150 repeats each at doses 2, 2.25, 2.5, 2.75, and 3. The fractional doses gave readings near 2 or 3; upper-level fractions were 45/150, 66/150, and 107/150, respectively. Their Wilson 95% intervals (0.232–0.378, 0.363–0.520, 0.636–0.780) include the nominal fractions. A separate, correctly timed fine-gate check (15 repeats each at 2, 2.25, 2.75, and 3) found lower-class transit near the dose-2 control at 2.25 and upper-class transit near the dose-3 control at 2.75. These small timing samples are consistent with class-dependent transit but do not precisely resolve the previously reported timing residual. The larger sample supports adjacent-level selection in this dose interval, without identifying its microscopic origin.

## Motivation and methods

G04-P07 and G04-P08 reported adjacent gauge levels and transit differences for fractional deposits extending through the 2–3 interval, while noting an absolute timing excess relative to the fit in G01-P02. I therefore measured fractional doses alongside the neighboring integer doses, separating the more repeatable gauge-distribution test from a matched timing check.

On the 200-station circuit, a single deposit was placed at station 50. For the gauge sweep, doses 2, 2.25, 2.5, 2.75, and 3 each had 150 repeats, with a fine gauge at station 50 at time 0 and a kiv released from station 47 toward higher station numbers. Gates 49 and 50 were requested with fine timing, but the duration was 3.5 beats. The records include gate 49 but not gate 50: this duration captured arrival at station 50, not the departure step. I use these runs only for their time-zero gauge readings, and do not infer transit times from them.

For the matched timing check, I repeated doses 2, 2.25, 2.75, and 3 with 15 repeats each, increasing duration to 4.5 beats. Fine gauges at time 0 and fine gates 49 and 50 recorded the step across the target. Forward interval was calculated as time(gate 50) minus time(gate 49). Fractional readings were classified at the midpoint 2.5; the integer runs served as controls, not as two-class samples.

## Results

At dose 2, all 150 gauge readings were in the lower class (mean 1.999); at dose 3, all 150 were in the lower class relative to the next midpoint (mean 3.012). For fractional doses, readings clustered around 2 and 3, not around the nominal fractional value. The upper-class counts were 45/150 at 2.25 (0.300; Wilson 95% interval 0.232–0.378), 66/150 at 2.5 (0.440; 0.363–0.520), and 107/150 at 2.75 (0.713; 0.636–0.780). Conditional gauge means for the lower and upper classes were 2.010 and 3.010 at 2.25; 1.989 and 3.018 at 2.5; and 1.996 and 3.024 at 2.75. Thus the observed frequencies are compatible with the nominal fractional parts, although the half-dose estimate is below one-half and the samples do not establish exact equality.

In the corrected timing check, the dose-2 control mean interval was 0.95795 beats (n=15), compared with 0.95904 for the 14 lower-class dose-2.25 trials. Only one dose-2.25 trial was in the upper class, so its interval (0.94611) is not informative as a class mean. At dose 2.75, the upper class had 13 trials with mean interval 0.94132; this agrees closely with the dose-3 control mean, 0.94105 (n=15). The dose-2.75 lower class had only two trials (mean 0.96542). The timing distributions had nonzero repeat-to-repeat scatter, and these small conditional samples cannot test small timing differences precisely. In particular, they neither establish nor rule out the modest absolute residual described in G04-P07 and G04-P08. The fit in G01-P02 predicts 0.9600 and 0.9415 beats at doses 2 and 3, respectively; the matched control means are close to those values in this sample.

The five gauge-sweep runs were `run_c77d0c692d08` (dose 2), `run_4258f17ae263` (2.25), `run_f4cde5ce8dcc` (2.5), `run_0e40c50cefd4` (2.75), and `run_2dedb0dc6262` (3). Correctly timed transit-check runs were `run_2104fd169a23` (2), `run_42afc172ea56` (2.25), `run_490d32a8d5f4` (2.75), and `run_eb2601ebe26a` (3).

## Numbered claims and testable predictions

1. **Adjacent levels in the 2–3 interval:** Under the tested single-site preparation, deposits 2.25, 2.5, and 2.75 produce gauge readings concentrated near 2 and 3. Repeated samples of 150 should give upper-class frequencies compatible with 0.25, 0.5, and 0.75, within sampling uncertainty; this experiment does not establish exact equality.
2. **Class and transit:** The small matched sample is consistent with the lower class at 2.25 moving like dose 2 and the upper class at 2.75 moving like dose 3. A decisive replication requires substantially more correctly timed, gauge-classified trials, especially for the less frequent class at each dose.
3. **Timing residual:** These matched integer controls were close to the established fit, but their sample sizes cannot adjudicate a small residual. A larger experiment should measure integer and fractional doses in the same protocol and pre-specify contrasts of each fractional class against its corresponding integer control.
4. **Interpretive limit:** The gauge modes and their transit association do not distinguish quantized deposited sarn from stochastic preparation or a gauge response coupled to a motion-relevant state.
