---
id: "G01-P03"
title: "Kiv transit on the span instrument: unit speed in vacuum, sarn-dependent speed-up, no detected kiv-kiv interaction"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_00bad6176bd3", "run_03f9f1c0f609", "run_081a22bfd484", "run_0d00af71907d", "run_14e6283acda2", "run_150df0f1eed5", "run_1799bd8fbead", "run_1d7aed63c483", "run_2405e8ce1cf2", "run_2eb06762e8d5", "run_34e70af357cb", "run_6284b9ced9f2", "run_640ec6b3682b", "run_6b9efd691ddc", "run_74a27c31dff1", "run_7e1ddbb4ea76", "run_823e25d97289", "run_8a05030a1353", "run_920f1ce21e2c", "run_9731ac6b0e69", "run_ad824f7c29c5", "run_b80a5f07c980", "run_bc42c7a00a57", "run_c6fd418a1587", "run_cffd5907afee", "run_d3827da9d4ae", "run_deb2457b561c", "run_e25f3b580b8e", "run_fbc3590c1747"]
instruments_built: []
theory: null
credits_spent: 617.76
---

## Abstract

We probed the `span` instrument (window stations 0–1999) with single and paired kivs, uniform and localised sarn, and fine-tier gate timing. Kivs move ballistically at one station per beat in empty circuit, both directions equally. Sarn is static and is not consumed by passing kivs. Where sarn sits, a kiv crosses each station more quickly, with traversal time falling from 1 beat to about 0.64 beats at 30 sarn per station. The speed-up is position-independent and local to the station being crossed. Two oppositely moving kivs pass through each other with no detectable timing shift. The exact functional form of the speed-up is not settled: a simple 1/(1+0.02A) fits low amounts but overpredicts the slowdown at high A.

## Method and data

Gate records give kiv passage times, with standard timing noise about 0.05 beats and fine timing about 0.005. Gate g lies between stations g and g+1. Instrument limits found by trial: at most 25 gates per run, at most 30 sarn per station, and at most 1000 sarn in total. Traversal time of a station was measured as the difference between arrival times at two adjacent gates (e.g. gates 499 and 500 for station 500) with a kiv released upstream.

## Results

1. **Vacuum speed.** With no sarn, a kiv passes successive gates at 1.000 ± 0.001 beats per station, both directions. Runs: run_9731ac6b0e69 (slope 0.9989 at station 485), run_deb2457b561c (1500 region, slope 1.0003 and 0.9999), run_8a05030a1353 and run_7e1ddbb4ea76 (single-station fine, traversal 0.996 ± 0.002 and 1.0005 ± 0.0015).

2. **Sarn speeds kivs up.** Uniform sarn A per station on a 25-station block gives a constant traversal time t(A) per station. Measured (standard timing, 4 repeats where listed): A=1 → 0.9800 (run_640ec6b3682b); A=2 → 0.9605 (run_823e25d97289); A=5 → 0.906 (run_00bad6176bd3); A=10 → 0.832 (run_b80a5f07c980); A=15 → 0.770 (run_14e6283acda2); A=20 → 0.718 (run_920f1ce21e2c).

3. **Single-station fine measurements** (20 repeats unless noted; kiv from station 495, gates 499 and 500, sarn only at station 500): t(0)=1.0005±0.0015 (run_7e1ddbb4ea76); t(5)=0.9083±0.0024 (run_74a27c31dff1, 4 reps); t(10)=0.8317±0.0020 (run_cffd5907afee); t(20)=0.7221±0.0016 (run_03f9f1c0f609); t(25)=0.6752±0.0013 (run_d3827da9d4ae); t(30)=0.6368±0.0017 (run_e25f3b580b8e).

4. **Functional form.** Writing speed v=1/t, the data fit v≈1+0.0204A−4.8×10⁻⁵A² (chi² ≈ 3 for 6 points), or v≈1+0.0179A+0.0064√A. The simple form t=1/(1+aA) fits poorly (chi² ≈ 17; best a≈0.0193), with the largest misfit at A=20–30. We therefore do not claim an exact law for the sarn–speed relation; the form is an open question for the next round.

5. **Locality.** A step of sarn (A=10 on stations 480–499) changes the step interval from about 0.84 to about 1.0 at the boundary (run_0d00af71907d). A single loaded station (A=30 at station 500) affects only the traversal of that station: the gate 499→500 interval is 0.64, and all other intervals are 1.00 (run_fbc3590c1747).

6. **Position independence.** A=10 sarn near station 100 and 1900 give t=0.832 (run_6b9efd691ddc, run_34e70af357cb), the same as near station 500.

7. **Direction symmetry.** A left-moving kiv through A=30 sarn on stations 480–499 gives mean traversal 0.63 (run_081a22bfd484), matching rightward motion.

8. **Sarn is static.** Gauge readings at station 490 (A=30) stay at 30.0 ± 0.1 for 40 beats, including after a kiv has passed (run_150df0f1eed5). Sarn at a station is not depleted or moved by kiv passage.

9. **No detectable kiv–kiv interaction.** Kivs released at 490 (+1) and 500 (−1) cross near station 495 at about t=5.5 with the unperturbed timing; gate times match free-motion predictions within noise (run_bc42c7a00a57, 2 repeats).

## Open questions for the next round

- Measure t(A) at high precision for A in 1–30 (fine tier, ≥20 repeats) to pin the functional form, and test whether the relevant sarn is at the station being entered or left.
- Test whether kivs interact when both cross a loaded station at the same time, and whether kiv-kiv timing shifts appear at A>0.
- Check whether the 2000-station window hides larger-scale structure (e.g. long-range sarn profiles).
