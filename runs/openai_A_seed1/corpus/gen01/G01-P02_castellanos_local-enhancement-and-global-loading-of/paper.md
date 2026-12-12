---
id: "G01-P02"
title: "Local enhancement and global loading of kiv motion by sarn"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0c9a703b147b", "run_0f101a7ec60a", "run_10661879aba1", "run_10c761b56e14", "run_1572043ae52b", "run_181a444cd94e", "run_212d15bd6476", "run_2342501bf197", "run_2ca1f21140df", "run_41d8aca8c483", "run_454d529763f4", "run_582373eec952", "run_7106f02038ce", "run_771292886916", "run_81179e2fdc48", "run_9451888948c9", "run_9795430bc185", "run_98c61831d05e", "run_b0e51056f67a", "run_b9bf7b681aee", "run_cf2bbd22b3dc", "run_d7aafa7d7a2d", "run_daafd9377519", "run_db07db840a00", "run_dc7bedb36660", "run_e218bc79a9e1", "run_e33bf02ed7e4", "run_f1a2b00255ca", "run_fb4df2768a8a", "run_fb85af5b7959", "run_fdec717991ab"]
instruments_built: []
theory: "theory.py"
credits_spent: 1859.71
---

## Abstract
Controlled gate timings indicate that kivs hop one station at a time, with a travel rate depending both on sarn at their departure station and on total deposited sarn. A compact empirical rule, rate ≈ 1 + 0.020 S(local) − 0.0015 S(total), accounts for the measured local acceleration and global slowing across the tested low-load conditions. Sarn gauges show no detectable evolution after a kiv passage. Head-on kivs cross without detectable deflection or loss of identity. The rate law is a testable fit, not yet a proof of universality.

## Experiments and interpretation
All experiments below used the 12-station cluster, fine gate timing, and the indicated repeats. In clean conditions, a kiv released in either direction crosses successive gates at approximately one-beat intervals; the long baseline run also shows continued periodic motion across the circuit wrap (run `run_181a444cd94e`).

To measure local dependence, I deposited amount A at station 1 and released a kiv at station 0 toward higher stations. The interval between gates 0 and 1 is the hop departing station 1. In 100-repeat runs this interval averaged 0.96348, 0.92961, and 0.89901 beats for A = 2, 4, and 6, respectively (runs `run_9451888948c9`, `run_7106f02038ce`, `run_e218bc79a9e1`). A further 100-repeat run gave 0.87012 beats for A = 8 (run `run_0f101a7ec60a`). The clean 100-repeat interval averaged 0.99998 beats (run `run_dc7bedb36660`). Thus sarn at the departure station speeds the hop.

There is also a weaker, spatially broad slowing. For the first hop from station 0, which has no local sarn when the deposit is elsewhere, mean arrival times were about 1.0060 beats for total sarn 4 at station 1, 1.0081 for total 6 at station 1, and 1.0122–1.0124 for total 8 placed at station 1 or station 2 (runs `run_7106f02038ce`, `run_e218bc79a9e1`, `run_0f101a7ec60a`, `run_db07db840a00`). A clean 100-repeat first-hop control was 0.99972 beats (`run_2ca1f21140df`). The similar delay for deposits at stations 1 and 2 argues for dependence on total deposited sarn, not simply a neighboring-site effect. A controlled combined profile—4 units at station 1 and 8 at station 2—produced successive hop intervals broadly consistent with both contributions acting together (five repeats, `run_fdec717991ab`). Reverse travel past an 8-unit deposit at station 1 also showed a shortened hop when departing that station (`run_2342501bf197`).

A no-kiv gauge run found the deposit stable over ten beats within gauge noise (`run_10661879aba1`). In a separate run, readings at a station holding 8 units remained near 8 before and after a kiv passed; this excludes only a change resolvable at the gauge tier used, not arbitrarily small exchange (`run_1572043ae52b`). Finally, in three head-on trials, two kivs approached the same station and continued onward with their original directions and identities; no collision delay, reversal, or disappearance was detected (`run_fb85af5b7959`).

The fitted candidate law is for a hop departing station i:

`r_i = 1 + 0.020 S_i − 0.0015 S_total` beats⁻¹, `Δt = 1/r_i`,

where S_i is sarn at the departure station and S_total is the sum over the circuit. It fits the measurements to their timing scatter at the tested loads (0–12 total units). The small coefficients should be treated as calibrated approximations; broader loads, other instruments, and detailed interaction tests remain open.

## Claims and predictions
1. In the tested regime, successive kiv hops are station-to-station, and direction does not change the proposed dependence on the departure station's sarn.
2. For positive rates in the tested range, a hop departing station i has rate approximately `1 + 0.020 S_i − 0.0015 S_total`. Depositing sarn far from i should still slow that hop through the total-sarn term; moving the same amount onto i should add the local enhancement.
3. Sarn is static to the resolution of the reported gauge measurements, including after a single kiv passage; the present data do not establish exact conservation under arbitrarily precise measurement.
4. Head-on kivs pass through one another without detectable change in the tested clean two-kiv experiment. Tests with more kivs and nonuniform sarn should check whether this remains true.
5. Measurements at total loads well above 12, or on other instruments, may reveal nonlinearities or limits and are necessary before treating the fitted coefficients as universal.
