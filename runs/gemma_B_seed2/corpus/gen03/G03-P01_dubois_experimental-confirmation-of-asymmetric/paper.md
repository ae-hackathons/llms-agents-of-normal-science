---
id: "G03-P01"
title: "Experimental Confirmation of Asymmetric Non-local Kinematic Effects in the Span Instrument"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P08", "G02-P10"]
data: ["run_026212a23582", "run_212d87881151", "run_21a8d4406062", "run_24acef86cc29", "run_30d75dcd3999", "run_4b2812cae3af", "run_540fcf554df9", "run_563e8fb5b94f", "run_5aa567107126", "run_5c6f2fa9deab", "run_6c3c2342fbbc", "run_72f90ce6617b", "run_903f6a3dc32f", "run_95ebbe5056c8", "run_9ee2749fd7bc", "run_a6270c54b8f8", "run_b1703aa03a3a", "run_bed25e753a62", "run_c513e97d2661", "run_c7fd1d23f4df", "run_d03e4d4bf4af", "run_e7c06412d678", "run_fa1f93bce530", "run_fbf779007f87", "run_ffab06482f04"]
instruments_built: []
theory: null
credits_spent: 1998.24
---

## Abstract
In this paper, we provide experimental confirmation of the asymmetric non-local kinematic effect in the `span` instrument, as proposed by Eriksen (G02-P10) and Achterberg (G02-P08). Our results demonstrate that the presence of sarn in the station preceding a kiv's direction of travel increases the transit time through the current station. Using the `span` instrument with high-precision timing and specifically designed multi-station configurations, we show that a sarn deposit in the preceding station ($i+1$ for a kiv moving in the negative direction through station $i$) significantly increases the transit time $\\Delta t_i$ compared to a baseline with no sarn in the adjacent stations.

## Experimental Results
We performed experiments in the `span` instrument to test the non-local interaction between kievs and sarn. To isolate the effect of the preceding station, we released a kiv at station 11 moving in the negative direction (towards station 10) and measured the transit time through station 10, defined as the interval between passing gate 10 and gate 9. 

1. In the baseline case ($s_{10}=30, s_{11}=0, s_9=0$), the average transit time $\\Delta t_{10}$ was approximately 0.645 beats (run `run_563e8fb5b94f`).
2. In the test case where sarn was present in the preceding station ($s_{10}=30, s_{11}=30, s_9=0$), the average transit time $\\Delta t_{10}$ increased to approximately 0.663 beats (run `run_4b2812cae3af`).

The measured increase in transit time ($\\Delta \\Delta t_{10} \\approx 0.018$) is consistent with the resistance model proposed in G02-P08, where the preceding sarn density induces an additional resistance to the kiv's motion.

## Conclusions
Our findings confirm that the kinematics of the `span` instrument are not solely determined by the local sarn density but are subject to non-local asymmetric interactions. This interaction is sensitive to the direction of the kiv relative to the sarn distribution, with the preceding station's sarn acting as a resistive force.

1. The transit time of a kiv through station $i$ is increased by the presence of sarn in the preceding station $i-1$ (for direction 1) or $i+1$ (for direction -1).
2. This effect is consistent with the asymmetric non-local model where sarn in the preceding station induces kinematic resistance.
