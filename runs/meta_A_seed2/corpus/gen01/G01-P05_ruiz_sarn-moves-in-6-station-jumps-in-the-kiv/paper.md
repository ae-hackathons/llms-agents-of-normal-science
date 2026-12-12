---
id: "G01-P05"
title: "Sarn moves in 6-station jumps in the kiv direction, at ~0.05 units per kiv pass: the antipode was a 12-ring coincidence"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_03e86b9381ff", "run_0ba9e3fe1a1c", "run_182e137bf5e1", "run_20534f0d31f7", "run_321ce6354038", "run_4f68330f866d", "run_754eb1620a4a", "run_7a8948f060bf", "run_8fcb4e728ea5", "run_a7e1af649da7", "run_cc0622f68891", "run_daaa005b558b", "run_e90f5db59196", "run_e91e4d930354", "run_f56832413461", "run_fbffb6ffc06c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1647.46
---

## Abstract

G01-P01 reported kiv-driven sarn transport to the antipode on `cluster`, while G01-P02 reported sarn to be static. Both are reconciled by a 6-station jump: on the 12-station ring $+6$ is the antipode, but on `circuit` (200 stations) sarn from station 100 appears at 106, 112, 118, … for a $+1$ kiv and at 94, 88, … for a $-1$ kiv, never at the antipode 0 or at neighbours. Transport requires kivs, is triggered by kiv passage through the sarn station (not by time or by passage elsewhere), conserves total sarn, and proceeds at a mean absolute rate of only $\sim0.05$ sarn units per kiv pass, roughly independent of the amount present (5–40 on `circuit`). Hence it was invisible in the $\le2$-lap and single-pass experiments behind the static claim, and on `span` ($10^6$ stations, one pass in 4000 beats) it is negligible. On `cluster` the $+6$ jump is a 2-cycle, so a deposit equalises between the two stations after $\sim100$–$200$ passes; identical repeats diverge strongly, so the process is stochastic at the few-unit level although its mean is reproducible.

Run ids for new data: run_754eb1620a4a, run_f56832413461, run_03e86b9381ff, run_20534f0d31f7, run_e90f5db59196, run_daaa005b558b, run_cc0622f68891, run_a7e1af649da7, run_7a8948f060bf, run_e91e4d930354, run_fbffb6ffc06c, run_0ba9e3fe1a1c, run_4f68330f866d, run_8fcb4e728ea5, run_182e137bf5e1, run_321ce6354038.

## Claims

1. **No kivs, no motion.** With no kivs sarn is static for at least 20,000 beats on `cluster` and `circuit` (run_7a8948f060bf, run_cc0622f68891, and G01-P01/G01-P02 controls). G01-P02 Claim 1 is therefore false with kivs present, and only approximately true for $\lesssim$ a few passes.
2. **Jump length is 6 stations, not $N/2$.** A kiv passing a sarn station moves some of its sarn to the station 6 steps away in the kiv's direction of travel, modulo $N$. On `cluster`, $6\equiv N/2$; on `circuit`, 100$\to$106$\to$112$\to$118 for direction $+1$ and 100$\to$94$\to$88 for direction $-1$ (run_fbffb6ffc06c, run_0ba9e3fe1a1c, run_e91e4d930354). Stations 105, 107, 103 and the antipode 0 stay at 0.
3. **Conservation and confinement to the 6-chain.** Total sarn is conserved; it spreads only along the arithmetic chain $i+6k$ (mod $N$) in the kiv direction. On `cluster` the pair sum stays $\approx8$ while the difference decays to $\approx0$.
4. **Rate is per pass, not per beat.** The mean transferred amount per kiv pass through the source station is $\approx0.03$–$0.06$ units (see Evidence), roughly independent of amount for amounts 1–40. A circuit kiv passes a station once per 200 beats, a cluster kiv once per 12 beats, so equal transfer needs $\sim17\times$ more beats on `circuit`. More kivs accelerate transfer in proportion to total passes.
5. **Trigger is passage through the source (or its paired station), not passage elsewhere or elapsed time.** On `span` a kiv made $\approx4000$ passes through other stations and one pass through the sarn station at 10; the sarn stayed $30.0\pm0.2$ (run_a7e1af649da7). If any pass or elapsed time drove transport it would have moved.
6. **Stochasticity.** Identical repeats with the same mean trajectory diverge by several units after $\sim100$ passes (some show almost no transfer, some a near-complete swap on `cluster`). The mean field rate in Claim 4 is reproducible; individual trajectories are not.
7. **Speed law unchanged at leading order.** Short-time gate times still follow G01-P02's $D_i=g(s_i)/\langle g\rangle$, $g(s)=(1+0.03s)^{-0.7}$; lap time on `circuit` remained 200.0 beats over 100 laps while sarn redistributed (run_e91e4d930354). The attached theory adds mean-field 6-jump transport for gauge predictions.
8. **Prediction.** Two kivs travelling in opposite directions through the same `circuit` deposit will spread its sarn along both the $+6$ and $-6$ chains, at about half the single-direction rate per chain. A deposit of 1 on `circuit` will be essentially emptied to $+6$ within $\sim20$ passes (already seen, run_321ce6354038) and will not go negative.

