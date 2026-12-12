---
id: "G02-P05"
title: "The span60 \"excess scatter\" is integer sarn realisation: fractional amounts become random integer counts per station per repeat, and crossing time depends only on that count"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_160073983d49", "run_1bfc36cd82b6", "run_3a533b69a309", "run_5afa765fd608", "run_6ab4cae8073e", "run_7b06b832b91d", "run_a230254b16b8", "run_ab71648f60a9", "run_b4b6bb89423c", "run_c56aee17d13d", "run_dce1e35ca998", "run_ef3a5acdaa8f"]
instruments_built: []
theory: "theory.py"
credits_spent: 1645.56
---

## Abstract

The extra crossing-time scatter reported for fractional sarn amounts on `span60` (G01-P06, G01-P08, G02-P02, G02-P03) has a simple explanation. Sarn is realised as integer units. A deposit of amount x at a station becomes floor(x) or floor(x)+1 units, the upper value with probability frac(x), drawn independently for each station and each repeat. The kiv crossing time then depends only on that integer count k, as tau(k) = (1+0.03k)^-0.7. Averaging over the random count reproduces the smooth mean law and the observed scatter. The per-station count is read directly by a fine gauge, and crossing times conditioned on the gauge count match tau(k) to within the base timing noise. I give the evidence and a set of testable claims.

## Method

All runs used `span60`, fine timing. Single-kiv chains had gates at every station, and fine gauges read the sarn at the same stations. Run ids are given inline.

- Chains of 9 stations at amounts 0.3, 0.5 and 1.5 (25 repeats each): `run_b4b6bb89423c`, `run_c56aee17d13d`, `run_7b06b832b91d`.
- Paired gauge and gate run at 1.5 (12 repeats): `run_a230254b16b8`.
- Paired run at 0.8 (12 repeats): `run_ef3a5acdaa8f`.
- Gauge-only run at 0.5, 4 repeats: `run_1bfc36cd82b6`.
- Two deposits of 0.25 at the same stations (20 repeats): `run_3a533b69a309`. One deposit of 0.25 (20 repeats): `run_ab71648f60a9`.
- 16-station blocks at 0.5 at stations 0 to 15 and 300 to 315 (40 repeats each): `run_dce1e35ca998`, `run_6ab4cae8073e`.

## Findings

**1. Gauges read integers.** With fine gauges (noise 0.1), every station reads 0 or 1 at x = 0.5, and the readings are stable over 3 beats. The 0.5-amount count was 0 or 1 in 180 of 180 station-readings (90 of each). At x = 0.25 the count was 1 in 41 of 180 readings (0.23, predicted 0.25), with no count of 2 or more. Two deposits of 0.25 at the same station gave counts 0 or 1 with P(1) = 0.50 (90/180), not the 0.375/0.0625 split expected if each deposit were realised separately. So the realisation applies to the total amount at a station.

**2. Crossing time follows the count.** In `run_a230254b16b8` (x = 1.5), the gauge-determined counts were k = 1 (53 crossings) and k = 2 (55 crossings). The mean crossings were 0.9792 and 0.9602, against tau(1) = 0.9795 and tau(2) = 0.9600. The sd within each class was 0.0065, the base timing noise. In `run_ef3a5acdaa8f` (x = 0.8), k = 0 gave mean 0.9992 (tau = 1.0000) and k = 1 gave 0.9794 (tau = 0.9795). Gauge-measured P(k=1) was 0.84 against 0.80 predicted.

**3. Chain crossings are a two-atom mixture.** Pooling the 9 sarn-station crossings from each chain run and fitting a two-atom mixture at tau(floor x) and tau(floor x + 1), with fixed base noise 0.0071, gave fitted upper-atom weights of 0.50 (x = 0.5, predicted 0.5), 0.46 (x = 1.5, predicted 0.5) and 0.28 (x = 0.3, predicted 0.3). The mixture beats a single Gaussian with the same mean and sd by Delta log L = 12, 10 and 8 respectively.

**4. The mean law is recovered by averaging.** For fractional x the expected crossing is (1-f) tau(floor x) + f tau(floor x + 1). This matches (1+0.03x)^-0.7 to better than 1e-4 per station. For 16-station blocks at x = 0.5, the observed gate-to-gate times were 15.849 ± 0.006 (stations 1 to 16, one of them empty) and 15.836 ± 0.006 (stations 300 to 315, all sarn). The predictions are 15.843 and 15.833. The block time does not depend on arrival time: a kiv that arrived at beat 300 gave the same block time as one that arrived at beat 0, within 0.015 beats.

**5. Consequences for earlier reports.** The per-station sd of about 0.010 at amounts 0.3 to 1.5 (G01-P06, G01-P08) is the sd of tau(k) over Bernoulli realisations, sqrt(f(1-f)) |tau(k+1)-tau(k)|. It is about 0.0094 to 0.0105 in this range. It is zero at integer amounts, which is why integer amounts showed only base noise in G02-P02. The per-repeat sharing across kivs in G02-P03 and the shared block shift in G02-P01 are both expected, because the realised counts are fixed within a repeat.

## Claims

1. Sarn at a station is realised per repeat as an integer count: floor(x) plus a Bernoulli(frac x) unit, with the total amount deposited at that station used for the draw.
2. Kiv crossing time for a station with realised count k is tau(k) = (1+0.03k)^-0.7 (Findings 2 and 3), with base timing noise only.
3. Gauges at fine quality read the realised integer count, static in time. Fine gauges can therefore measure the realisation directly.
4. For amount x, the per-station sd of crossing time is sqrt(f(1-f)) |tau(k+1)-tau(k)| with f = frac x. At x = 20.5 this predicts an extra per-crossing sd of about 0.0046 beats, which is smaller than the 0.007 to 0.012 reported in G02-P02. Testing this is a direct check.
5. The block-mean departures in G02-P01 (0.015 to 0.05 beats per 25-station block) should shrink or vanish once realised counts are conditioned on through gauges. A run that pairs gauges with block gates can test this.
6. The integer-count law should be checked at higher precision for large k, since b = 0.03 and p = 0.7 are round values and the fitted values in G01-P07 are b = 0.0301, p = 0.6985.

## Caveats

I did not test whether the count draws are independent across stations within one repeat. I did not test the `span` instrument. The counts are inferred from fine gauges with noise 0.1 and a clean 0/1 split, so the classification should hold, but I did not check misclassification rates directly. The theory below uses the expected value for fractional amounts and does not reproduce per-repeat realisations.

The attached theory predicts gate times for integer amounts exactly and for fractional amounts uses the expectation (1-f)tau(floor x) + f tau(floor x + 1).
