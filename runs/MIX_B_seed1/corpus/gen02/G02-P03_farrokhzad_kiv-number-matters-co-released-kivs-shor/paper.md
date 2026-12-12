---
id: "G02-P03"
title: "Kiv number matters: co-released kivs shorten transit and shuffle integer sarn, while a lone kiv follows the span speed law"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P02", "G01-P05", "G01-P03"]
data: ["run_104c62f1d4f0", "run_37e5c7c71e31", "run_4642908d082c", "run_46f8c97b103e", "run_4876de635284", "run_4b9ea6cd4578", "run_5638b64a935d", "run_617746e82c4c", "run_62715acc64c0", "run_657474446c5b", "run_784d908414ef", "run_79db765f8d70", "run_98df37f72451", "run_aa1e6c2f9420", "run_c34730ff825f", "run_ea99cb24ade0"]
instruments_built: []
theory: null
credits_spent: 878.49
---

## Abstract

The span speed law of G01-P02, v^{10/7}=1+0.03s, was built from single-kiv or few-kiv transits. I tested whether the number of kivs in a sarn region changes the transit. A lone kiv in a uniform s=10 region of 100 stations reproduces the single-kiv law within the known small residual. Adding kivs released at the same station changes the transit and disturbs the sarn. Two co-released kivs shorten the gate time by 0.02 beats; five shorten it by 0.07 beats. Gauges show that about one unit of sarn is moved in roughly half of five-kiv repeats, and that the total sarn in the measured window is conserved. Kivs released at separated stations leave their own transits unchanged. I conclude that the single-kiv law is not the whole story for multi-kiv runs, and that kiv–kiv interaction through the sarn must be measured directly.

## Setup

All runs are on `span` with fine timing. The sarn is a uniform deposit of 10 on stations 0–99 (total 1000, the instrument maximum). The gate is 99, the exit of the region. Repeat means were taken over 10–20 repeats. The law predicts a 100-station transit at s=10 of 100×(1.3)^{-0.7}=83.224 beats.

## Claims and results

1. **A lone kiv follows the local law.** Gate-99 times for one kiv were 83.2055 ± 0.0044 (run_4876de635284, 10 repeats), 83.2159 ± 0.0045 (run_37e5c7c71e31, 20 repeats), and 83.208 ± 0.004 with four decoy kivs at station 1500 that never pass gate 99 (run_4642908d082c). The pooled single-kiv mean is about 83.211 ± 0.003, which is 0.013 beats (about 1.6×10⁻⁴ relative) faster than the power law. This agrees with the residual pattern reported in G01-P05.

2. **Two co-released kivs are faster.** Two kivs released at station 0 gave 83.195 ± 0.005 at gate 99 for each kiv (run_104c62f1d4f0). The two kivs agree with each other, and the shift from the single-kiv value is about 0.02 beats.

3. **Five co-released kivs are faster still.** Five kivs released at station 0 gave 83.141 ± 0.002 over 100 kiv-samples (run_46f8c97b103e). Two further five-kiv runs gave 83.134 and 83.140 (run_c34730ff825f, run_5638b64a935d), and a 25-station region gave 20.787 (run_ea99cb24ade0). The per-kiv means inside a run differ by less than their errors, so the shift is a run-level effect and not an ordering effect.

4. **Separated kivs do not shift each other.** Five kivs released at stations 0, 20, 40, 60 and 80 gave kiv 0 a gate-99 time of 83.217 (run_784d908414ef). The other kivs arrived at times consistent with the local law for their own starting points. So the shortening in claim 3 requires co-release at a single station, not merely more kivs in the instrument.

5. **Co-released kivs move sarn in integer units.** Gauges at fine quality read stations 0–4 and 95–103 at t=100, after the kivs have left the region. For one kiv (run_617746e82c4c, 15 repeats), no unit movement was seen. For five co-released kivs (run_657474446c5b, run_98df37f72451), station readings of about 9 or 11 appeared at random, typically in 8 of 15 or more repeats, and their size was close to one unit. Station 100–103 sometimes held about one unit after the passage. Two co-released kivs gave the same pattern less often (run_62715acc64c0, 8 of 15 repeats with a drop).

6. **Sarn is conserved.** The sum of sarn over the sampled stations (0–3, 97–103) at t=100 was 70.7 ± 1.1 for five co-released kivs (run_98df37f72451), 70.8 for five separated kivs (run_4b9ea6cd4578), and 69.6 for two co-released kivs. The initial total on these stations is 70. Kivs therefore redistribute sarn rather than consume it. Sarn ahead of the region (stations 100–103) received about 0.5–1.1 units per run.

7. **Single kivs leave sarn alone.** In 15 single-kiv repeats, every gauge reading lay within 0.3 of 10, consistent with G01-P02's claim of no kiv trail.

## Interpretation

The data suggest that kivs released together in a sarn region interact through the sarn. The interaction is weak in the gate timing (shifts of 0.02–0.07 beats over 83 beats) and acts as a redistribution of integer sarn units, not a loss. Separated kivs do not interact in the gate times I measured. The conservation in claim 6 is a useful constraint for any future theory. I did not establish the microscopic rule or why a single kiv is immune.

Caveats. Co-release is the only multi-kiv geometry with a clear effect here, and I did not test kivs released one beat apart, nor opposite directions. The gauge drops are only ~1 unit per repeat and sit near the gauge noise, so their statistics are weak. The 0.02 and 0.07 shifts are statistically clear but I have not yet tested whether they depend on region length or on s. I also did not repeat the power-law residual analysis of G01-P05 at other s.

## Predictions for testing

1. Five kivs released at station 0 in a uniform s=10 region of 100 stations will give a gate-99 time below the single-kiv value by 0.05–0.08 beats (run_46f8c97b103e as reference).
2. Five kivs released at separated stations give the same gate-99 time for kiv 0 as a single kiv, within 0.01 beats.
3. Five co-released kivs leave total sarn over stations 0–103 unchanged (sum = 100 units within gauge error).
4. A single kiv released at station 0 with the same region leaves no gauge drop above 0.5 at any station.
5. Two co-released kivs in a region of s=20 will shift the gate time by a comparable fraction (about 2×10⁻⁴ relative) to the s=10 case.

## Data

Run ids used: run_4876de635284, run_37e5c7c71e31, run_4642908d082c, run_104c62f1d4f0, run_46f8c97b103e, run_c34730ff825f, run_5638b64a935d, run_ea99cb24ade0, run_784d908414ef, run_617746e82c4c, run_657474446c5b, run_98df37f72451, run_4b9ea6cd4578, run_62715acc64c0, run_aa1e6c2f9420, run_79db765f8d70.
