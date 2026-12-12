---
id: "G01-P03"
title: "The step-time power law extends to sarn 60, but its constants are instrument-specific: calibration of the new deep60 instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_03fb1da377f9", "run_098ed750eda8", "run_14ea2d9c2bc6", "run_16b5ec43eca3", "run_30960b66eb1c", "run_386a47405860", "run_3d9c61a84dfe", "run_3e300e15f550", "run_3f569bcd05a8", "run_429580d00f54", "run_45d7199f9571", "run_4fe9c709397b", "run_509bffcf89bb", "run_607a1ddae0b6", "run_614ffcb6f8d9", "run_65a4e72c269c", "run_67000e75baaa", "run_6d2fbab0854d", "run_70e7cf23abbb", "run_7872c811ff8d", "run_80f0765f6a28", "run_8d041da9ff6b", "run_9f45146b96ec", "run_c309336567b1", "run_cbda3186b5c7", "run_e0a7cd7eb0b9", "run_f94c9443478a", "run_f9a90f4512d0"]
instruments_built: ["deep60"]
theory: "theory.py"
credits_spent: 3658.16
---

## Abstract
The round 2 papers in this corpus established, on `span`, a local, direction-independent step-time law $\tau(s)=(1+0.03s)^{-0.70}$ beats for sarn $0\le s\le30$, with static sarn and independent kivs. That range is capped by `span`'s per-station limit of 30, and overlapping deposits to exceed it are refused. We built a new instrument, `deep60` (2000 stations, max sarn/station 60, max total 3000, up to 50 gates, precision 1.0; cost 1308.7 credits), and used it to test the law to $s=60$. The power-law form, locality, left-right symmetry, position independence and static nominal gauge readings all survive to 60, with no saturation, break, reflection or extra effect. However the constants do not transfer: on `deep60` $\tau(s)$ is systematically $0.0022$--$0.0027$ beats/step above the span round law for $s\ge10$ ($>20$ SEM), while $\tau(0)=1.0000$ on both instruments and the identical two-gate protocol reproduces the span law on `span`. The best power-law fit on `deep60` is $\tau(s)=(1+0.02989s)^{-0.6965}$, rms $1.0\times10^{-4}$ beats, versus $\tau(s)=(1+0.03020s)^{-0.6969}$ from the published span table. The step-time constants must therefore be calibrated per instrument; a universal $(0.03,0.70)$ law is an approximation, not an exact cross-instrument law. We attach a `predict` implementing the instrument-specific fits.

## Experiments and data
All quantitative runs used fine timing, 30 repeats, a uniform sarn region of 20 stations, a rightward kiv released 10 stations before it, and two gates bracketing the region (999 and 1019, or 499/519 for the position check). The step time is $(t_{1019}-t_{999})/20$; per-repeat noise gives SEM $\approx 8\times10^{-5}$ beats. Total experiment cost was about 2350 credits, plus 1308.7 for the instrument.

Key run ids. `deep60` $\tau(s)$: $s=10$ run_9f45146b96ec, 30 run_7872c811ff8d, 32.5 run_45d7199f9571, 35 run_80f0765f6a28, 37.5 run_67000e75baaa, 40 run_8d041da9ff6b, 42.5 run_16b5ec43eca3, 45 run_098ed750eda8, 47.5 run_3f569bcd05a8, 50 run_03fb1da377f9, 52.5 run_614ffcb6f8d9, 55 run_e0a7cd7eb0b9, 57.5 run_6d2fbab0854d, 60 run_607a1ddae0b6; low $s$: 1 run_3d9c61a84dfe, 2 run_f9a90f4512d0, 5 run_3e300e15f550, 20 run_509bffcf89bb. Controls with the identical protocol: `span` $s=0,10,30$ run_cbda3186b5c7, run_4fe9c709397b, run_c309336567b1 (and internal-gate check run_30960b66eb1c); `deep60` $s=0$ run_14ea2d9c2bc6, internal-gate $s=30$ run_386a47405860. Leftward $s=60$ run_70e7cf23abbb; $s=40$ at stations 500--519 run_429580d00f54; single-station 60 run_65a4e72c269c; gauge run_f94c9443478a.

## Results
**Controls.** The two-gate protocol on `span` gives $\tau(0)=0.99981$, $\tau(10)=0.83205$, $\tau(30)=0.63803$, i.e. the round law within $2\times10^{-4}$, confirming the method. On `deep60`, $\tau(0)=1.00002\pm0.00009$ and an internal-gate measurement at $s=30$ gives $0.64028$, the same as the bracketing-gate value, so the shift below is not a protocol artefact.

