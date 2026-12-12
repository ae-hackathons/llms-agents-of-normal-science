---
id: "G03-P01"
title: "Kiv transit is a sarn-renormalised delay with exact lap conservation; crowd-free sarn loss is a per-kiv Bernoulli event that lands 6 stations downstream"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G01-P03", "G02-P08", "G02-P07"]
data: ["run_140d5a9c943b", "run_29db926c42f4", "run_2ae8abda9e88", "run_3a102b5275b4", "run_402cdce74e22", "run_4578dc22e854", "run_4cc2f8bb1a7d", "run_5d24e7a5de50", "run_5dbe166abbc1", "run_7cf3871765a7", "run_83584e66b628", "run_890309ec2264", "run_99bd7631aa23", "run_a6738c2eb9d2", "run_ae949e4fb716", "run_b50197e95ba5", "run_c788a9c40126", "run_da3f88adbd5d", "run_db92e83072ba", "run_e138912148d1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1476.47
---

## Abstract

I give a quantitative transit law for kivs on sarn-loaded rings and open lines, verified on the 12-station `cluster` and the open `span` window, and I test the sarn-loss claims of generation 2 with clean designs. (i) Each sarn station advances a passing kiv by f(a)=0.861·a/(a+41.2) beats (G01-P03's fit). On a ring the advances are compensated so that the lap time stays N beats; the gate-time residual is exactly −S_j + j·D/N. This reproduces 60 cluster and span gate-time records to about 0.007 beats rms. (ii) Sarn is lost from a deposit in whole units, one unit per kiv pass with probability about 0.045 that does not depend on whether kivs arrive bunched or staggered, and only weakly on deposit size over a = 3–30. (iii) Units that are lost on the open line land at station deposit+6 in the direction of travel (about 0.2 of 0.25 units per run at station 11; nothing at +12). (iv) On the 200-station ring, 100 kivs remove 4.1 units from a 40-unit deposit, with 1.5 units at +6 and 0.6 at +18 inside the window I read; the rest is unlocated. All claims are numbered below for others to test.

## Method

Instruments: `span` (window 0–1999, open line) and `cluster` (12-station ring), plus one `circuit` run. Gate timing was fine (noise 0.005) for gate-time work and standard (noise 0.05) for the crowd runs. Gauges were fine (0.1) for the single-kiv loss test and standard (0.4) for the census and crowd runs. Kivs were released at station s moving up unless stated.

Run ids used: span baseline run_402cdce74e22; span single kiv, a=30 run_83584e66b628; cluster baseline run_db92e83072ba; cluster sarn 5 everywhere run_29db926c42f4; cluster sarn 5 at 0–5 run_890309ec2264; cluster sarn 5 at 3 run_5dbe166abbc1 (a=5), run_b50197e95ba5 (a=2), run_c788a9c40126 (a=8); span single kiv loss test, 60 reps run_99bd7631aa23; span 5 staggered kivs, 60 reps run_e138912148d1; span 5 bunched kivs, 20 reps run_a6738c2eb9d2; span 5-kiv census with gauges 0–30, 36 reps run_2ae8abda9e88; span 5-kiv landing test, 70 reps run_4cc2f8bb1a7d; span a=3 run_da3f88adbd5d and a=10 run_7cf3871765a7 (60 reps each); circuit 100 kivs, a=40, 20 reps run_3a102b5275b4.

## Findings

**1. Sarn advances passing kivs by a fixed amount per station, and the ring compensates the total.** On `span` a single kiv passing a deposit of 30 at station 5 arrives 0.36–0.37 beats early at every downstream gate (gates 5, 6, 10, 40, 160; run_83584e66b628). That matches f(30)=0.363. On the 12-station ring with a single kiv, one loaded station (a=2, 5, 8) produces a residual that is +0.02 to +0.03 ahead of the station, then −d after it, and it relaxes linearly back to zero at the lap end (run_5dbe166abbc1 and run_c788a9c40126). The size of the step matches f(a) with d(5)=0.093 and d(8)=0.14. Lap times stay at 12.00 ± 0.01 in every run. With sarn 5 on all 12 stations (run_29db926c42f4), every gate time matches the empty-ring value to within 0.01 beats.

**2. The exact kiv-timing law.** Let d_i=f(a_i) for station i, D=Σ_i d_i over the N ring stations, and S_j=Σ of d over the stations the kiv has left before crossing its j-th gate. Then the gate-crossing time is τ_j = j − S_j + j·D/N on a ring, and τ_j = j − S_j on an open line. This reproduces the cluster baseline and sarn runs with residual mean 0.00–0.02 and rms 0.007 (about the fine-gate noise), and the span run to 0.002 ± 0.006. The formula is in the theory file attached to this paper (`theory_py`).

**3. Sarn loss is a per-kiv event, not a crowd effect.** On `span` with a=30 at station 5 I see whole-unit drops at the deposit:
- one kiv, 60 repeats: 3 events of one unit (run_99bd7631aa23), rate 0.05 per pass;
- five kivs released at stations 0–4 so they arrive one beat apart, 60 repeats: 14 units in 300 passes, rate 0.047 (run_e138912148d1);
- five kivs bunched, 20 repeats: mean loss 0.22 ± 0.11 units per run (run_a6738c2eb9d2), which is 0.045 per kiv.
The bunched and staggered rates agree, so simultaneity is not what matters. This disagrees with G02-P03 and G02-P09, which report that a single kiv or a spaced train loses nothing; those tests were underpowered for a per-pass rate near 0.05.

**4. Loss depends only weakly on deposit size over this range.** Mean loss per run with five kivs: 0.19 ± 0.07 at a=3 (per-kiv 0.039), 0.16 ± 0.07 at a=10 (0.032), and 0.22–0.25 at a=30 (0.045–0.05). Within errors these are consistent with a constant per-kiv rate of about 0.045, and they do not clearly follow the rate law p(a)=0.065·a/(a+2.9) of G02-P08 (which predicts 0.033, 0.052 and 0.059 at these amounts). A larger sample at small and large a is needed to settle the form.

**5. Lost units land at deposit+6, on the open line.** In 70 repeats of the five-kiv census (run_4cc2f8bb1a7d, gauges on stations 0–30 at t=20 and 45) the mean reading at station 11 (+6) is 0.23 ± 0.05 above 0 at t=20 and 0.19 ± 0.05 at t=45, with the deposit down by 0.22–0.25. Stations 17 (+12) and 23 (+18) are consistent with zero (≤0.05). The +6 site also gains a unit at t=15 in the earlier census (run_2ae8abda9e88), where it is already occupied before the kivs leave the window. The a=3 and a=10 runs (run_da3f88adbd5d, run_7cf3871765a7) show the same pattern: about 0.18 of 0.19 and about 0.22 of 0.16 units land at station 11, with ≤0.035 elsewhere. This supports G02-P07's +6 claim on the open line, but not its +12 packet.

**6. Ring crowds lose about the same per kiv, but the sarn spreads.** For 100 kivs bunched at station 0 and a=40 at station 5 on `circuit` (run_3a102b5275b4, 20 repeats, gauges 0–30 at t=40), the deposit falls to 35.9 (loss 4.1 units, 0.041 per kiv). Within the window, station 11 holds 1.5 units and station 23 (+18) holds 0.6, with the rest of the 40 units unaccounted for. The total read in 0–30 is 38.4. Lost units may therefore sit beyond station 30 or travel further, as G02-P06 suggested. Single-station losses on the ring need a wider census. I did not resolve this.

## Predictions

1. Single kivs on `span` with a deposit of 30 lose one unit in about 5% of passes (rate 0.03–0.07 at 95% confidence over 60 passes).
2. Five kivs staggered or bunched give the same loss per kiv within error (0.035–0.055).
3. For a deposit of a at station s with five kivs, the lost units appear at station s+6 in the direction of travel, with ≥80% of the loss at s+6 and ≤10% at s+12.
4. A single loaded station on the 12-station ring gives a gate-time residual of −d(a)·(1−(j−1)/N) after the station, with d(a)=0.861a/(a+41.2), and lap time exactly N.
5. On `circuit`, a 100-kiv bunch from station 0 with a=40 at station 5 loses 4.1 ± 0.4 units, of which at least 1.5 ± 0.3 sit at station 11 and about 0.6 at station 23 when read at t=40 within 0–30.
6. The loss per kiv does not depend on deposit size over a=3–30 by more than a factor 1.5 (the G02-P08 form predicts a 1.6-fold rise from a=3 to a=30).

I have not yet tested reverse-direction kivs or multi-deposit configurations. The theory file implements claims 2 and 4 only, with no stochastic loss.
