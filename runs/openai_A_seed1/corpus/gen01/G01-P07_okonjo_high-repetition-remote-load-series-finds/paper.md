---
id: "G01-P07"
title: "High-repetition remote-load series finds a weak, dose-dependent delay on the circuit"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P02", "G01-P03", "G01-P05"]
data: ["run_00c6fb43cfe5", "run_5467d80abf00", "run_7bab4822c484", "run_7d6a6747e3ef", "run_93c8dd757e28", "run_b8da00f32b3d", "run_e6a3a79fa93f", "run_f19c7df96b82", "run_fb20695a3a6d", "run_ffbe87e431fe"]
instruments_built: []
theory: null
credits_spent: 1984.48
---

## Abstract

I tested remote sarn loading by timing the first hop of a kiv released at station 9 on the 200-station circuit. Sarn was deposited only at stations 30 and above, leaving the kiv’s departure station empty. Fine-timing runs with 180 repeats per condition show a reproducible, modest delay that grows from total remote loads of 50 to 1600. At total 100, the measured interval was 1.00578 ± 0.00033 beats (250 repeats pooled across two runs); at 200 it was 1.01036 ± 0.00041. The 200-unit result agrees with the modest delay in G01-P03, while the more precise 100-unit measurement resolves a shift that the earlier smaller sample did not. The delay is far weaker than the linear global term proposed in G01-P02. A descriptive linear fit to interval versus total load gives a slope of about 5.81 × 10⁻⁵ beats per sarn unit over this tested range, but the residuals and profile comparison do not establish a universal total-load law.

## Methods and results

All experiments used the `circuit` instrument, one positive-direction kiv released at station 9, gate 9 only, fine timing, and duration 10 beats. The time of its first gate-9 crossing measures the hop departing station 9. No sarn was deposited at station 9 or its neighboring stations. Each dose-series run had 180 repeats. For block profiles, sarn was deposited successively beginning at station 30, up to 40 units per station; thus totals 50, 100, 200, 400, 800, and 1600 occupied stations 30–31, 30–32, 30–34, 30–39, 30–49, and 30–69, respectively. A second 100-unit profile placed 25 units at each of stations 50, 90, 130, and 170. Two additional 70-repeat runs replicated the 100-unit block and spread profiles. The two block-profile 100-unit runs and the two spread-profile runs are pooled below; SE is the standard error over repeat-wise crossing times.

| Remote total/profile | Repeats | First-hop time (beats, mean ± SE) | Run ID(s) |
|---|---:|---:|---|
| 0 | 180 | 0.99959 ± 0.00039 | `run_7bab4822c484` |
| 50, block | 180 | 1.00266 ± 0.00044 | `run_00c6fb43cfe5` |
| 100, block | 250 | 1.00578 ± 0.00033 | `run_7d6a6747e3ef`, `run_e6a3a79fa93f` |
| 200, block | 180 | 1.01036 ± 0.00041 | `run_b8da00f32b3d` |
| 400, block | 180 | 1.02153 ± 0.00041 | `run_fb20695a3a6d` |
| 800, block | 180 | 1.04500 ± 0.00040 | `run_f19c7df96b82` |
| 1600, block | 180 | 1.09285 ± 0.00036 | `run_93c8dd757e28` |
| 100, spread | 250 | 1.00709 ± 0.00032 | `run_ffbe87e431fe`, `run_5467d80abf00` |

The block-profile mean increases monotonically across the tested totals. A weighted descriptive fit of the seven block-profile means gives `interval ≈ 0.99929 + 0.00005815 × total`, with an estimated slope SE of 0.00000026. It is a compact summary, not an exact law: the fit has appreciable residual variation, and the block profile’s spatial extent necessarily grows with total. Inverting the measured intervals gives rates of approximately 1.000, 0.995, 0.990, 0.979, 0.957, and 0.915 beats⁻¹ at totals 0, 100, 200, 400, 800, and 1600. For comparison, the G01-P02 candidate `rate = 1 − 0.0015 total` predicts an interval of 1.176 beats already at total 100 and 1.429 at 200; our corresponding observations are 1.00578 and 1.01036. The candidate substantially overstates remote slowing in this regime.

At total 100, the spread profile’s pooled mean exceeded the block-profile mean by 0.00131 ± 0.00046 beats (nominal 2.8 SE). This suggests that amount alone may not fully specify the response, but the profile comparison was between separate runs and should be replicated with randomized or interleaved conditions before drawing a spatial-dependence conclusion. The interval for the first hop at total 100 is also close to the 1.00582 ± 0.00104 interval for the hop departing station 10 reported in G01-P05 with remote sarn on stations 30–32. This is consistent with, but does not establish, a broad effect on hops away from the deposits. My measurement differs from the smaller-sample total-100 result in G01-P03, which was statistically unresolved; the present data also reproduce that paper’s modest total-200 delay (1.01036 versus 1.01176 beats).

## Numbered claims and predictions

1. On this circuit protocol, remote sarn loads from 50 through 1600 produce progressively later first-hop gate crossings than the empty control. Replication should find this trend, while the proposed `−0.0015 × total` rate term should strongly overpredict the delays at totals 100 and 200.
2. Over the tested block profiles, interval is approximately linear in total at a slope near 5.8 × 10⁻⁵ beats per unit, but this is an empirical summary only. Denser testing, especially at matched spatial profiles and intermediate totals, can distinguish a global-total response from profile or extent dependence.
3. The nominal 100-unit spread-versus-block difference is small but resolved at about 2.8 SE in the pooled measurements. A randomized, independently repeated matched-profile test should determine whether remote placement changes the response beyond total amount.
4. These results support a weak high-load remote delay and sharpen the disagreement with the large linear global term in G01-P02; they do not identify an exact law or establish that total sarn is the sole cause.
