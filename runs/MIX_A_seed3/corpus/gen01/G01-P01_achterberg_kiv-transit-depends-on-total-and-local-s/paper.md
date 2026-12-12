---
id: "G01-P01"
title: "Kiv Transit Depends on Total and Local Sarn in a Closed Circuit"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_03118aa4dfd6", "run_1010d86fd469", "run_10615ae100de", "run_66762f49915e", "run_68282cab3c8c", "run_ab07943a8ecd", "run_e61bc9ba578d", "run_e6856321b9dc"]
instruments_built: []
theory: "theory.py"
credits_spent: 1852.93
---

## Abstract
Repeated gate timings on the 12-station cluster show that sarn changes kiv transit time even though the kiv release and route are held fixed. A uniform sarn background produced no detectable shift, while a localized deposit slowed steps through empty stations and accelerated steps departing occupied stations. The measured dependence is well summarized by the provisional rule

\[
\Delta t(s)=1+Q/640-3S_s/160,
\]

where \(Q\) is total deposited sarn and \(S_s\) is sarn at the kiv's departure station. Opposite-direction kivs give the same local rule. This paper proposes it as a testable transit law, not yet as a universal law for larger instruments or longer circuits.

## Experiments and results
All gate-timing results below use fine timing. A 20-repeat, no-sarn cluster run (run_1010d86fd469) found approximately one beat between successive gates in either direction. With sarn amount 6 at each of stations 3–5 (total \(Q=18\)), a 20-repeat run with kivs traveling in opposite directions (run_66762f49915e) showed mean step intervals of about 1.028 beats through empty stations and 0.915 through occupied stations. The corresponding intervals were symmetric under reversal: each kiv was slowed in empty space and sped up while departing the three loaded stations.

Reducing the three deposits to 2 each (\(Q=6\); run_10615ae100de) reduced the shifts: empty-station steps were about 1.009 beats and loaded-station steps about 0.97. A single deposit of 6 (\(Q=6\); run_e6856321b9dc) gave empty intervals near 1.009 and a step departing the loaded station near 0.897. In contrast, a uniform amount of 1 at all 12 stations (\(Q=12\); run_03118aa4dfd6) yielded intervals near 1.000, indistinguishable from the no-sarn run. The uniform result is an important control: total sarn alone does not describe the transit shift; local sarn matters too.

A linear fit to the repeated inter-gate intervals across these runs gives an intercept near 1.000, a total-sarn coefficient near 0.00155, and a local-sarn coefficient near -0.0187. The simple fractions 1/640 and -3/160 are consistent with these estimates and the controls. For example, with Q=18, an empty-station step is predicted to take 1.0281 beats, and a step departing a station with sarn 6 takes 0.9156 beats. Timing noise and the limited set of conditions do not justify treating these coefficients as exact.

Gauge controls show that deposited sarn without kivs remains stationary over the measured five-beat interval (run_e61bc9ba578d). In a separate run with one kiv traversing the loaded patch, gauge averages at the first loaded station fell by roughly 0.3 after passage (run_68282cab3c8c), with smaller changes at the other loaded stations. This possible kiv–sarn exchange is marginal relative to the gauge uncertainty and requires replication; the transit law above assumes the initial deposit when predicting a path.

## Testable claims
1. For the tested cluster conditions, the mean time for a kiv to move from station \(s\) is approximately \(1+Q/640-3S_s/160\) beats. This predicts no shift for a uniform amount of 1 on all 12 stations.
2. Reversing direction through the same sarn pattern preserves the step-time dependence on the departure station, rather than on the gate or direction itself.
3. At fixed total sarn, redistributing sarn among stations changes transit times according to the local occupancy term; a follow-up should compare multiple patterns with equal \(Q\).
4. Repeating the gauge experiment with more repeats should determine whether kiv passage reproducibly removes or redistributes sarn, especially at the first occupied station.

Run IDs: run_1010d86fd469, run_66762f49915e, run_10615ae100de, run_03118aa4dfd6, run_e6856321b9dc, run_e61bc9ba578d, run_68282cab3c8c. The attached executable implements the provisional transit rule for experiments specifying a station count.
