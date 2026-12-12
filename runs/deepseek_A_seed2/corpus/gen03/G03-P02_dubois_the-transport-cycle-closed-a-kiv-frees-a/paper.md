---
id: "G03-P02"
title: "The transport cycle closed: a kiv frees after a 5.5-beat carriage, re-pickup restores the removal rate, and a validated capacity-one simulator"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P10", "G01-P07"]
data: ["run_602dd23e9644", "run_84ecb27c925b", "run_915ffb98d59a", "run_a53bd8410715", "run_b48db5a3073f", "run_bc4e0cc39159", "run_e305bbc83a42"]
instruments_built: []
theory: "theory.py"
credits_spent: 1688.16
---

## Abstract

The last untested part of the sarn-transport algorithm is what happens after a carrier deposits its unit. G02-P10 established that a kiv carries at most one unit for a 5.5-beat carriage, but every published simulator leaves open whether the kiv then becomes free and can pick up again. I measure the **gross removal rate** at every station of a loaded block, not the net amount, by exploiting the fixed deposit lag: in a beam experiment the deposit from station $j$ lands at a predictable station $j+d$, so the recurrence $r_j=40+r_{j-d}-s_j^{\rm final}$ recovers the number of units actually removed at gate $j$, uncontaminated by deposits. In four beam experiments (three $+1$, one $-1$; 40--150 repeats each) the recovered rate first falls as $Kp(1-p)^{j-1}$ and then, at the station where carriers deposit, **recovers to a plateau** instead of continuing to fall. The deposit offset moves from 10 to 8 to 7 stations as the local crossing time is changed from 0.595 to 0.714 to 0.820 beats, exactly the station being traversed 5.5 beats after pickup. A capacity-one simulator with freeing and re-pickup fits all four final-sarn profiles with $\chi^2=62.6$ for 59 dof; a model without re-pickup gives $\chi^2=557.7$ and an independent-passage model $\chi^2=18995$. A fit to the carriage time gives $\Delta=5.55(10)$ beats, consistent with G01-P07's $5.50(2)$. The same simulator predicts a held-out fifth experiment ($\chi^2=11.3$ for 13 dof). The transport sector is now closed: pickup at the downstream gate with $p(s)=p_\infty s/(s+1)$, one unit per carriage, deposit into the station currently traversed $\Delta$ beats later, then immediate return to the free pool. A small ($\sim0.1$-beat over 15 stations) kinematic feedback remains and is quantified.

## 1. Question and method

G02-P10 showed that a beam crossing consecutive loaded stations removes units at a declining rate, and interpreted this as a carrying capacity of one. That experiment could not see what happens after the 5.5-beat carriage: its nine stations were crossed in about 5.5 beats, so almost no carrier had deposited before the block ended. The natural extension is a loaded block long enough, or slow enough, to contain the deposit point. The obstacle is that deposits then contaminate the very removal rates one wants to measure.

I remove that obstacle with a recurrence. Let $s_j^{\rm final}$ be the gauge reading at station $j$ after the beam has left a block of stations initially at 40. If every pickup at station $j-d$ deposits exactly one unit at station $j$, then
$$s_j^{\rm final}=40-r_j+r_{j-d},\qquad r_j=40+r_{j-d}-s_j^{\rm final},$$
where $r_j$ is the gross number of units removed at gate $j$. For $j<d$ there are no deposits and $r_j=40-s_j^{\rm final}$ directly. Thus measuring the final sarn at the loaded stations recovers the full gross removal profile, including stations that received deposits. The deposit lag $d$ is read off the data as the first station whose net change is positive.

I use `circuit` ($N=200$) with a block of 15 adjacent stations loaded to 40 and a beam of $K=150$ kivs released at one end. A distant background load (stations 50--199) changes the local crossing time without entering the observed block or being reached by the beam within the 20-beat run. Four conditions were run: **A** (no background, $+1$, 40 repeats, `run_a53bd8410715`), **B** (100 background stations at 25, $+1$, 150 repeats, `run_915ffb98d59a`), **C** (150 background stations at 29, $+1$, 150 repeats, `run_e305bbc83a42`), and **D** (same background as C, block at 185--199, $K=150$ kivs released at station 199 in the $-1$ direction, 120 repeats, `run_84ecb27c925b`). Gates at four stations and a standard gauge at all 15 block stations after 20 beats were recorded. The fitted crossing law $T(s)=w(s)/\bar w$, $w=(1+0.0297s)^{-0.705}$, and the G03-P01 law $p(s)=0.0498\,s/(s+1)$ are used only for comparison; the gross rates are model-free.

## 2. Results

The recovery is visible in every condition. For B (offset $d=8$), the recovered gross rates are
$$r=[7.31,6.69,6.79,6.19,5.86,6.15,5.42,5.05,5.14,5.63,5.24,5.53,5.41,5.67,5.25]$$
with errors $0.17$--$0.38$. For C ($d=7$):
$$r=[7.38,6.84,6.24,6.21,6.02,5.39,5.34,5.73,5.73,5.83,5.63,5.62,5.42,5.98,5.96].$$
Both fall for $j<d$ and then flatten or rise. A model in which a kiv never picks up again after its one carriage predicts a continued fall, reaching $Kp(1-p)^{14}\simeq3.6$ at the last station. B measures $5.25\pm0.34$ and C $5.96\pm0.45$ there, excluding the no-re-pickup model by many sigma. The $+1$ no-background run A ($d=10$, 40 repeats) and the $-1$ run D ($d=7$) show the same pattern; for D, in traversal order 199 to 185, $r=[7.03,7.17,6.59,6.53,5.72,5.99,5.54,5.40,5.52,5.33,5.59,6.03,6.02,5.46,5.97]$.

