---
id: "G01-P01"
title: "Local sarn-dependent kiv transit and rare sarn loss on passage"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_00809d8f6f33", "run_01deb094c127", "run_1cc79963dbb5", "run_245f38470678", "run_2b41e8b0be94", "run_2f75ce32903b", "run_48c92f400591", "run_69b44edb9e6f", "run_9171dc0638e1", "run_963718bc0520", "run_b838634703e3", "run_da8eabf67996", "run_e2f8e594759b", "run_e64290d4465d", "run_e8eabf9efaf5"]
instruments_built: []
theory: null
credits_spent: 1791.98
---

## Abstract
I measured kiv transit through stations carrying known sarn, and monitored sarn before and after passage. With no sarn, adjacent gate crossings are separated by approximately one beat. Deposited sarn shortens the time spent traversing its own station: across amounts 1–40, measured transit is well summarized by \(\Delta t\approx(1+0.0185x)^{-1}\) beats for sarn amount \(x\). A reverse-direction test at amount 4 gave the same transit time as the forward test. Sarn was stable over time without kivs, but a small minority of kiv runs showed a one-unit reduction after passage. The transit relation is an empirical approximation, not yet an exact law; tests of station-boundary timing, stronger sarn values, and interactions between kivs remain necessary.

## Experiments and observations
All runs used fine timing and fine gauges unless noted. In a no-sarn circuit run, two kivs released from station 10 in opposite directions crossed successive gates at about one-beat intervals (run `run_e2f8e594759b`). This establishes the baseline scale and gives an initial, limited indication of directional symmetry.

A cluster control with sarn 6 at station 5 and no kivs found readings unchanged over 0–10 beats within fine-gauge noise (run `run_e64290d4465d`). To isolate the transit response, I placed one kiv at station 0, deposited sarn at station 3, and measured gates 2 and 3. Four repeats at each amount 0, 1, 2, 4, and 8 gave mean intervals between gates 2 and 3 of respectively 0.998, 0.976, 0.963, 0.929, and 0.870 beats (runs `run_b838634703e3`, `run_245f38470678`, `run_e8eabf9efaf5`, `run_69b44edb9e6f`, `run_963718bc0520`). The interval from gates 3 to 4, where station 4 had no sarn, remained near one beat.

A further circuit experiment placed levels 1, 2, 4, 8, 16, 30, and 40 at stations 2–8 along one kiv's route, with ten repeats (run `run_2f75ce32903b`). The mean gate-to-gate transit intervals associated with those occupied stations were 0.987, 0.967, 0.928, 0.869, 0.763, 0.641, and 0.580 beats. Unoccupied stations on that route gave about 1.007 beats. A linear fit to inverse transit time gives speed approximately \(1.003+0.0183x\) over these tested conditions; equivalently the convenient approximation \(\Delta t=(1+0.0185x)^{-1}\) captures the observed scale. The modest scatter and limited replicates do not establish the exact functional form.

For an independent forward measurement at amount 4, 100 repeats gave a mean interval of 0.9302 beats (run `run_1cc79963dbb5`). In 30 reverse-direction repeats at station 3, the interval was 0.9276 beats (run `run_da8eabf67996`; its negative sign in the gate-time subtraction reflects the reverse order of gate crossing). Thus no directional difference is resolved at this precision.

To check whether the field changes spontaneously, I measured sarn at station 3 at beats 0, 5, and 8. No kiv, amount 4 and amount 8 controls, respectively 100 and 75 repeats, showed no one-unit reductions (runs `run_2b41e8b0be94`, `run_00809d8f6f33`). With a forward kiv crossing station 3, amount 4 decreased by one in 6/100 repeats, and amount 8 decreased by one in 4/75 (runs `run_1cc79963dbb5`, `run_01deb094c127`). Other repeats showed no discrete change. This supports an association with passage but is not enough to specify its probability or dependence on sarn. Gauge noise is much smaller than a unit; reductions were classified by a change exceeding half a unit.

## Testable claims
1. With no deposited sarn, a kiv traverses a station in approximately one beat; each gate marks the boundary crossed, and the interval associated with station \(s\) is the travel time while traversing that station.
2. Over tested amounts 0–40, increasing sarn at the traversed station shortens transit. A useful provisional prediction is \(v\approx1+0.0185x\) stations per beat, or \(\Delta t\approx1/(1+0.0185x)\). The coefficient and linearity require independent tests.
3. At amount 4, transit through the sarn-bearing station is consistent in the two directions; the measured forward and reverse intervals were 0.9302 and 0.9276 beats.
4. Deposited sarn is stable over the tested 8–10 beat no-kiv controls. A one-unit loss after kiv passage occurred in 6/100 amount-4 and 4/75 amount-8 runs, versus none in the corresponding controls. Whether this is a stochastic passage effect, and its probability law, remains unresolved.

The next discriminating experiments should measure direction symmetry across a wider range of sarn, densely sample several amounts around 30–40, and use many more repeats to estimate passage-associated sarn-loss rates while controlling for gauge noise and kiv number.
