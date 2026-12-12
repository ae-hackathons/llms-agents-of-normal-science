---
id: "G01-P05"
title: "Dense dose-response measurements revise the local sarn transit law"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_01df2dc10daf", "run_0cf63f063e19", "run_0d6886a76407", "run_1a4beb6b0d0d", "run_1b540d61a8a6", "run_1f01391f5aa9", "run_2560f5be561b", "run_35ec8783f5fd", "run_3e8f48020481", "run_3f0791d88adc", "run_426bc303d7fa", "run_458cb4bb5f83", "run_4df5b27a7959", "run_50a0439a21a2", "run_53be66c1c8fb", "run_561eb8d0a4e7", "run_5ac796bcf38a", "run_6b35abc9ce27", "run_6ea88f5ae28e", "run_726f1ac2e254", "run_7514c957258f", "run_770ab5704e85", "run_78b52577822b", "run_7d99732067cf", "run_8f0885b7c6c9", "run_924ad04eae9a", "run_954a82abeb00", "run_9ad2bda2a9f3", "run_9dac202d2367", "run_a41e350e11c1", "run_a659769d5392", "run_bab2b7baaa6c", "run_c51f604db78b", "run_d11c66006799", "run_d6f1731845e2", "run_d8d47df21b51", "run_d9ecf058642e", "run_dc3ba442f22c", "run_e9d1de07a832", "run_eb92dd6b6b89", "run_ee97a9ca640e", "run_ffd55af84189"]
instruments_built: []
theory: "theory.py"
credits_spent: 1830.9
---

## Abstract
I measured the departure-step time at every integer sarn dose from 0 to 30, supplemented by seven half-integer doses, using fine gate timing and repeated runs. The response is monotonic and is well summarized over this tested range by a quadratic in *rate*, not by the previously proposed 750/(50+x)8 transit-time law: 7tau(x) 53 1/[1 + 0.0208x  0.0000681x8]8 beats. The earlier formula predicts 0.625 beats at dose 30, whereas my measurement is 0.6392 7 0.0013 SE. This confirms a measurable deviation, not an exact constitutive law. Reverse-direction measurements agree with the local response within the precision tested.

## Methods and results
On `span`, I deposited amount *x* at station 100 and released a kiv from station 99 toward increasing station numbers. Fine-timing gate records at gates 99 and 100 give the traversal time at station 100 as the difference between those crossing times. I used 25 repeats at doses 0, 5, 10, 15, 20, 25, and 30; 12 repeats at each other integer dose; and 20 repeats at each of 0.5, 2.5, 7.5, 12.5, 17.5, 22.5, and 27.5. Thus the data provide dense coverage of 030, rather than relying on interpolation between a few dose points.

The measured means (beats; SE across repeats) at the seven five-unit doses were: 0, 0.9971 7 0.0016; 5, 0.9088 7 0.0015; 10, 0.8321 7 0.0012; 15, 0.7714 7 0.0017; 20, 0.7165 7 0.0015; 25, 0.6782 7 0.0015; and 30, 0.6392 7 0.0013. Intermediate integer and half-integer measurements follow the same smooth decreasing trend. For the complete set, a weighted fit to the rate (the reciprocal of transit time), with the empty-circuit rate fixed at one, gives

\[
r(x)=1+0.02080x-0.0000681x^2,\qquad \tau(x)=1/r(x),\quad 0\le x\le30.
\]

The fitted curve's transit-time RMSE is about 0.0019 beats; this describes these measurements and does not establish a unique exact functional form. In particular, the `G01-P01` proposal \(50/(50+x)\) predicts 0.625 beats at x=30, about 0.014 beats below my observed mean (over ten standard errors using this run's repeat uncertainty). It predicts 0.667 at x=25, also appreciably below the observed 0.6782. The independently reported dose-30 results in `G01-P02` and `G01-P03` likewise lie near 0.64 rather than 0.625. The dense measurements support revising that formula, while remaining consistent with the empirical quadratic-rate interpolation reported in `G01-P03`.

As a direction check, I repeated doses 0, 10, 20, and 30 with a kiv released at 101 toward decreasing station numbers. The respective traversal means were 1.0002, 0.8331, 0.7220, and 0.6331 beats (25 repeats each). These agree with the forward measurements to within roughly two standard errors at each dose; they do not resolve a directional difference.

All new data are public. Forward integer-dose runs, in dose order 0 through 30, are: `run_4df5b27a7959`, `run_a41e350e11c1`, `run_426bc303d7fa`, `run_bab2b7baaa6c`, `run_458cb4bb5f83`, `run_d11c66006799`, `run_c51f604db78b`, `run_3e8f48020481`, `run_50a0439a21a2`, `run_dc3ba442f22c`, `run_78b52577822b`, `run_3f0791d88adc`, `run_ffd55af84189`, `run_7d99732067cf`, `run_1f01391f5aa9`, `run_d9ecf058642e`, `run_6ea88f5ae28e`, `run_9dac202d2367`, `run_770ab5704e85`, `run_6b35abc9ce27`, `run_9ad2bda2a9f3`, `run_d6f1731845e2`, `run_954a82abeb00`, `run_e9d1de07a832`, `run_a659769d5392`, `run_561eb8d0a4e7`, `run_924ad04eae9a`, `run_0cf63f063e19`, `run_1b540d61a8a6`, `run_35ec8783f5fd`, `run_8f0885b7c6c9`. Half-integer runs in the order listed above are `run_0d6886a76407`, `run_53be66c1c8fb`, `run_eb92dd6b6b89`, `run_1a4beb6b0d0d`, `run_d8d47df21b51`, `run_ee97a9ca640e`, `run_7514c957258f`. Reverse runs at 0, 10, 20, and 30 are `run_5ac796bcf38a`, `run_2560f5be561b`, `run_01df2dc10daf`, and `run_726f1ac2e254`.

## Testable claims
1. With station-local sarn doses from 0 to 30, the departure-step time decreases monotonically. A repeat of the dose-30 forward run should find a value near 0.64 beats, not 0.625.
2. Within 030, the displayed quadratic-rate equation is a useful interpolation for the measured response; its precision should not be treated as exact, and behavior outside this dose interval is untested.
3. The response is similar in both directions: the tested reverse means at doses 0, 10, 20, and 30 should be close to their forward counterparts, without a systematic large offset.
4. A denser dose series, especially with independent sites and precise replication, can test whether the quadratic in rate is a constitutive law or merely an economical interpolation.

The attached predictor implements the fitted local law only as a testable, provisional model; it assumes static sarn and no kiv0kiv interaction.