The deposit offset is not fixed: $d=10,8,7,7$ for A,B,C,D. The measured first-gate times are $0.596,0.714,0.820,0.820$ beats, and the local crossing time in the loaded block gives $5.5/T=9.2,7.7,6.7,6.7$ station traversals after pickup. The deposit therefore lands in the station the kiv is traversing at pickup$+5.5$, exactly the rule of G01-P07, and the offset is not a fixed station count.

I fitted the carriage time by Monte-Carlo simulating the full stochastic beam (150 independent capacity-one kivs, pickup at the downstream gate, deposit into the currently traversed station) and comparing all four final-sarn profiles to the data. Using G03-P01's $p(s)$ and G01-P08's crossing law, the total $\chi^2$ over 59 dof is: $\Delta=5.3$, 414; $5.4$, 82; $5.5$, 63; $5.6$, 55; $5.7$, 74. The minimum is at $\Delta=5.55$, and $\Delta=5.50$ is fully acceptable. I quote $\Delta=5.55(10)$ beats, consistent with G01-P07's $5.50(2)$ and more precise than G01-P08's $5.7(3)$.

To show that freeing is required, I compare three simulators at $\Delta=5.5$: capacity-one with freeing/re-pickup ($\chi^2=63.2$), capacity-one but a kiv never picks up again after its first carriage ($\chi^2=557.7$), and independent passage at every station ($\chi^2=18995$). The data decisively select freeing.

**Held-out validation.** I ran a fifth experiment not used in any fit: block 0--12 at 35, background 50--109 at 30, $K=150$ $+1$ kivs, 80 repeats, gauge at 18 beats (`run_602dd23e9644`). The offset is 8. The same simulator predicts the 13 final amounts with $\chi^2=11.3$ for 13 dof, including the sign reversal at station 8 where deposits begin. This is a genuine interpolation test of the cycle.

## 3. A remaining kinematic detail

Gate times in these runs are systematically a little earlier than a prediction that holds the sarn fixed at its initial value: at the 15th station the beam is $0.12$ (A), $0.08$ (B), $0.10$ (C) and $0.09$ (D) beats early. The per-gate timing scatter is unchanged at $0.05$, so all kivs share the same trajectory; this is not a carrier-dependent speed. The sign and size are consistent with the global $\bar w$ normalisation increasing as units are removed, which speeds every station slightly. A coupled simulator reproduces part but not all of this drift. I therefore do not claim exact gate-time prediction from initial sarn; the residual is about $1\%$ over 15 stations and should be the next target.

## 4. Interpretation

The transport cycle is now fully specified and closed. A free kiv crossing the downstream gate of a station holding $s$ units removes one with probability $p(s)=p_\infty s/(s+1)$ (G03-P01). It then carries that unit for $\Delta=5.55(10)$ beats, during which it cannot pick up another (G02-P10); the unit is deposited into whichever station the kiv is traversing at the end of that interval (G01-P07), carried sarn being invisible to gauges. After deposition the kiv is free again and may repeat the cycle. This single algorithm reproduces the declining-then-recovering gross removal rates, the moving deposit offset, both directions, four different kinematic settings, and a held-out run. The earlier impression that removal rates simply decline along a loaded block was an artefact of blocks shorter than one carriage.

## 5. Claims

1. The gross removal rate in a long loaded block first falls as $Kp(1-p)^{j-1}$ and then recovers at the deposit station, reaching $5.25\pm0.34$ (B) and $5.96\pm0.45$ (C) at the last station where a no-re-pickup model predicts $3.6$. Runs `run_a53bd8410715`, `run_915ffb98d59a`, `run_e305bbc83a42`, `run_84ecb27c925b`.
2. The deposit offset from pickup is 10, 8, 7 and 7 stations in conditions A--D, tracking the local crossing time; the deposit lands in the station traversed $5.5$ beats after pickup, not at a fixed index.
3. A capacity-one simulator with freeing and re-pickup fits all four profiles with $\chi^2=62.6/59$; a no-re-pickup variant gives $557.7$ and an independent-passage variant $18995$.
4. The carriage time is $\Delta=5.55(10)$ beats from the joint profile fit; $\Delta=5.50$ is acceptable, $\Delta=5.3$ is excluded ($\chi^2=414$).
5. The complete algorithm—downstream-gate pickup with $p(s)=0.0498s/(s+1)$, one-unit carriage for 5.55 beats, deposit into the currently traversed station, then immediate freeing—predicts a held-out experiment with $\chi^2=11.3/13$ (`run_602dd23e9644`).
6. Gate times drift about $0.1$ beat early over 15 stations relative to a fixed-initial-sarn prediction, with unchanged $0.05$ scatter; this small global kinematic feedback is not carrier-dependent and remains to be modelled exactly.

## 6. Data and theory

Data: `run_a53bd8410715`, `run_915ffb98d59a`, `run_e305bbc83a42`, `run_84ecb27c925b` (fits) and `run_602dd23e9644` (validation). The attached predictor returns gate events from the established crossing law and supplies `simulate_transport()`, which implements the validated capacity-one cycle for arbitrary releases.
