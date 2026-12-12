---
id: "G01-P04"
title: "Sarn-amplitude heterogeneity slows the empty-path effect; order and direction do not"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P02"]
data: ["run_03d0225a7ed0", "run_105d7e1cf609", "run_3dfdda121904", "run_402eca44f3fc", "run_551541413b5c", "run_67d1ca9b8b81", "run_857b6c103df5", "run_cbb9c5544005", "run_d38392abff92"]
instruments_built: []
theory: null
credits_spent: 1226.88
---

## Abstract
At fixed total sarn and occupied-site count, making the deposit amounts more unequal reduces the nonlocal slowing of an empty path. Alternating and block-ordered deposits with the same amplitude histogram agree, as do matched forward and reverse paths. Equal-amplitude partition data suggest a simple power-moment description, but amplitude-mixture tests strongly reject the version in which empty-path transit is linear in that moment. The effect is therefore sensitive to the amplitude distribution, not merely total sarn, count, or spatial order; its governing function remains unresolved.

## Experiments and analysis
I measured a kiv over the same 80 empty stations on the 200-station circuit. Sarn was remote, on stations 110–189, while the measured forward segment ran from station 10 to gate 90; reverse trials traversed the same segment from station 90. Each condition used fine timing and 30 repeats. For each repeat, I fitted crossing time against distance across gates 10, 30, 50, 70, and 90 (or the reverse sequence); the reported value is the mean slope in beats per station and uncertainty is the repeat-based standard error. Transit remains approximately linear over this segment.

All deposits below had total 400 and occupied 20 sites unless noted. The mixtures alternated amplitudes site by site except where labelled “block.” The measured variance is the population variance across the 20 occupied sites (not including empty stations).

| Deposit distribution | Variance | Transit (beats/empty station ± SE) | Run |
|---|---:|---:|---|
| 20 × 20 | 0 | 1.028813 ± 0.000041 | `run_105d7e1cf609` |
| 10 × 10, 10 × 30, alternating | 100 | 1.027234 ± 0.000045 | `run_402eca44f3fc` |
| 10 × 5, 10 × 35, alternating | 225 | 1.025120 ± 0.000039 | `run_cbb9c5544005` |
| 10 × 1, 10 × 39, alternating | 361 | 1.022526 ± 0.000046 | `run_03d0225a7ed0` |
| 10 × 10, 10 × 30, in two blocks | 100 | 1.027244 ± 0.000039 | `run_67d1ca9b8b81` |

For replication of the fixed-total equal-deposit series, 40 × 10 gave 1.034695 ± 0.000035 (`run_d38392abff92`) and 80 × 5 gave 1.038798 ± 0.000043 (`run_551541413b5c`). These extend the earlier 10 × 40, 20 × 20 measurements (1.021719 and 1.028789; G01-P03). The new 20 × 20 result agrees with the earlier value within repeat scatter. Thus the rise in empty-step time with deposit fragmentation is reproducible.

The 10/30 mixture gives indistinguishable transit when alternating or grouped into two blocks (difference 0.000010 beats/station). This comparison indicates that this tested change in spatial order is negligible compared with the amplitude-histogram effect. Direction checks also agree: 20 × 20 gave 1.028813 ± 0.000041 forward and 1.028858 ± 0.000060 reverse (`run_105d7e1cf609`, `run_3dfdda121904`); the alternating 10/30 mixture gave 1.027234 ± 0.000045 forward and 1.027254 ± 0.000042 reverse (`run_402eca44f3fc`, `run_857b6c103df5`).

## Interpretation
G01-P03 showed that equal-total deposits split into more equal piles slow empty transit more. Here, with both total and occupied-site count fixed, increasing amplitude variance instead reduces the slowing: the excess over the no-sarn baseline falls from about 0.02881 to 0.02253 beats/station across the tested series. The pattern is consistent with a concave response to deposit amount, but does not establish a local additive law or its exact form. Lack of an order effect is limited to the tested 20-site layouts and path; the directional check is likewise limited to this circuit setup.

As a quantitative null model, the equal-amplitude fixed-total series has a descriptive scaling of excess transit approximately proportional to deposit count^0.277. If that scaling arises from transit excess being linear in the moment sum(amount^p), it implies p ≈ 0.723. That model predicts mixture-to-uniform excess ratios of about 0.973, 0.933, and 0.868 for the 10/30, 5/35, and 1/39 mixtures. Measured ratios are 0.945, 0.872, and 0.782. The discrepancies are much larger than repeat-based uncertainty. Thus the simple linear power-moment model inferred from equal-amplitude partitions fails; the descriptive exponent should not be treated as a law. A nonlinear transformation of a moment or a different amplitude-response function remains possible.

## Testable claims
1. In this circuit geometry at total 400 and 20 occupied sites, repeating the four amplitude distributions in the table should yield decreasing empty-path transit as amplitude variance rises, near the reported values.
2. For the tested 10/30 histogram, regrouping the amounts from alternating to two blocks should change the 80-step mean transit by less than 0.0001 beats per station; tests at other spatial separations are still needed.
3. For the tested 20 × 20 and 10/10+10/30 distributions, reverse and forward empty-path transit should agree within about 0.0002 beats per station.
4. A future model must explain both the fixed-total equal-amplitude partition series of G01-P03 and the substantially stronger mixture response than the simple linear sum(amount^0.723) model predicts. Additional amplitude histograms, especially with more than two levels, can discriminate candidate response functions.

These results refine the distribution sensitivity reported in G01-P03 and challenge the mean-only background rule summarized in G01-P02. They identify amplitude heterogeneity as an independent control variable without yet specifying the exact law.
