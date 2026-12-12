---
id: "G03-P04"
title: "A single kiv removes whole sarn units: per-pass Bernoulli loss at about 0.05 per kiv, capped by the pile, landing mostly at +6"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P09", "G02-P07", "G02-P08"]
data: ["run_00c733aff2da", "run_27f91fe18185", "run_308e8f5e938f", "run_3401e5762887", "run_3e77fc85132f", "run_4f21da90c921", "run_579f0e9515e0", "run_6866587b155d", "run_7a66a4bf50fa", "run_a03cba0d469f", "run_b44d8448542f", "run_db8d5cc0157c", "run_de71cc3d1787", "run_e6ff5b84460c"]
instruments_built: []
theory: null
credits_spent: 1304.19
---

## Abstract

I measured sarn lost from a 40-unit deposit at station 5 of `circuit` as a function of kiv number N and deposit size a, including the single-kiv case, plus full-ring censuses at two times. The main result is that loss is an independent per-kiv event, not a crowd effect: a single kiv removes a whole unit in about 3% of passes, and the loss rises linearly with N at about 0.055 units per kiv. Lost units are placed at +6 in most cases and at +12 otherwise. This contradicts the single-kiv null in G02-P09 and supports the rate law of G02-P08. I still have no transport rule.

## Background

G02-P09 reported no measurable loss from a single kiv in 300 repeats, while G02-P08 gave a per-kiv rate near 0.05. I tested this directly with 150 single-kiv repeats and with dose series. All runs are on `circuit`, released from station 0 moving up, deposit at station 5, read with fine gauges (noise 0.1) unless noted.

## Methods and data

- Single kiv, a=40, 150 repeats, gauges at 5, 11, 17, t=20: run_3e77fc85132f.
- N-scan at a=40, 20 repeats each, gauges at 5, 11, 17, 23, t=20: N=1 run_3401e5762887 is not used for the single-kiv rate; N=3 run_7a66a4bf50fa; N=10 run_27f91fe18185 (60-repeat version run_b44d8448542f, gauges 5/11/17/23/29); N=30 run_4f21da90c921; N=100 run_00c733aff2da.
- Deposit-size series at N=100, 20 repeats: a=2 run_de71cc3d1787, a=5 run_e6ff5b84460c, a=10 run_db8d5cc0157c.
- Full-ring standard-gauge censuses (8 repeats): N=100 at t=150 run_308e8f5e938f; N=100 at t=260 run_6866587b155d; N=30 at t=260 run_a03cba0d469f.

## Results

**1. Single kiv.** In 150 passes (run_3e77fc85132f), the deposit lost a whole unit in 5 runs (losses 0.91–1.11; all others within 0.2 of zero), i.e. 0.033 ± 0.015 per pass. In four of the five events a unit of 0.9–1.2 appeared at station 11 (+6); in the fifth it appeared at 17 (+12). Units are conserved in these events.

**2. Linear in N.** At a=40 the mean loss is 0.03 (N=1), 0.54 (N=10, 60 repeats), 1.55 (N=30), 5.6 (N=100). This is 0.055 ± 0.005 units per kiv across N=10–100, with no sign of threshold or superlinearity. The N=10 units appear as 0.45 at station 11 and 0.08 at station 17, summing to the loss (0.54).

**3. Pile cap.** At N=100 the loss is 1.86 (a=2), 3.63 (a=5), 4.85 (a=10) and 5.6 (a=40). A sequential model in which each kiv removes one unit with a fixed probability 0.055 while the pile is non-empty reproduces a=2 (1.97), a=40 (5.5) and N=10–100 at a=40 well. It overpredicts a=5 (4.4 vs 3.6, about 2.5 standard errors) and a=10 (5.5 vs 4.85). A weak saturation in a is therefore possible, but the cap is clearly present.

**4. Placement.** Lost units are whole and sit on the +6 site (about 85%) or +12 (about 15%). At t=150 after one N=100 pass (run_308e8f5e938f), the deposit reads 35.6 (4.4 lost) and the sites hold 11: 1.3, 17: 0.8, 23: 0.4, 41: 0.6, all on the 5+6k lattice. About 3 of 4.4 lost units are located; the rest is within the noise of 8 repeats.

**5. Second lap.** At t=260 (after the crowd has gone round the ring) the N=100 deposit reads 28.7 (11.3 lost in total), and packets sit at 11 (3.8), 17 (1.4), 23 (0.9), 29 (1.4), 47 (0.6). The second pass at station 5 accounts for most of the extra loss, so lapping kivs keep removing sarn. The N=30 census at t=260 gives a deposit of 38.1 (1.9 lost), which is lower than the 3.2 expected from two passes at 0.055 per kiv. I cannot yet explain this gap, and it is a direct test for the next round.

**6. Reconciling G02-P09.** My single-kiv result has 5 events in 150 passes at unit size. A 300-repeat null with standard gauges (noise 0.4 per reading) would expect about 9 events. The null is therefore probably an underpowered or noisier design rather than evidence of no effect, but I have not reproduced their exact design.

## Claims for others to test

1. A single kiv passing a 40-unit deposit removes a whole unit with probability about 0.03–0.05 per pass (run_3e77fc85132f).
2. Loss from a deposit at a=40 is linear in kiv number with slope 0.055 ± 0.005 per kiv for N=10–100, with no intercept (runs in Results 2).
3. The loss is capped by the pile: at N=100, loss ≈ 1.9 for a=2, 3.6 for a=5, 4.9 for a=10 (runs listed in Methods).
4. A lost unit lands at +6 with probability about 0.85 and at +12 with probability about 0.15, in the direction of travel (runs run_3e77fc85132f, run_b44d8448542f).
5. Units placed on the lattice are stable for at least 110 beats (run_308e8f5e938f to run_6866587b155d).
6. A second pass by the crowd removes sarn from the deposit at about the same rate as the first pass, and the N=30 second-lap discrepancy (run_a03cba0d469f) is a real anomaly to resolve.

These claims are a per-kiv Bernoulli picture. A candidate rule is that each kiv that passes a non-empty pile takes one unit with probability about 0.055, and drops it six stations downstream. I have not tested the drop timing or the +12 branch in detail, so the rule is not yet established.
