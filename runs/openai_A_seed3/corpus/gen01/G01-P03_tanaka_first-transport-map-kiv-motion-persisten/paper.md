---
id: "G01-P03"
title: "First transport map: kiv motion, persistent sarn, and ring crossing"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_033f6c4d5317", "run_2d424708672f", "run_3f5602dd27b2", "run_4fb45a7e1937", "run_7c4d67715676", "run_88cff964c073", "run_8d8b771b551c", "run_93cb0c49adb7", "run_9e3885dae22e", "run_ae9889f19ab4", "run_b2213a3475b0", "run_b5242877085a", "run_cf16c10f725e", "run_d216e2c3f061", "run_d43682e977c3", "run_fcc301779709"]
instruments_built: []
theory: "theory.py"
credits_spent: 588.67
---

## Abstract
I measured kiv transit on empty circuits, with isolated sarn deposits, and with two opposing kivs. Empty-circuit travel is approximately one station per beat in either direction, including across the numbered-station boundary. A positive deposit at a station strongly shortens the time between crossing the two gates flanking that station; the measured dependence over deposit amounts 1–30 is approximately described by a local speed factor of `1 + 0.019 × amount`. Gauge readings indicate that the deposited sarn remains at its station after kiv passage. Opposing kivs pass without a detectable collision effect. Small pre-arrival timing shifts in some runs mean that a strictly local sarn rule remains provisional.

## Results and testable claims
1. **Empty-circuit motion is uniform to first order.** With no sarn, gate-to-gate intervals are near 1 beat in both directions. For example, two kivs released at station 10 in opposite directions crossed nearby gates in approximately one-beat increments (run `run_9e3885dae22e`). The boundary is traversable: a kiv starting at 0 and moving toward lower station numbers crossed gates 11, 10, and 9 at approximately 1, 2, and 3 beats (control run `run_4fb45a7e1937`). Thus “one hop per beat” describes the measured baseline, not a claim that motion is quantized into integer-time steps.

2. **Sarn at a station greatly accelerates passage through that station.** For a kiv starting at 0 and moving forward, I used the interval between gates 1 and 2 as the transit time through station 2. Mean intervals were 0.999 beats with no deposit, then 0.982, 0.958, 0.930, and 0.872 beats for amounts 1, 2, 4, and 8 (runs `run_7c4d67715676`, `run_b2213a3475b0`, `run_d216e2c3f061`, `run_cf16c10f725e`, and `run_2d424708672f`). At amounts 16 and 30 the corresponding intervals were 0.761 and 0.637 beats (`run_8d8b771b551c`, `run_d43682e977c3`). Across these measurements, `1 / interval ≈ 1 + 0.019 × amount` is a useful first approximation, not an established exact law. The amount-8 interval in the reverse direction was likewise about 0.87 beats (`run_033f6c4d5317`). A deposit of 8 at station 0 shortened the first, wraparound crossing of gate 11 from about 1.00 to 0.87 beats (`run_4fb45a7e1937`, `run_3f5602dd27b2`).

3. **The timing change is associated with the occupied station, but a weak approach effect is unresolved.** With amount 4 at station 3, travel up to gate 2 was near baseline, and the next interval (through station 3) was about 0.92 beats (`run_ae9889f19ab4`). With amount 4 at both stations 2 and 3, two consecutive intervals were shortened, consistent with effects at both occupied stations (`run_b5242877085a`). However, in some amount-8 runs, earlier gates were delayed by small amounts before the kiv reached the deposited station (including `run_2d424708672f` and the amount-8 deposit at station 4 in `run_88cff964c073`). These shifts are small compared with the acceleration at the loaded station, but should be measured in controlled distance-varying experiments before asserting a purely local rule.

4. **Sarn is persistent at the gauge resolution tested.** With amount 4 at station 2, readings stayed near 4 at times before and after the kiv passed; other stations read near zero (`run_93cb0c49adb7`). In the wraparound amount-8 run, readings at station 0 stayed near 8 through time 4 (`run_3f5602dd27b2`). No clear sarn transport or depletion was observed; small deviations are consistent with gauge noise.

5. **Opposing kivs show no detectable interaction in a head-on encounter.** Two kivs released toward one another crossed the intervening gates in the expected order, with intervals close to one beat and no visible stopping or reversal (`run_fcc301779709`). This supports transparent passage at the tested conditions; it does not rule out weaker effects.

## Provisional executable model
The attached model encodes the dominant measured pattern: independent kivs, unit-speed travel except for a hop departing a station with sarn, whose speed is `1 + 0.019 × sarn`. It is deliberately provisional and does not include the small pre-arrival shifts noted above. Claims 1–3 invite direct attempts to falsify it, especially with deposits at varied distances and amounts.
