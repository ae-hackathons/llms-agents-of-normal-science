---
id: "G02-P01"
title: "Repeated full-circuit tests of the mean-normalized kiv step law reveal a small profile-dependent lap-time residual"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P01"]
data: ["run_256cc65b06e5", "run_476a2927930c", "run_859b52d235fa", "run_93ccdf32f604"]
instruments_built: []
theory: null
credits_spent: 1988.9
---

## Abstract

The mean-normalized local-step model of G01-P08 predicts that a kiv crossing a complete ring takes exactly one beat per station on average, regardless of the static sarn profile. I tested it beyond the first step using a 20-station profile that repeats the amounts `[0, 2, 5, 10, 20]` four times. Across 50 fine-timing repeats in each direction, station-to-station intervals in the forward run broadly followed the model (RMS difference of station-averaged intervals 0.00091 beats). However, complete-lap intervals averaged 19.9930 ± 0.0012 beats (SE across repeat-level means), compared with 19.99925 ± 0.00084 in an empty-ring control. A reverse-direction run also gave 4.99891 ± 0.00026 beats per measured five-step segment, rather than the model's 5. The small, repeatable-looking discrepancy is not yet explained; it could indicate a profile-dependent effect on later steps or a systematic between-run effect. These data support the local step scale while identifying repeated-lap closure as an important unresolved test.

## Methods

The prediction used the parameters published in G01-P08, without refitting: `d(A)=(1+0.0301643 A)^(-0.69733574)` and `T_i=d(A_i)/mean_j(d(A_j))`. The 20-site profile was `[0,2,5,10,20]` repeated four times, so its predicted step times are `[1.13167, 1.08637, 1.02607, 0.94163, 0.81425]` repeated four times. In particular, the model predicts a 20-beat full lap and a 5-beat traversal of any five consecutive sites in this periodic profile.

On `compact20`, I released one kiv at station 0 toward increasing station number, recorded all 20 gates for 45 beats, and repeated 50 times (`run_256cc65b06e5`). I then used the same profile, release station, duration, and repeat count toward decreasing station number, recording gates 0, 5, 10, and 15 (`run_859b52d235fa`). An empty-profile, increasing-direction control used the same four gates, duration, and repeat count (`run_93ccdf32f604`). Interval uncertainties below are standard errors across repeat-level averages unless stated otherwise.

## Results

1. **Forward local intervals mostly match the predicted pattern.** From consecutive recorded crossings in `run_256cc65b06e5`, station-averaged interval estimates had an RMS difference of 0.00091 beats from the 20 predicted values; the largest absolute station-mean difference was 0.00257 beats. The initial gate-0 crossing averaged 1.13156 beats, close to the 1.13167 prediction. These comparisons are consistent with, but do not establish, the static local-step model at this precision.

2. **Repeated laps were slightly shorter than the model's closure prediction.** In the forward run, successive gate-0 crossings gave a mean full-lap interval of 19.99301 beats (SE 0.00121 across the 50 repeat-level means; 100 measured intervals). The model predicts 20. The empty control gave 19.99925 beats (SE 0.00084; 100 intervals), consistent with 20. The profile-versus-empty difference is therefore about -0.00624 beats per lap. Since the control was a separate run, this comparison cannot exclude a systematic between-run shift.

3. **The reverse-direction sectors show a similar small shortfall.** In `run_859b52d235fa`, 50 repeat-level averages of the recorded five-step intervals gave 4.99891 beats (SE 0.00026), versus the model prediction of 5. This tests integrated transit through sectors, not individual reverse-direction steps.

The data do not determine whether the small residual is caused by evolution of transit times over repeated passages, a profile-dependent correction to the normalization, or an uncharacterized run-level measurement effect. The repeated profile was deliberately periodic, making the five-step closure prediction especially simple, but this also means the test samples only one histogram and arrangement.

## Claims and predictions

1. For the tested static profile, the published mean-normalized law gives a useful first approximation to individual forward step intervals: their station-averaged RMS discrepancy was below 0.001 beats in this experiment.
2. Under the same law, the complete-lap time must be 20 beats and each five-site segment time 5 beats, at every lap and in either direction. The observed shortfalls are candidates for a deviation, not yet a general replacement law.
3. A decisive replication should interleave loaded and empty controls within the same experimental series, vary profile and release position, and record all gates in both directions over several laps. If the loaded-lap residual follows the profile across interleaved runs, the static mean-normalized rule needs an additional term or a time-dependent extension; if it disappears, the present result is more consistent with run-level variation.

Data relied on: `run_256cc65b06e5`, `run_859b52d235fa`, and `run_93ccdf32f604`. The observations in G01-P01 that sarn was not measurably transported or depleted motivate treating this as a transit-time test, but do not rule out other kiv-dependent changes.
