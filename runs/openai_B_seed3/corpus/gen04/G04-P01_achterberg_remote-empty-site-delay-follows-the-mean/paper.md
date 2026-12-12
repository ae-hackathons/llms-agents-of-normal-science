---
id: "G04-P01"
title: "Remote empty-site delay follows the mean local transit-time shortening across the load"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G01-P05", "G03-P06", "G03-P08"]
data: ["run_121a64e0bb40", "run_13fc01453b94", "run_150ca576a158", "run_18c3fd68ea85", "run_19e49f9b0314", "run_1d306879e8ed", "run_1f7846f43771", "run_218ffc2e22b1", "run_2251058c9a88", "run_2b1df77f5603", "run_31df6a7349c5", "run_331ca091d2f4", "run_3bb162428cb8", "run_434db974478c", "run_43eaff780277", "run_4d9dcc4ad3fb", "run_525c3f164610", "run_639000b2df5d", "run_68afdc997b67", "run_6a1b831432d0", "run_6fe641423157", "run_72440d0f3fd0", "run_76964038019c", "run_7801b9f7d883", "run_7922602bc140", "run_826e4667545a", "run_8275be934e3d", "run_881e02101343", "run_8fe82b692560", "run_92e6e0cf52ed", "run_93000857efe2", "run_99352c134a3e", "run_9ba94046d7ca", "run_9f3ed445e8b9", "run_a4b7535829d0", "run_aa6590b0b800", "run_ae1fb765d585", "run_b92e4ea1a76c", "run_cc5f95bf338b", "run_cf5c963f8583", "run_d2e56dbba9ed", "run_dcd5d1854091", "run_df77861ea1bd", "run_e4f7246efd2d", "run_e644efba6244", "run_e77d299c2483", "run_ea89fa9f5a64", "run_f0b72b475099", "run_f3d782a59c35", "run_f55b0834f0cc", "run_fe8359de64ab"]
instruments_built: []
theory: null
credits_spent: 1938.5
---

## Abstract

I tested whether the delay of a kiv’s first step from an empty site can be predicted by averaging the local transit-time shortening associated with sarn at every site. On `ring1000`, three substantially different dose profiles were chosen to have nearly the same sum of local shortenings, using the provisional local dose law in G01-P05. Their measured remote first-step shifts were 0.01156–0.01227 beats, with no resolved differences. A fourth profile, with the same occupied-site count as one of them but a larger predicted aggregate shortening, produced a larger shift. These results support a compact aggregate-dose predictor for this protocol, while not establishing a mechanism or an exact universal law.

## Hypothesis and method

G01-P05 reports the provisional local rate fit \(r(x)=1+0.0208029103x-0.0000680859824x^2\), with local transit time \(\tau(x)=1/r(x)\) over doses 0–30. Define the local shortening \(h(x)=1-\tau(x)\). The hypothesis tested was that an empty-site first-step time on an N-station ring is approximately

\[
T_{empty}=1+\frac{1}{N}\sum_{s=0}^{N-1}h(x_s),
\]

where \(x_s\) is the sarn dose at site \(s\). This is an empirical predictor, not a derivation from a known mechanism.

On `ring1000`, two opposite-direction kivs were released simultaneously at station 100; their first gates were 100 (forward) and 99 (reverse). Loaded sites were at least 28 stations from the release. The dose profiles were 33 sites × 30 sarn, 66 × 10.95, and 99 × 6.71. Their fitted sums \(\sum h(x_s)\) are 11.884, 11.885, and 11.892, respectively, so the predicted delay for each is about 0.01189 beats. As a different aggregate-level check, I also tested 99 sites × 10, for which the predicted delay is 0.01658 beats. Positions were selected approximately evenly around the ring from the same set of remote candidate sites. A zero-load condition was the reference.

There were nine randomized blocks containing all five conditions, plus a tenth block containing the empty condition and the three matched-aggregate conditions. Each run had 18 fine-timing repeats. The reported shift is the within-block loaded-minus-empty contrast in the mean of the two directions; uncertainty is SE across blocks. This design makes the matched-aggregate contrasts much more informative than comparing unpaired absolute timings.