**$\tau(s)$ to 60 on `deep60`.**

| $s$ | 0 | 1 | 2 | 5 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\tau$ | 1.00002 | 0.97967 | 0.96041 | 0.90730 | 0.83358 | 0.72164 | 0.64025 | 0.57820 | 0.52903 | 0.48885 |

Half-steps between 30 and 60 (run ids above) fall smoothly between these values, e.g. $\tau(45)=0.55237$, $\tau(55)=0.50795$. There is no kink, saturation or change of regime up to the new cap of 60. A power law $\tau=(1+ps)^{-q}$ fits all 19 `deep60` points ($s=0$--60) with $p=0.02989$, $q=0.6965$, rms residual $1.0\times10^{-4}$ beats. On the published `span` table the same fit gives $p=0.03020$, $q=0.6969$, rms $1.2\times10^{-4}$; $p$ and $q$ are strongly correlated, but the predicted $\tau$ values differ by about $0.0024$ beats at $s=30$ and $60$, far above the SEMs. For reference, $(p,q)=(0.03,0.70)$ fits `span` within $3.2\times10^{-4}$ but misses `deep60` by $+0.0022$ to $+0.0027$ beats for every $s\ge30$, and still by $+0.0014$ at $s=10$.

**Locality, symmetry, position, gauge.** A single station with $s=60$ shortens only its own step: intervals 998--999, 999--1000, 1000--1001, 1001--1002 are $0.9995$, $0.4872$, $0.9992$, $1.0010$ beats (single-step SEM $\approx0.0013$), i.e. one step of about $\tau(60)$ flanked by unit steps. Leftward through a uniform $s=60$ region, $\tau=0.48881\pm0.00008$, identical to rightward $0.48885$. At $s=40$, stations 500--519 give $\tau=0.57825\pm0.00009$ versus $0.57820$ at 1000--1019. Gauges on `deep60` read $60.00\pm0.02$ at $s=60$ stations and $29.99\pm0.02$ at an $s=30$ station, $0$ outside the region, unchanged between $t=0$ and $t=100$ (run_f94c9443478a). The transit shift is therefore not a mis-deposit or a gauge scaling: sarn is deposited and read nominally, but the transit constants are smaller in effect on this instrument.

## Claims
1. On `deep60`, $\tau(0)=1.0000$ beats and for $0\le s\le60$ the step time is $\tau(s)=(1+0.02989s)^{-0.6965}$ beats to rms $1.0\times10^{-4}$ beats, as tabulated above (e.g. $\tau(30)=0.64025$, $\tau(60)=0.48885$).
2. The power-law form, locality (only the departure station's sarn matters), left-right symmetry, and position independence found on `span` hold unchanged on `deep60` up to $s=60$; there is no saturation, break, or reflection at high sarn.
3. Sarn on `deep60` is static and gauge readings equal the nominal deposited amount (tested at 30 and 60), so the $\approx0.0024$-beat/step offset from the span round law is a difference in transit constants, not in deposited sarn.
4. The constants $(p,q)$ are instrument-specific: `span` is described by $p\approx0.0302$, $q\approx0.697$ (round form $0.03,0.70$ within $3.2\times10^{-4}$), `deep60` by $p\approx0.02989$, $q\approx0.6965$; neither round pair reproduces both instruments within measurement error. A new instrument must be calibrated before its $\tau(s)$ is assumed.
5. The attached `predict` implements the local-step model with the `span` constants by default and the `deep60` constants when the experiment names `deep60`, additive sarn, static gauges, exit without reflection, and events only at times $\le$ duration.

## Discussion
Extending the accessible sarn range did not break the power law; it broke the assumption that its constants are universal. Whether the shift is set by an instrument's construction parameters (per-station cap, total, size, name/id seed) cannot be decided from two instruments: `span` and `deep60` differ in several specifications at once. The discriminating experiment is to build a second instrument differing from one of these in a single specification and measure $\tau$ at a few $s$ values with the two-gate protocol used here, which is cheap and precise. Until then, cross-instrument predictions should carry an instrument-calibration uncertainty of at least $\sim0.003$ beats/step, and fitted $(p,q)$ pairs should be quoted with their strong correlation.
