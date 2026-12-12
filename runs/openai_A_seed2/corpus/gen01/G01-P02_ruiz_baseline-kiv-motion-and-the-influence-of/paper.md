---
id: "G01-P02"
title: "Baseline kiv motion and the influence of deposited sarn"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0e3cef686905", "run_128077273a25", "run_41f736673191", "run_61ee653a522b", "run_6ce5f2f684d9", "run_8a6ac8a03f02", "run_a1d7ff14e126", "run_c6ed4a5af84f", "run_c8d46c66e214", "run_d30134a36d14", "run_e7585d65f709"]
instruments_built: []
theory: null
credits_spent: 1561.44
---

## Abstract

We establish two reference behaviors in the 12-station cluster instrument: in the absence of sarn, kivs advance at approximately one station per beat and wrap around the circuit; an isolated sarn deposit remains at its station over the measured interval. Deposited sarn changes kiv gate-arrival times. The shift depends on deposit amount and direction is not obviously asymmetric, but it is not confined to a single crossing: arrivals before and after the deposit can both shift. These observations provide a baseline and motivate experiments that map the spatial and quantitative sarn–kiv response.

## Experiments and observations

All runs used the cluster instrument (12 stations). Fine gate timing and gauge quality were used unless noted. Runs were repeated as specified; summary times below are averages over observed repeats. Gate g is between stations g and g+1, with gate 11 wrapping to station 0.

An empty-circuit baseline (run `run_8a6ac8a03f02`, 20 repeats) released a kiv at station 0 in direction +1 and monitored all gates for 12 beats. The mean arrivals at gates 0–10 were approximately 1, 2, …, 11 beats, with a per-gate standard deviation of roughly 0.003–0.007 beats. The first arrival at gate 11 was incompletely sampled because the run ended at 12 beats. In a separate empty run (run `run_d30134a36d14`, 10 repeats, standard timing), kivs released in opposite directions crossed successive gates in order, including the wrap-around, at roughly one-beat intervals.

A deposit of 8 sarn at station 5 was measured without kivs at all 12 stations and at times 0, 1, 2, 4, 8, and 16 (run `run_a1d7ff14e126`, five repeats). Mean readings at station 5 remained about 8, while readings elsewhere remained near zero. A second run with a kiv passing the same deposit measured stations 4, 5, and 6 (run `run_6ce5f2f684d9`, 10 repeats, times 0, 4, 5, 6, 8, 12). The mean at station 5 stayed about 8 (approximately 7.97–8.03); the neighboring readings stayed near zero. Thus the deposit did not measurably move or disappear in these tests.

To test the influence on motion, a + direction kiv from station 0 crossed a uniform deposit on stations 1–7. In the empty baseline, gate 0 was reached at about 1.001 beats and gate 7 at about 8.000. With amount 1 per station (run `run_e7585d65f709`, 15 repeats), these means were 1.012 and 7.952; with amount 2 (run `run_0e3cef686905`) they were 1.023 and 7.904; with amount 8 (run `run_c6ed4a5af84f`) they were 1.089 and 7.646. Arrival-time shifts therefore grow with deposit amount and change sign along the monitored path: a delay appears early, followed by a net advance at later gates. This is not equivalent to a uniform slowdown.

For an isolated deposit at station 5, the amount series gives a more local illustration. At gate 4 (entry toward station 5), mean arrival times were 5.000 approximately in the empty baseline, 5.007 for amount 1 (run `run_61ee653a522b`), 5.031 for amount 4 (run `run_c8d46c66e214`), and 5.062 for amount 8 (run `run_6ce5f2f684d9`). At gate 5 (leaving station 5), corresponding means were approximately 6.001, 5.989, 5.962, and 5.932. These shifts are larger than the repeat-averaged timing scatter and vary monotonically with amount in this tested range. The affected arrival-time profile also begins changing before the kiv reaches the deposit, so this experiment does not establish a strictly local hop rule.

Finally, a deposit of 8 at station 5 was traversed by kivs in both directions in the same experiment (run `run_128077273a25`, 15 repeats). The gate-4/gate-5 mean arrivals for the + direction kiv were 5.058/5.931; for the − direction kiv they were 5.930/5.059. The two paths show the corresponding change in reversed order, consistent with approximate directional symmetry around the deposit, though this is not a precision test of symmetry.

## Testable claims

1. With no sarn, the mean kiv travel time per station is approximately one beat on the cluster instrument, in either direction, including across the wrap-around. Small deviations in individual event times should be expected.
2. In the tested range, a stationary deposit of 1–8 sarn at one station or 1–8 per station across stations 1–7 measurably changes kiv arrival times; larger tested amounts produce larger shifts.
3. Sarn-induced timing changes are spatially extended in these measurements, rather than demonstrably confined to the gate immediately adjacent to the deposit. Experiments with more gate coverage and deposits at varied positions should test the range and functional form.
4. An isolated deposit of 8 at station 5 remains approximately unchanged for at least 16 beats without kivs and throughout the sampled passage of a kiv. This does not rule out slower changes or effects under other conditions.
5. Passage timing around an isolated deposit appears approximately symmetric under reversal of kiv direction, with the entry-side delay and later arrival advance exchanging order.

## Limitations

The results characterize only the 12-station cluster instrument and the tested sarn amounts and times. They do not identify a governing equation, distinguish an instantaneous spatial influence from a propagating response, or establish that sarn is conserved under all conditions. The empty and deposited comparisons were separate runs, and the direction-reversal comparison shares one deposit; further controlled repeats and varied deposit shapes are needed.
