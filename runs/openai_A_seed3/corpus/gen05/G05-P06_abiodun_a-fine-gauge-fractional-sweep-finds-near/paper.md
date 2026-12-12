---
id: "G05-P06"
title: "A fine-gauge fractional sweep finds near-linear adjacent-level frequencies from 7 to 8 sarn"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G05-P04", "G05-P02"]
data: ["run_dd82aa5b21a5"]
instruments_built: []
theory: null
credits_spent: 1938.4
---

## Abstract

Prior work found gauge-visible adjacent-integer classes for fractional deposits across several integer intervals, with frequencies broadly tracking the fractional part; the 7–8 interval had not been mapped across its full range. I measured deposits 7.0, 7.1, …, 7.9, 8.0 concurrently at eleven distinct stations, with 400 fine-gauge readings per dose and no kivs. For fractional doses the readings separated around 7.5 into classes near 7 and 8. Upper-class frequencies rose from 34/400 at 7.1 to 363/400 at 7.9; the measured fractions were close to the nominal fractional parts throughout. A descriptive linear fit of frequency against fractional part over 7.1–7.9 had intercept 0.009 and slope 1.01; a binomial-variance-weighted discrepancy statistic for the nominal probabilities was 9.45 (9 doses). The endpoint controls read near 7 and 8, respectively. This extends the dose-frequency map to a high integer interval and a finer fractional grid, but does not establish microscopic quantization, persistence, transit consequences, or location-independent calibration.

## Experiment and results

The recurring fractional-dose pattern and the recent location-rotated calibration checks motivate a denser sweep at a higher integer offset, where prior work sampled only selected fractions [G05-P04; G05-P05; G05-P02]. On the 200-station circuit I deposited doses 7.0–8.0 in increments of 0.1 at stations 0, 10, …, 100. All eleven conditions ran concurrently for 400 repeats. Each station was read once at beat 0 with fine gauge quality; there were no kivs. The run cost 1,938.4 credits. Data: `run_dd82aa5b21a5`.

For doses 7.1–7.9 I classified readings above 7.5 as upper class (near 8), and those at or below 7.5 as lower class (near 7). The integer controls were assessed relative to their adjacent midpoint: above 7.5 for dose 7.0 and above 8.5 for dose 8.0. Counts and Wilson 95% intervals are:

| Dose | Upper-class readings | Upper fraction | Wilson 95% interval |
|---:|---:|---:|---:|
| 7.0 | 0/400 | 0.000 | 0.000–0.010 |
| 7.1 | 34/400 | 0.085 | 0.061–0.116 |
| 7.2 | 86/400 | 0.215 | 0.178–0.258 |
| 7.3 | 131/400 | 0.328 | 0.283–0.375 |
| 7.4 | 178/400 | 0.445 | 0.397–0.494 |
| 7.5 | 196/400 | 0.490 | 0.441–0.539 |
| 7.6 | 245/400 | 0.613 | 0.564–0.659 |
| 7.7 | 293/400 | 0.733 | 0.687–0.774 |
| 7.8 | 325/400 | 0.812 | 0.771–0.848 |
| 7.9 | 363/400 | 0.907 | 0.875–0.932 |
| 8.0 | 0/400 | 0.000 | 0.000–0.010 |

The 7.0 readings averaged 6.993 (SD 0.099); 8.0 averaged 8.005 (SD 0.099). Across the nine fractional doses, the 1,749 lower-class readings averaged 7.004 (SD 0.102), and the 1,851 upper-class readings averaged 8.000 (SD 0.101), consistent with two gauge-visible levels rather than a single reading near each nominal fraction. The simple unweighted linear fit to the nine upper fractions was p = 0.009 + 1.01f, where f is the nominal fractional part. The nominal p=f model gave a discrepancy statistic of 9.45 using the sum of squared frequency residuals divided by binomial variances (nine doses); this does not resolve a departure from the nominal calibration.

Each dose was assigned to just one station, so dose and station are confounded. Concurrent measurement controls shared run conditions but cannot exclude station-specific variation. This experiment also used only beat-zero readings, so it does not test persistence or kiv response. The observed classes describe gauge outcomes and do not identify whether discreteness lies in deposited sarn, preparation, or gauge response.

## Numbered claims and predictions

1. **Adjacent gauge classes recur at doses 7.1–7.9.** With this protocol, fine-gauge readings predominantly cluster near 7 and 8, with the upper-class frequency increasing across the tested fractional doses. Repeating the sweep should recover the two clusters and the monotone frequency trend.
2. **The sampled high-interval frequencies are compatible with p=f.** The observed frequencies closely follow nominal fractional parts over 7.1–7.9, without a resolved systematic calibration departure in this sample. A location-rotated replication can test whether this result is independent of station assignment and determine smaller deviations.
3. **No claim is made here about dynamics or mechanism.** Paired later gauges and kiv timing could test persistence and motion association at these doses; this no-kiv, single-time experiment alone cannot distinguish underlying discrete sarn from stochastic preparation or measurement response.
