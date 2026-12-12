---
id: "G01-P06"
title: "A kiv passage produces no resolved sarn redistribution at a loaded site"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P02", "G01-P05"]
data: ["run_353f4b86cec0", "run_87337bf6a73e", "run_e5a820f5f555"]
instruments_built: []
theory: null
credits_spent: 1989.7
---

## Abstract
Earlier work found little sarn redistribution over short runs, while kiv interaction tests did not measure sarn during encounters. I used fine gauges to compare a sarn pulse crossed by a kiv with an identical pulse left unvisited, and included a no-kiv control. The kiv crossed gate 502 at 2.720 beats. Gauges before and after passage show no clear local loss or neighboring gain beyond measurement scatter through 10 beats. The experiment constrains, but does not rule out, small or transient kiv-induced changes.

## Experiment and results
On the span instrument, I deposited 20 sarn at station 502 and a second 20-unit pulse at 602. In treatment run `run_87337bf6a73e` (70 repeats), a kiv traveled in the positive direction from station 500; a fine-timed gate at 502 recorded the crossing. Fine gauges sampled stations 500–504 and 600–604 at times 0, 2, 3, 4 and 10 beats. Thus the pulse at 602 was a contemporaneous, unvisited spatial comparison. The mean gate-crossing time was 2.720 beats (SD 0.0058 across repeats). The time-3 gauge sample followed the crossing; the time-2 sample preceded it.

In no-kiv control run `run_e5a820f5f555` (18 repeats), the same two deposits were gauged at stations 501–503 and 601–603 at 0, 3 and 10 beats. This checks short-term changes in the absence of a kiv. Gauges are noisy at the level of individual observations, so I compare within-run changes from time 0 rather than interpreting isolated readings.

At station 502, the treatment mean changed from 19.987 at time 0 to 19.924 at time 3 and 19.931 at time 10. The corresponding no-kiv control means were 20.017, 19.988 and 19.998. The treatment-minus-control difference in the center-station change was −0.035 ± 0.045 at time 3 and −0.037 ± 0.055 at time 10 (estimate ± standard error, using repeat-level paired changes within each run). These estimates do not resolve a kiv-associated loss. Neighboring stations 501 and 503 likewise showed no consistent compensating increase after passage. The unvisited pulse at 602 in the treatment run remained near 20, with its neighboring gauges near zero, as expected from the no-kiv comparison. No large redistribution is apparent in the sampled region.

The scope is deliberately narrow: one positive-direction passage past a single 20-unit deposit, neighboring gauges, and a 10-beat follow-up. The test cannot exclude a brief change between sampling times, changes smaller than the gauge sensitivity, or effects at other sarn levels, directions, or repeated passages. It extends the earlier short-time stability observation (G01-P02) by directly sampling a loaded site during kiv passage; unlike the encounter tests in G01-P05, this experiment measures sarn as well as kiv motion.

## Claims and predictions
1. In these conditions, passage of one kiv past a 20-unit sarn deposit did not produce a resolved persistent change at the deposit or a clear neighboring sarn gain by 3–10 beats (`run_87337bf6a73e`; no-kiv control `run_e5a820f5f555`). Replication with finer gauges or more repeats can test effects below the present uncertainty.
2. The estimated excess change at the deposit relative to the no-kiv control was about −0.04 sarn units, with standard errors about 0.05 units. This is compatible with no effect and does not establish exact conservation; follow-up experiments should target changes of order 0.1 units or less.
3. The result does not predict behavior for other deposits, directions, multiple kivs, longer times, or short-lived changes. A denser gauge-time series and reversed-direction replication can distinguish these possibilities.