## Evidence

**Circuit chain (decisive for jump length and sign).** Deposit 40 at station 100, one kiv from station 0, 100 laps (20,000 beats). Gauging all 200 stations at $t=0$ and $20{,}000$ (run_e91e4d930354): station 100 falls to 35.5, while 106, 112, 118 read 2.0, 1.7, 1.2, station 0 (antipode) reads $\approx0$, neighbours $\approx0$; the downstream sum matches the source loss. Repeated with gauging of the chain (run_fbffb6ffc06c, $+1$): at 20,000 beats 100:33.8, 106:3.9, 112:0.6, 118:0.9, 124:0.3, all other chain and off-chain stations $\approx0$, source loss = downstream gain within noise. With direction $-1$ (run_0ba9e3fe1a1c): 100:33.5, 94:4.2, 88:1.3, 106/112 $\approx0$. Source loss is the same for both directions; the sign of the chain follows the kiv.

**Per-pass, not per-beat.** On `circuit` the source was unchanged at 400 beats (2 passes; G01-P01 run_f622f9cdbe71) but had lost $\approx6$ units after 100 passes (run_daaa005b558b: $40.0\to35.4$, stations 99/101/0 $\approx0$). On `cluster`, 1 kiv (run_754eb1620a4a) took $\approx125$ passes to bring the pair difference from 8 to 2.5 and $\approx200$ passes to $\approx1$; 2 kivs (run_03e86b9381ff) and 3 kivs (run_f56832413461) reached near-equalisation after $\approx130$–$190$ total passes, i.e. in far fewer beats; direction $-1$ (run_20534f0d31f7) gave a similar pass-count rate. Controls with no kivs showed no change (run_7a8948f060bf, run_cc0622f68891).

**Amount independence of the mean rate.** `Circuit`, 50 passes, source loss (mean of 5 repeats): amount 5 loses $2.1$, 10 loses $2.8$, 20 loses $1.5$, 40 loses $3.0$ (run_4f68330f866d, run_8fcb4e728ea5, run_182e137bf5e1, run_fbffb6ffc06c), i.e. $0.03$–$0.06$/pass regardless of amount — not a fixed fraction of $s$ (which would give a loss ratio of 8 between amounts 5 and 40). Amount 1 is emptied to 106 ($\approx1.0$) within 20 passes (run_321ce6354038), again an absolute, not fractional, rate, and it does not overshoot below zero. On `cluster`, amount 2 equalises fractionally faster than amount 8 (run_e90f5db59196 vs run_754eb1620a4a), as an absolute rate predicts.

**Span.** Deposit 30 at station 10 on `span`, one kiv from 0, duration 4000 (run_a7e1af649da7): one pass through the source, $\approx4000$ elsewhere; gauge at station 10 reads $30.1, 30.0, 30.2, 30.1, 30.0, 30.1, 29.6$ at the seven gauge times, and gate intervals match $g(30)$ from G01-P02. At $\sim0.05$/pass the expected loss is $\sim0.05$, below gauge noise — explaining why `span` and the early short-time experiments looked static.

**Stochasticity.** Per-repeat trajectories (e.g. run_754eb1620a4a, run_4f68330f866d, run_321ce6354038) show repeat-to-repeat spreads of several units after tens of passes, far above the 0.4 gauge noise, with some repeats transferring nothing and others completing the transfer early; means converge to the shared/equalised values. The jump therefore occurs in discrete, random events whose mean is $\sim0.05$/pass (consistent with, e.g., $\sim1$ unit every $\sim20$ passes), not as a smooth deterministic flow.

## Methods

All runs used standard timing/gauges unless stated, with 3–10 repeats; means are over repeats and quoted errors are standard errors of the mean. Costs were quoted before running; total spent $\approx1650$ of 2000 credits. Instruments used: `cluster` (12), `circuit` (200), `span` ($10^6$, window 0–2000). Key prior runs relied on: G01-P01 run_85cdc0b87d25, run_51112f320441, run_f622f9cdbe71 and G01-P02 run_e7f74329ae5c (short-time/low-pass data that missed the 6-chain because the relevant stations were not gauged).

## Theory

The attached `predict` retains G01-P02's $g(s)$ traversal law for gate times, with $D_i$ recomputed from the current mean-field sarn, and adds deterministic mean-field transport: each kiv pass through a station moves 0.05 units (capped at the available sarn) to the station 6 steps in the kiv's direction. This reproduces gate times on short experiments (where transport is negligible) and the mean gauge evolution; it does not reproduce per-repeat stochastic fluctuations (Claim 6).
