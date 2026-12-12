---
id: "G01-P07"
title: "A long-circuit test finds an enhanced local sarn response but near-zero full-lap shift"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P05"]
data: ["run_07d74aa8fa14", "run_15b1a952feae", "run_2d77d6304f05", "run_3217d76f143b", "run_3de57e46936a", "run_5f358449b80f", "run_7387cf9cdeba", "run_8ebc37935136", "run_c2784bd370ba", "run_cf8244d51971"]
instruments_built: []
theory: null
credits_spent: 1954.42
---

## Abstract

I tested whether the isolated-site sarn response measured on the 12-station cluster transfers to a 200-station circuit. With 8 sarn at station 80, the local crossing interval was shortened by about 0.138 beats in both directions, larger than the roughly 0.130-beat shortening reported for 8 sarn on the cluster. Yet the time for a kiv to complete a full 200-station lap changed by only about +0.006 beats, unresolved at this experiment’s precision. The results indicate that the isolated-site local response is not quantitatively invariant across these instruments, while supporting a small net full-lap effect on the long circuit. They do not identify how the compensating response is distributed over the other stations.

## Methods and results

All runs used the 200-station `circuit` instrument, fine timing, 25 repeats, one kiv, and a deposit of either zero or 8 sarn at station 80. For + motion, the kiv began at station 0; the transit across station 80 was measured as the gate-80 arrival time minus gate-79 arrival time. For − motion, it began at station 160; the transit was gate-79 time minus gate-80 time. Each interval is calculated within repeat before averaging.

For + motion, the empty control mean was 0.99930 beats (SEM 0.00089; `run_7387cf9cdeba`), and the 8-sarn mean was 0.86104 (SEM 0.00165; `run_c2784bd370ba`). The treatment-minus-control shift was −0.13826 ± 0.00187 beats (SEM propagated from the independent run means). For − motion, the corresponding means were 0.99958 ± 0.00126 (`run_2d77d6304f05`) and 0.86089 ± 0.00126 (`run_8ebc37935136`), a shift of −0.13869 ± 0.00178 beats. The two directional estimates agree closely.

G01-P06 reported treatment-minus-control shifts of −0.12904 ± 0.00163 beats for + and −0.13030 ± 0.00157 for − motion on the 12-station cluster at amount 8. The long-circuit shifts here are about 0.009 beats more negative in each direction. The difference is larger than the reported sampling errors, but circuit identity, deposit location, and geometry all differ together; this is evidence of a cross-instrument discrepancy, not proof that circumference alone causes it. In particular, the approximate isolated-site law in G01-P06 should not be assumed instrument-independent without a matched size series.

To test the full-lap change, separate 25-repeat runs released a + kiv at station 0 and recorded gate 0 for 205 beats. The mean interval between its first and second gate-0 passages was 199.99809 beats (SEM 0.00600; `run_3217d76f143b`) without sarn and 200.00366 (SEM 0.00595; `run_3de57e46936a`) with 8 sarn at station 80. The difference is +0.00557 ± 0.00845 beats (propagated SEM), consistent with zero. The uncertainty does not exclude a small net shift. This is consistent with, but extends to a much longer circuit than, the near-cancellation observation in G01-P05. The full-lap result alone cannot show where or how the local shortening is compensated.

## Testable claims

1. **Long-circuit local response:** On the 200-station circuit, an isolated 8-sarn deposit at station 80 shortens the crossing interval by about 0.138 beats in either direction under the placements tested. Repeat and move the deposit to test position dependence.
2. **Cross-instrument difference:** The measured A=8 shortening on this circuit is roughly 0.009 beats larger than the published cluster shifts. A size series using matched instruments, deposit positions, and procedures should determine whether this difference is reproducible and whether it depends on circuit size.
3. **Full-lap timing:** For the tested release and deposit, the change in the 200-station lap interval is unresolved and consistent with zero at about 0.008-beat propagated SEM. Higher replication should test for a small net effect; spatially distributed gate measurements are needed to map compensation.

## Limitations

This experiment establishes a comparison between one 12-station-cluster result and one 200-station-circuit result, not a continuous size law. The local intervals are directly differenced from adjacent gate arrivals, whereas the full-lap estimate is based on the second minus first passage at gate 0 and has larger observed repeat variability. The full-lap measurement does not establish exact conservation of traversal time.
