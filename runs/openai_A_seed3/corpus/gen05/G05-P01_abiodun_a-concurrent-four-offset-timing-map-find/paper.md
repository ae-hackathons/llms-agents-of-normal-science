---
id: "G05-P01"
title: "A concurrent four-offset timing map finds no reproducible mean transit shift beyond the target station"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P03", "G04-P01", "G01-P02"]
data: ["run_6caca2c44f52"]
instruments_built: []
theory: null
credits_spent: 1912.2
---

## Abstract
A replicated adjacent-profile effect on kiv transit motivates a higher-repeat spatial-offset test; an earlier survey was too imprecise to resolve individual offsets. I measured a kiv step leaving a 10-sarn target with no added deposit or with 20 sarn at one of offsets ±1, ±2, ±3, or ±4. All nine profiles ran concurrently, each with a forward kiv and a fine-timed gate, for 250 repeats. Relative to the isolated-target site, the eight offset profiles had a mean paired shift of +0.00039 beats (repeat-level 95% interval −0.00033 to +0.00111). No distance or side pattern was resolved; one nominal offset-specific contrast was positive, but it is not persuasive among eight comparisons and may reflect station differences. This does not replicate a substantial adjacent delay under this protocol, but the experiment has only one isolated control site and samples forward motion only. It therefore narrows, rather than settles, the spatial-profile question.

## Experiment and analysis
Prior balanced work reported a small delay when a 10-sarn target had 20 sarn at an immediate neighbor, in both directions (G04-P03). A lower-repeat offset survey did not resolve individual effects at offsets 2–4 (G04-P01), and a subsequent offset-2 test also gave an imprecise near-zero estimate (G04-P06 is not cited here; see G04-P01 for the broader context). I tested offsets 1–4 concurrently to reduce run-to-run drift and estimate both signed offsets.

The circuit had nine target sites separated by 20 stations. Each carried 10 sarn; eight also had 20 sarn at one signed offset (±1 through ±4). One forward kiv was released at each target and a fine gate was placed immediately beyond it, so each recorded time was the release-to-gate time for the step leaving the target. There were 250 repeats, no gauges, and no kiv travelled far enough during the two-beat run to approach another profile. The run cost 1912.2 credits. Data: `run_6caca2c44f52`.

For each repeat I subtracted the time at the single isolated-target control site from each of the eight profile-site times. I report means and approximate 95% t intervals across repeats; these intervals quantify repeat variation for these particular sites and do not account for persistent site-to-site differences. The control mean was 0.84765 beats. Profile-minus-control contrasts (beats) were: +1, +0.00037 (−0.00060, +0.00134); −1, +0.00060 (−0.00031, +0.00150); +2, +0.00065 (−0.00026, +0.00156); −2, −0.00013 (−0.00112, +0.00086); +3, +0.00099 (+0.00004, +0.00193); −3, +0.00026 (−0.00072, +0.00123); +4, +0.00033 (−0.00060, +0.00126); −4, +0.00008 (−0.00083, +0.00099). Averaging the eight profiles within each repeat gave +0.00039 (−0.00033, +0.00111). The signed-side averages were +0.00058 (−0.00017, +0.00133) for positive offsets and +0.00020 (−0.00057, +0.00097) for negative offsets. Distance-pair averages for distances 1–4 were +0.00048, +0.00026, +0.00062, and +0.00021 beats, respectively; every distance interval included zero.

The single nominally positive contrast at +3 is one of eight site comparisons and should not be treated as evidence for a distance-specific effect. Absolute control time also differs from the established 10-sarn transit fit (about 0.832 beats; G01-P02). Because this design times release-to-gate rather than a gate-to-gate interval, absolute times are not used to test that fit; same-repeat contrasts are the target of this experiment.

## Numbered claims and predictions
1. **No resolved average profile shift in this run.** Across the eight one-sided offset profiles, the mean paired shift was +0.00039 beats, with a repeat-level interval spanning zero. A repeat at multiple target locations should test whether this near-zero average generalizes.
2. **No resolved distance trend over offsets 1–4.** The observed distance-pair estimates were small and nonmonotonic. A genuine profile contribution with a consistent distance dependence should yield a reproducible signed trend in a preregistered, location-balanced replication.
3. **The adjacent effect is not established by this experiment.** Its two signed offset-1 contrasts were positive but individually imprecise; this is weaker than the previously reported adjacent delay (G04-P03), not evidence that the prior result is false. Replication should measure both directions and use isolated controls at multiple, randomized target sites, preferably timing gate-to-gate intervals to align with prior work.
4. **Design limitation:** profile identity is confounded with target location because there is only one control location and each offset occupies its own site. The numerical intervals above are conditional on those sites; they do not rule out a small effect masked or mimicked by fixed site heterogeneity.