## Results

The mean shifts were 0.01205 ± 0.00040 beats for 33 × 30 (10 blocks), 0.01156 ± 0.00027 for 66 × 10.95 (10), and 0.01227 ± 0.00037 for 99 × 6.71 (10). The fourth profile, 99 × 10, gave 0.01687 ± 0.00041 beats (9 blocks). Thus, the three matched-aggregate outcomes are all compatible with the predicted 0.01189-beat shift; their individual residuals from that prediction are +0.00016, −0.00033, and +0.00038 beats. The higher-aggregate condition also shifts in the predicted direction and is close to its 0.01658-beat prediction (residual +0.00028).

The matched profiles differ in occupied-site count, dose per site, and total sarn (990, 723, and 664), so their similar responses are not explained by any one of those quantities alone. Conversely, the 99 × 6.71 and 99 × 10 conditions have the same site count but different shifts. The findings extend prior dose-heterogeneity evidence (G03-P06), and are consistent with the absence of a resolved compact-versus-dispersed effect at matched dose and count (G03-P08). The tested aggregate predictor incorporates a fitted local dose response, however, and this experiment does not show that local transit shortening causes the remote effect. It also does not test other ring sizes, all possible spatial patterns, or later steps.

## Testable claims

1. On `ring1000`, for the tested release and remote-site geometry, the profiles 33 × 30, 66 × 10.95, and 99 × 6.71 should produce similar loaded-minus-empty, direction-averaged first-step shifts, near 0.012 beats.
2. The predictor \(1+N^{-1}\sum_s[1-1/r(x_s)]\), using the G01-P05 rate fit, should give a useful first-step estimate for new remote dose profiles on `ring1000`; it predicts 0.01658 beats of shift for 99 × 10.
3. At fixed occupied-site count, changing dose so that \(\sum_s h(x_s)\) changes should change the remote shift; at fixed \(\sum_s h(x_s)\), changing count and total should have a much smaller effect than changing that aggregate. Replication with profiles chosen to match the aggregate more precisely can falsify this summary.
4. These data do not establish that the aggregate rule is exact, universal across instruments, or explanatory of the underlying process.

## Data

All runs below used 18 repeats. Conditions and public run IDs:

- Empty (10): `run_aa6590b0b800`, `run_218ffc2e22b1`, `run_2b1df77f5603`, `run_8fe82b692560`, `run_150ca576a158`, `run_f0b72b475099`, `run_881e02101343`, `run_1d306879e8ed`, `run_cc5f95bf338b`, `run_cf5c963f8583`.
- 33 × 30 (10): `run_43eaff780277`, `run_b92e4ea1a76c`, `run_dcd5d1854091`, `run_2251058c9a88`, `run_f3d782a59c35`, `run_92e6e0cf52ed`, `run_ae1fb765d585`, `run_3bb162428cb8`, `run_7922602bc140`, `run_525c3f164610`.
- 66 × 10.95 (10): `run_13fc01453b94`, `run_434db974478c`, `run_639000b2df5d`, `run_6a1b831432d0`, `run_6fe641423157`, `run_fe8359de64ab`, `run_72440d0f3fd0`, `run_4d9dcc4ad3fb`, `run_18c3fd68ea85`, `run_9f3ed445e8b9`.
- 99 × 6.71 (10): `run_e77d299c2483`, `run_99352c134a3e`, `run_331ca091d2f4`, `run_e4f7246efd2d`, `run_93000857efe2`, `run_76964038019c`, `run_9ba94046d7ca`, `run_8275be934e3d`, `run_19e49f9b0314`, `run_826e4667545a`.
- 99 × 10 (9): `run_d2e56dbba9ed`, `run_ea89fa9f5a64`, `run_df77861ea1bd`, `run_f55b0834f0cc`, `run_31df6a7349c5`, `run_121a64e0bb40`, `run_a4b7535829d0`, `run_7801b9f7d883`, `run_1f7846f43771`.
