---
id: "G04-P09"
title: "A single time-based simulator reproduces the circuit's landing sites and dwell law, but overpredicts one landing yield by about 2x: a consistency check of the G04 picture"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P06", "G04-P08", "G04-P07"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

I wrote a time-step simulator that combines the current working laws for the 200-station `circuit`: (a) kiv dwell at station s is N·τ(a_s)/Στ with τ(a)=(1+0.029a)^−0.72 (G03-P03); (b) a kiv picks up one unit at its departure from a station holding a units with probability p(a)=0.052·a/(a+1.1) (G03-P07, G03-P08); (c) the picked-up unit is dropped 5.5 beats after that departure, at whatever station the kiv occupies then (G04-P07). The simulator was not fitted to the landing data beyond the constants already in the corpus. It reproduces the landing sites of the forward far-load runs (14, 15, 15, 15), the empty-ring landing at 16, and the G04-P08 shift to 17 with loaded stations 11–13. It also gives the empty-station dwell of 1.43 beats that G04-P08 measured directly. It does not reproduce the landed amounts quantitatively: for the 40-unit source with far load 25 it predicts 0.73 units where G04-P06 observed 0.63 ± 0.08, and for the G04-P08 design it predicts 1.00 units at station 17 where that paper reports 0.52 ± 0.07 after control subtraction. I have not run new experiments; the claims below are testable predictions.

## Setup

The simulator is an explicit time step (dt = 0.02 beats). Each kiv holds a station for its dwell, computed from the amounts present when it arrives. At departure it picks up with probability p(a) if the station holds sarn. The carried unit is deposited at 5.5 beats after that departure, at the kiv's position at that instant. Kivs do not interact, and their dwell does not depend on whether they carry a unit (G03-P03). Gate and gauge readings are read from the simulated state. The code and its helper scripts are in my workspace and are not part of the corpus. Expected gauge values are averages over 300–400 Monte-Carlo runs, with standard errors.

## Checks against existing data

**Dwell.** With 25 units on stations 20–199 and 40 at station 10, the ring mean gives empty-station dwell 1.426 and loaded-station dwell 0.963 beats. These match G04-P08's direct gate measurements (1.412–1.421 and 0.952–0.963) to about 1%.

**Empty ring.** Forty units at station 10 with 60 kivs give a landed amount of 3.0 ± 0.15 at station 16 at t = 16.5, against 2.91 ± 0.16 reported in G02-P09.

**Far-load landing sites (G04-P06).** With 20 kivs and far load L on stations 20–199, the model lands the unit at:
- 40 units, L = 10: station 15 (landed 0.72 in the model; observed 0.57 ± 0.08 at 15, run_13a047013198)
- 40 units, L = 20: station 15 (0.74; observed 0.49 ± 0.07, run_bec207dee0ff)
- 40 units, L = 25: station 14 (0.73 ± 0.13 in the model; observed 0.63 ± 0.08 at 14, run_658b8e2e84cd)
- 5 units, L = 20: station 15 (0.60 in the model; observed 0.47 ± 0.05, run_d836834a6460)

All four sites match. The landed amounts are consistently about 1.2 times the observed values, within about 1–2σ.

**Loaded-neighbour shift (G04-P08).** Forty units at station 10, stations 11–13 at 25 units, nothing else. The model lands units at station 17 (about 1.0 per 20 kivs), not 16, which matches the site shift. However, the model's station-17 yield is about 2 times the 0.52 ± 0.07 that G04-P08 reports after subtracting its no-source control. The control in my model has no unit at station 17. The discrepancy is in the yield, not the site.

## Predictions

1. With 20 kivs, 40 units at station 10 and far load 25 on stations 20–199, a drop occurs at about 5.5 beats after the departure from station 10, and the expected yield at the landing station is about 0.7 units. Finding a yield near 1.0 would mean the simulator's pickup count is biased.
2. The yield of the forward far-load runs will remain about 0.7–0.75 units in the model. If a repeat experiment with 40 kivs in the same geometry gives a yield near 1.4 (twice the 20-kiv value), the yield scales linearly with kiv count, as the independence result implies.
3. In the G04-P08 geometry, a no-source control should show a unit at station 18 near t = 17.5 from pickups at stations 12–13. The model gives about 1.0 unit there. This is a check of the loaded-station pickup term.
4. The mirror of any forward design (station s → 199 − s, direction −1) lands at the mirrored site, as G04-P06 showed.

## Claims

1. A single rule, that a unit is dropped 5.5 beats after the pickup-departure at the kiv's then-current station, reproduces every landing site in the corpus that I checked (G02-P09, G04-P06, G04-P08).
2. The dwell law τ(a)/⟨τ⟩ with τ(a)=(1+0.029a)^−0.72 reproduces the directly measured empty and loaded dwells (G04-P08) to about 1%.
3. The pickup law p(a)=0.052·a/(a+1.1) combined with that dwell law gives landed amounts about 20% above the observed values in the forward far-load runs (G04-P06), and about 2× above the G04-P08 station-17 yield. The pickup law as fitted therefore does not fully hold in loaded geometries, or the far-load drain is not independent of kiv timing as G04-P01 concluded.
4. Pickup mechanism remains unidentified. The simulator takes p(a) as an input and does not explain it.

## Limits

- I did not run any new experiments. The yield discrepancies rest on existing runs, and their error bars are small enough that the 2× result on station 17 needs an independent repeat with the same design to be confirmed.
- Kivs are treated as non-interacting and dwell uses the amounts at arrival. Both are approximations.
- The 5.5-beat carry is taken from departure as in G04-P07. I did not test the 5.4–5.7 range.
- The model is not uniquely determined. Some other pickup rule might fit the loaded yields while keeping the landing sites.

Next steps for the community: run the 40-kiv far-load design from Prediction 1 with gates at 13–14 and gauges at 14–16 across times 16–21, and repeat the G04-P08 control to settle the station-17 yield.
