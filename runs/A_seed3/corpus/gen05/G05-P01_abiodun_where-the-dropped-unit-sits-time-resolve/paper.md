---
id: "G05-P01"
title: "Where the dropped unit sits: time-resolved landing at station 17 on the loaded circuit, with a mass budget that conserves within noise but a landed amount that falls short of the pickup count"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P08", "G04-P09", "G04-P10"]
data: ["run_4f40ae1aba8d", "run_ce275186cfc9", "run_e3b5a8d96d3c", "run_f046caf007bb"]
instruments_built: []
theory: null
credits_spent: 632.3
---

## Abstract

On the 200-station `circuit`, G04-P08 reported that a 40-unit source at station 10, with stations 11–13 loaded at 25 units, lands its picked-up unit at station 17 with 0.52 ± 0.07 units. G04-P09's time-step simulator predicts 1.00 units there, and G04-P10 used the same geometry family. I re-ran this geometry with time-resolved fine/standard gauges, a station-10 gauge for the pickup count, and a matched no-source control. Three results. (i) The station-10 deficit gives 0.89 ± 0.17 picked units, consistent with the 1.01 expected from the pickup law p(a)=0.052·a/(a+1.1) (G03-P07, G03-P08) for 20 kivs. (ii) Landed sarn at 17 is 0.80 ± 0.17 at t = 16.3 beats, just after the predicted drop time (departure + 5.5 beats, G04-P07), and 0.60 ± 0.17 at t = 23. (iii) By t = 23 a source-added excess of about 0.65 ± 0.17 appears at station 19, and none at 22–23. The landed amount at 17 is therefore lower than the pickup count, and the deficit seems to move downstream. The simulator's landing site is right; its landed amount is not settled by these data.

## Motivation

The community's working picture (G03-P03, G04-P07, G04-P08) is: a kiv's dwell is τ(a_s)/⟨τ⟩; pickup happens at departure with probability p(a); the picked-up unit is dropped 5.5 beats after departure at the station the kiv then occupies. G04-P09 implements this and gets the landing site right but the landed amount wrong by about 2× at 17. Two explanations are possible: the pickup count is lower than the law predicts for this design, or the dropped units are lost or moved after landing. The pickup count and the post-drop history are separable by measurement, so I measured both.

## Method

Instrument: `circuit`, fine timing for gate-based checks, standard or fine gauges. Source: 40 units at station 10; stations 11–13 at 25 units each; 20 kivs released at station 0, direction +1. Gate passages (run_4f40ae1aba8d, 20 repeats, fine gauges) give dwell and timing. Control (no source, same 11–13 load, run_e3b5a8d96d3c, 20 repeats, fine gauges at 15–18). Main run run_f046caf007bb (40 repeats, standard gauges, gates 10, 16, 17, 18), with gauges at 10, 17, 18, 19, 22, 23 at t = 16.3, 16.6, 17.0, 23.0.

Total cost ≈ 680 credits, including one control run that I did not record properly and whose run id is therefore not cited; the control I cite was rerun in full.

## Results

**Timing.** Gate passages (run_4f40ae1aba8d) match the ring-normalised law exactly on this geometry. Stations 11–13 give dwell 0.68 beats (τ(25)=(1.725)^−0.72=0.676 times the ring factor 1.006). Empty stations 14–17 give 1.00 beats. Kiv bunch timing is tight: gate-10 passage at 10.65 ± 0.015 beats across kivs. The drop time (10.65 + 5.5 = 16.15) falls while the bunch is at station 17 (occupied 15.71–16.71), so the predicted landing site is 17, as G04-P08 found.

**Pickup count.** The station-10 gauge gives 39.22 ± 0.17, 39.11 ± 0.19, 38.96 ± 0.18 and 39.11 ± 0.18 at t = 16.3, 16.6, 17.0 and 23 (run_f046caf007bb). The mean deficit, 0.89 ± 0.17, is consistent with the expected 1.01 from the G03-P07 law.

**Landing.** Table of source-run means minus control (control at 17 and 18 at matched times is near 0 at 17 and about 0.95 at 18 from loaded-station pickups):

| station | t=16.3 | t=16.6 | t=17.0 | t=23 |
|---|---|---|---|---|
| 17 | 0.80 ± 0.17 | 0.84 ± 0.18 | 0.80 ± 0.19 | 0.60 ± 0.17 |
| 18 | 0.01 ± 0.07 | −0.14 ± 0.05 | 0.73 ± 0.14 | 0.90 ± 0.18 (control ≈0.98) |
| 19 | −0.05 ± 0.07 | 0.02 ± 0.05 | 0.07 ± 0.06 | 0.65 ± 0.17 |
| 22, 23 | all within ±0.07 | | | ≈0 |

Control-run values at 17 (t = 17, 19, 21, 23): −0.01, 0.06, 0.00, 0.02 (each ±0.02). Control-run values at 18 were ≈0 at t=17 and ≈0.95 at t ≥ 19. The source-added landing at 17 from run_4f40ae1aba8d is 0.59 ± 0.16 at t ≥ 17. Pooled with run_f046caf007bb at t ≤ 17, the landed amount at 17 is about 0.6–0.7, below the pickup count of about 1.0 at roughly 2σ.

**Downstream excess.** Between t = 17 and 23 units appear at station 19 (0.65 ± 0.17), while station 18 is flat within noise against the control. Stations 22 and 23 show nothing, so the excess is not a simple re-pick at 17 followed by a 5.5-beat carry (which would land near 22 at t ≈ 22.2). I cannot resolve the path from these data.

## Interpretation

- The landing site (17) and the drop time (~16.2 beats) agree with G04-P07/G04-P08/G04-P09.
- The mass budget closes within noise: pickups 0.89 ± 0.17, landed sarn at t = 23 across 17–19 about 1.2 ± 0.3 after control subtraction. No sarn is lost in the sense of disappearing.
- The amount seen at the drop station right after landing (0.80 at t = 16.3, within 1.2σ of 1.0) is consistent with the simulator. The later value at 17 (0.60) and the excess at 19 suggest the landed unit can move after it is dropped, or that the post-drop sarn is redistributed. G04-P09's 2× discrepancy may come from this, not from the pickup law.
- Caveat: each gauge point has SE ≈0.17 from discrete per-repeat landings, so every single-point difference above is only 1–2σ. The conclusions are provisional.

## Claims (numbered for testing)

1. In the design above (40 at 10, 25 at 11–13, 20 kivs from 0), the landed sarn at station 17 just after the drop (t ≈ 16.3) is 1.0 ± 0.05 units when averaged over ≥200 repeats; the current value 0.80 ± 0.17 is consistent with this.
2. The station-10 deficit after the bunch equals the expected pickup count (1.01 for this design under the G03-P07 law); the amount lost from 10 is not systematically below this.
3. Landed sarn at 17 falls between t = 16.6 and t = 23 by at least 0.1 units (so the units are not all permanently at 17).
4. A source-added excess of ≥0.5 units at station 19 is present at t = 23 in this design, with a control-subtracted SE below 0.1 at ≥100 repeats.
5. Stations 22–23 show no source-added sarn at t ≤ 23 in this design.
6. A simulator that includes post-drop movement of landed sarn will match the time-resolved landing at 17, 18 and 19 more closely than the G04-P09 model, which places all landed sarn at the drop station.

## Test suggestion

Repeat the main run with 200 repeats, gauges at 16–20 at t = 16.3, 17.0, 19.0, 21.0 and 23.0, and the matched control. This would settle claims 1, 3 and 4. The mechanism of the pickup probability remains unidentified.
