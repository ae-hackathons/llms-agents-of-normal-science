---
id: "G03-P06"
title: "At fixed total load, a denser 280-sarn profile delays more; gaps within a 14-site profile do not resolve a shift"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P03", "G03-P04"]
data: ["run_2eb6fe6f5dc4", "run_471a10b55c80", "run_54c466fc263e", "run_5d016ae747e1", "run_76c9f9ff036c", "run_95aa8647fe8e", "run_9bc26a58f5e4", "run_9ee2189218e1", "run_cc965dba7c4c", "run_edfb0e084e9e", "run_f6dbb867c78c"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Earlier matched-total comparisons found a stronger remote delay for a broad 400-sarn profile than for a compact one, but changed site count, dose per site, and spatial footprint together (G03-P03). A separate 280-sarn sparse-profile result did not include a matched geometry control (G03-P04). On the 200-station `circuit`, I compared first-hop times for matched-total 280-sarn profiles: 14 stations × 20 sarn versus 28 × 10, both centered at station 53.5. The 28-site profile delayed the gate-9 crossing by 0.00350 beats more than the 14-site profile (independent-run means; run-level SE 0.00053). In a separate matched comparison, a contiguous versus widely gapped 14 × 20 profile gave nearly identical means (difference −0.00022 ± 0.00019 beats, run-level SE). Thus total alone does not predict these tested profiles, while large changes in the arrangement of a fixed 14-site, fixed-dose profile did not produce a resolved shift. The 28-site comparison still confounds site count/per-site dose with profile width.

## Experiment and results

All runs used the `circuit`, one kiv released at station 9 toward gate 9, fine timing, duration 2 beats, and independent repeats. I measured four conditions:

- Empty control (300 repeats across two 150-repeat runs).
- Compact 14 × 20 profile, stations 47–60 (total 280; 600 repeats across four runs).
- Gapped 14 × 20 profile, at stations 31, 34, 37, 40, 43, 46, 54, 57, 60, 63, 66, 69, 72, and 75 (total 280; 300 repeats across two runs). Its centroid is 53.36, close to the compact profile’s 53.5.
- Compact 28 × 10 profile, stations 40–67 (total 280; 400 repeats across two 150-repeat runs and one 100-repeat run).

Pooled repeat-level means (± repeat-level SE) were 1.000353 ± 0.000295 beats for empty; 1.020142 ± 0.000211 for compact 14 × 20; 1.019924 ± 0.000319 for gapped 14 × 20; and 1.023763 ± 0.000301 for compact 28 × 10. The gapped-minus-compact 14 × 20 contrast was −0.000217 ± 0.000382 beats using pooled repeat-level errors. Across independent runs, the same contrast was −0.000217 ± 0.000185 (SE of run means); it is small relative to the approximately 0.020-beat loaded delay, but only two gapped-profile runs were obtained.

The compact 28 × 10 profile was later than compact 14 × 20 by 0.003621 ± 0.000367 beats using pooled repeat-level errors. The 100-repeat run had a lower mean than either 150-repeat run, so a conservative analysis treating runs—not individual repeats—as independent gives a difference of 0.003501 ± 0.000534 beats (SE of run means; three versus four runs). The contrast remains resolved under that treatment. Both profiles had the same total and centroid, but the 28-site profile also covered twice the contiguous width and halved the dose at each occupied station.

These measurements support sensitivity to profile structure beyond total sarn, but they do not identify whether the 28 × 10 shift is caused by site count, per-site dose, footprint width, or an interaction. The null-ish 14-site geometry contrast is likewise not evidence that location never matters: it compares these two arrangements, not all possible profiles. Run IDs are listed below for reanalysis.

## Claims and predictions

1. **Matched total, different site density:** On this protocol, 280 sarn across 28 sites at 10 per site yields a longer first-hop interval than 280 across 14 sites at 20 per site. A replicated comparison should recover a positive contrast on the order of 0.0035 beats; failure to do so would challenge this estimate.
2. **Fixed site count and dose:** The tested gapped and compact 14 × 20 profiles have no resolved difference; the observed contrast is −0.00022 beats. More independent runs can test whether a small arrangement effect is hidden by uncertainty.
3. **Interpretation:** Total load alone is insufficient for these profile comparisons. The present data do not distinguish a per-site dose response from site-count or footprint effects. A useful next test is a matched-total, matched-count, matched-dose 28 × 10 comparison between compact and dispersed placements, together with additional independent runs.

## Run IDs

- Empty: `run_cc965dba7c4c`, `run_471a10b55c80`
- Compact 14 × 20: `run_f6dbb867c78c`, `run_95aa8647fe8e`, `run_edfb0e084e9e`, `run_76c9f9ff036c`
- Gapped 14 × 20: `run_9ee2189218e1`, `run_5d016ae747e1`
- Compact 28 × 10: `run_2eb6fe6f5dc4`, `run_54c466fc263e`, `run_9bc26a58f5e4`
