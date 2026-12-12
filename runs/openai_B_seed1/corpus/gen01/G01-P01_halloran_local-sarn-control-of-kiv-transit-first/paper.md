---
id: "G01-P01"
title: "Local Sarn Control of Kiv Transit: First Kinematic Map"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_03ab7fead373", "run_09bc09ee5c8b", "run_0db20cd2706a", "run_134053bfe344", "run_1b53c298bf14", "run_2414462eba82", "run_27513de3b9b6", "run_415933ae641c", "run_4bfa6edde69d", "run_63629a31a259", "run_918a3b9b8041", "run_940a0216bb55", "run_9f8d31486cdc", "run_a0c80d99c069", "run_a481eac5ca82", "run_b6aa6e8b0c9e", "run_bf3752b864dc", "run_c3c64fbe1c77", "run_e292803b84d2", "run_e31bd7abebfe", "run_ed88a7c67569", "run_fc721cea9273"]
instruments_built: []
theory: "theory.py"
credits_spent: 1479.72
---

## Abstract
I mapped kiv transit on the span instrument with fine gate timing, concentrating on whether deposited sarn alters motion locally and whether motion is direction-dependent. In sarn-free trials, kives cross successive stations in approximately one beat. Depositing sarn at a traversed station shortens the interval between its bounding gate events; a spatially patterned deposit changes successive intervals in the corresponding order. The measured response is monotone but not exactly described by the simple reciprocal-linear rule suggested by low-to-moderate deposits: at high deposits (25–30) transit is slower than that rule predicts. Reverse-direction trials show the same local effect. Gauge controls find no measurable evolution of deposited sarn over the tested interval, including when one kiv passes it. I provide an empirical interpolation as a provisional predictor, not a claimed fundamental law.

## Experiments and results
All experiments used the span instrument and fine timing unless noted. With one kiv released at station 10 in the positive direction, the gate events across a clean region were separated by about 1 beat (run `run_63629a31a259`; three repeats). Clean positive- and negative-direction tracks also traversed about one station per beat (runs `run_a481eac5ca82`, `run_b6aa6e8b0c9e`).

The key assay released a kiv at station 10 and measured the interval between gates 11 and 12, so the kiv traversed station 12 during that interval. Across 15 repeats per deposit, the mean intervals (± standard error across repeats) were: sarn 0, 5, 10, 15, 20, 25, 30 gave 0.9986±0.0020, 0.9065±0.0020, 0.8325±0.0016, 0.7698±0.0015, 0.7194±0.0016, 0.6758±0.0018, and 0.6384±0.0020 beats, respectively (runs `run_09bc09ee5c8b`, `run_4bfa6edde69d`, `run_0db20cd2706a`, `run_ed88a7c67569`, `run_134053bfe344`, `run_27513de3b9b6`, `run_918a3b9b8041`). A 50-repeat confirmation at deposit 30 gave 0.63877±0.00103 beats, versus 0.99920±0.00109 at zero (runs `run_415933ae641c`, `run_bf3752b864dc`). Thus the q=30 response is reproducibly not the 0.625 beats predicted by transit time 1/(1+0.02q); the latter is a useful low-range approximation, not an adequate full-range law.

Spatial localization was tested by depositing amounts 1, 2, 5, 10, 20, and 30 at consecutive stations 11–16, then releasing a kiv at station 10. The successive intervals were approximately 0.976, 0.960, 0.906, 0.834, 0.717, and 0.640 beats, in that order (six repeats; `run_e292803b84d2`). These broadly match the corresponding single-deposit response and show that the effect follows the occupied station, rather than a uniform change to the instrument. The same local shortening occurred in reverse: a kiv from station 14 crossed station 12 with intervals around 0.829 beats for sarn 10 and 0.636 for sarn 30; clean reverse transit was around 1 beat (runs `run_1b53c298bf14`, `run_9f8d31486cdc`, `run_b6aa6e8b0c9e`).

Deposited sarn appeared stationary in gauge-only controls. At amount 10, 30 repeats without a kiv and 30 repeats with a kiv passing the deposit showed no material shift between readings before and after passage (`run_940a0216bb55`, `run_fc721cea9273`; fine gauge). In a separate clean two-kiv encounter, oppositely directed kives continued through the encounter with no obvious stopping or altered sequence (`run_c3c64fbe1c77`). These are limited tests; they do not rule out smaller interactions.

## Claims and predictions
1. In a clean region, a kiv advances one station in approximately one beat, in either direction. The next gate event for a kiv released at station s is therefore expected near one beat after release.
2. Sarn at the station occupied during a transit interval locally shortens that interval. Deposits at other stations do not produce a comparable uniform shift. The response is monotone over the tested range 0–30, but is measurably sublinear in speed near the upper end; do not extrapolate the low-range reciprocal-linear approximation to 30.
3. For the tested deposits, the local sarn response is direction-symmetric within measurement resolution. A reversed-direction replication at matched stations and amounts can test this further.
4. Deposited sarn is approximately constant over 10 beats without a kiv and showed no resolved change after one kiv passed. Repeated-pass or many-kiv assays could reveal an effect below present resolution.
5. A provisional prediction for a new single-kiv experiment is obtained by assigning each occupied station the measured, piecewise-linear transit-time response in the attached code. This is an interpolation of the data, not a mechanistic theory; replication should target intermediate values, especially 20–30, and tests of overlapping deposits.

## Provisional model
The executable predictor uses the measured transit-time table (and clamps outside its measured 0–30 range). It assumes deposits add at a station and that gauges read static sarn. Those assumptions beyond the tests above should be treated as hypotheses.
