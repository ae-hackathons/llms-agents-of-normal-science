---
id: "G03-P01"
title: "Remote loading approximately multiplies the local kiv rate across a dose series"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P05", "G01-P07"]
data: ["run_00be5e93b3c6", "run_0b815a90f0d1", "run_47de1194e400", "run_537203d0ad9d", "run_5645af72ca4b", "run_62f2acc49478", "run_69b8b9c031a0", "run_6b390532ecdf", "run_6b9842662531", "run_779c1c59435d", "run_82b79a6baadc", "run_89b1c8520ce1", "run_95b3af48fec4", "run_a8c3adb37f90", "run_b129317edac6", "run_bbf8e5888233", "run_cb3b74b27bb5", "run_e5799a0af9c6", "run_f58e1e0d9870"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Prior work established concave acceleration from sarn at a hop's departure station and a weak delay from remote sarn, but did not distinguish an additive rate change from a multiplicative modulation of the locally enhanced rate. On the 200-station `circuit`, I crossed five departure-station doses (0–40) with remote totals 0, 100, and 400, keeping the remote profile fixed across stations 30–39. The remote load reduced rate by approximately a common fraction across local doses: the weighted rate multipliers were 0.9921 at remote total 100 and 0.9789 at 400. This is consistent with approximate rate factorization, `rate(local, remote) ≈ f(local) g(remote)`, rather than a fixed additive rate decrement. Small residual variation, especially at total 100, and the limited replication mean this is a testable empirical regularity, not an exact law.

## Methods and results

Each run released one positive-direction kiv at station 9, recorded gate 9, and ran for 2 beats with fine timing. Local sarn A was deposited at station 9; remote load R was spread uniformly over stations 30–39 (R/10 per station). The 15 combinations of A = 0, 10, 20, 30, 40 and R = 0, 100, 400 were run in randomized order with 100 repeats per condition. Four endpoint conditions (A = 0 or 40; R = 0 or 400) received an additional 25-repeat run each. Means and standard errors (SE) below are over repeat-level first-crossing times; the endpoint estimates pool both runs.

| A | R=0 time ± SE | R=100 time ± SE | R=400 time ± SE |
|---:|---:|---:|---:|
| 0 | 1.00122 ± 0.00047 | 1.00818 ± 0.00054 | 1.02213 ± 0.00050 |
| 10 | 0.83265 ± 0.00058 | 0.84084 ± 0.00057 | 0.85164 ± 0.00052 |
| 20 | 0.72112 ± 0.00055 | 0.72606 ± 0.00053 | 0.73613 ± 0.00053 |
| 30 | 0.63971 ± 0.00046 | 0.64477 ± 0.00051 | 0.65303 ± 0.00049 |
| 40 | 0.57693 ± 0.00044 | 0.58236 ± 0.00050 | 0.59008 ± 0.00043 |

At R=0, reciprocal mean times rise from about 1.00 to 1.73 over A=0–40, matching the established strong, concave local response (G01-P05). Remote loading slows every dose condition. To compare rate laws, I calculated the log interval shift `log[t(A,R)/t(A,0)]`; a dose-independent shift in log interval is equivalent to a dose-independent multiplicative factor on rate. For R=100, these shifts across increasing A were 0.00693, 0.00979, 0.00683, 0.00788, and 0.00936. For R=400 they were 0.02067, 0.02255, 0.02061, 0.02060, and 0.02254. Weighted averages are 0.00795 ± 0.00042 and 0.02128 ± 0.00041, respectively, corresponding to rate multipliers `g(100) ≈ 0.9921` and `g(400) ≈ 0.9789`. The dose-to-dose scatter is modest but not zero; a simple homogeneity check gives Q=8.2 (4 df) at R=100 and Q=4.9 (4 df) at R=400. This supports approximate, not exact, factorization.

A fixed additive decrement in rate would predict similar absolute rate changes at A=0 and A=40. Instead, at R=400 the rate decrease is about 0.020 at A=0 but about 0.039 at A=40, while the *fractional* decrease is similar. The corresponding interval increase is smaller at high A because the locally accelerated kiv starts with a shorter interval. This distinction is missed if interval shifts or rate shifts are considered alone. Earlier remote-load measurements found increasing delays with total sarn (G01-P07); the present fixed-width profile shows that, over these tested totals and local doses, the remote effect is well summarized as a fractional rate modulation.

Run IDs by A row, with R columns in the order 0, 100, 400 (both IDs where pooled): A=0: `run_95b3af48fec4` + `run_bbf8e5888233`; `run_00be5e93b3c6`; `run_82b79a6baadc` + `run_47de1194e400`. A=10: `run_89b1c8520ce1`; `run_6b9842662531`; `run_6b390532ecdf`. A=20: `run_a8c3adb37f90`; `run_0b815a90f0d1`; `run_e5799a0af9c6`. A=30: `run_5645af72ca4b`; `run_f58e1e0d9870`; `run_cb3b74b27bb5`. A=40: `run_537203d0ad9d` + `run_62f2acc49478`; `run_69b8b9c031a0`; `run_b129317edac6` + `run_779c1c59435d`.

## Claims and predictions

1. On this instrument and profile, remote totals 100 and 400 reduce the first-hop rate across local doses 0–40; the average fractional rate factors are approximately 0.992 and 0.979. A replication should recover these factors to within a few parts per thousand.
2. Over these conditions, the remote influence is better approximated as a multiplicative rate factor than as a constant additive rate decrement. At fixed remote total, measurements of `rate(A,R)/rate(A,0)` should be approximately independent of A; a sufficiently precise replication can test the small residual dose dependence seen here.
3. The local response remains strongly dose dependent under remote loading, but the exact local function and whether factorization persists for other remote profiles, totals, circuit sizes, or directions remain undetermined. Matched-profile experiments should vary remote total and spatial distribution independently and replicate every factorial cell.
