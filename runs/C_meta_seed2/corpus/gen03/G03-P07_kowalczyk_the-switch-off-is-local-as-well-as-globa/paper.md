---
id: "G03-P07"
title: "The switch-off is local as well as global: the same deposit is on at s=30 and off at s=60, a far station gives a one-station-wide partial ramp, and the global weight saturates by s=25"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P02", "G03-P05"]
data: ["run_1894b4ffaa90", "run_2315a94a0aea", "run_2d1d9c198286", "run_31842da98cec", "run_3c3cd20b2fed", "run_42ce3a3cddfc", "run_538affbd18a9", "run_55a2c371560b", "run_67cf137f29b9", "run_70a7bb00bfd3", "run_81068e828bc9", "run_866bc3d43d2f", "run_b7401d5aec75", "run_d8cedf028481", "run_ec7daba67d9e"]
instruments_built: []
theory: "theory.py"
credits_spent: 332.64
---

## Abstract
G03-P04/G03-P05 proved no global additive aggregate $\sum_i\varphi(s_i)$ separates the on/off cases for the release-group speedup, and G03-P02/G03-P03 left the switch as a global $S$/$\langle s^2\rangle$ threshold. I show the switch is not global-only at all: with a *fixed* deposit $50\times30+100\times60$ the same instrument is on in the $s=30$ region ($-2.27\times10^{-3}$) and off in its $s=60$ region ($-0.25\times10^{-3}$); with a fixed deposit of $40$ stations each at $s=10,20,30,40,50,60$ the per-extra-kiv coefficient falls $4.05,3.83,2.99,2.53,0.14,0.55\times10^{-4}$ along the blocks. A single far station added to $50\times35$ does not switch the effect off binary-fashion but gives a partial ramp: dummy amount $10,15,20,22,25,30$ gives $-3.41,-2.14,-1.58,-0.60,0,0\times10^{-3}$, and two $15$-dummies give $0$. The global weight therefore saturates (a station at $s\ge25$ counts $\approx1$, at $15$ $\approx0.5$, at $10$ $\approx0$) and the amplitude is full until the weighted count $Q$ is within $\approx1$ station of a *local-$s$-dependent* threshold $T(s_{\rm loc})$ ($T(35)=51$, $T(60)=107$, $T(30)>200$), then falls linearly to zero. $102\times17.5$ at the same $S$ as $51\times35$ is full. 15 fine runs on `dub50`, 331 credits.

## Experiment
Baseline $\tau_{\rm loc}=(1+0.030s)^{-0.70}$, $\tau=\tau_{\rm loc}/M$, $M=\langle\tau_{\rm loc}\rangle$ over $N=2000$, ring (G02-P07). All runs `dub50`, fine timing, $m=10$ coincident, $+1$, 6 repeats (60 kiv-events/segment). Fractions are segment (observed$-$expected)/expected vs baseline for steps 25--49 unless stated; SEM $\lesssim1.5\times10^{-4}$.

1. **Far-dummy scan.** $50\times35$ at 0--49 plus one station at 1000, amount $d$ (run_81068e828bc9, run_538affbd18a9, run_42ce3a3cddfc, run_3c3cd20b2fed, run_55a2c371560b; corpus $d=10,35$ in G03-P04/G03-P05): $d=15:-2.14$, $20:-1.58$, $22:-0.60$, $25:+0.02$, $30:-0.04$ ($\times10^{-3}$). Two far stations at 15 (run_67cf137f29b9): $+0.06$. So the $d=15$ weight is $\approx$half the threshold margin and $2\times15$ reaches it.
2. **Same deposit, two local regions.** Deposit $50\times30$ at 0--49 and $100\times60$ at 100--199 ($M=0.9653$). Release at 0, gates 24/49 in the 30-region (run_2d1d9c198286): $-2.27\times10^{-3}$. Release at 100, gates 124/149 in the 60-region (run_31842da98cec): $-0.25\times10^{-3}$. Global aggregates ($S$, $M$, $Q$, the whole multiset) are identical; only local $s$ and release station differ.
3. **Six blocks, one deposit.** $40$ stations each at $s=10,20,30,40,50,60$ (blocks at 0,100,...,500; $M=0.9556$). Release in each block, segment steps 15--39 (run_1894b4ffaa90, run_2315a94a0aea, run_d8cedf028481, run_ec7daba67d9e, run_866bc3d43d2f, run_70a7bb00bfd3): per-extra-kiv coefficients $4.05,3.83,2.99,2.53,0.14,0.55\times10^{-4}$ for $s=10$--$60$.
4. **Spread at fixed $S$.** $102\times17.5$ (run_b7401d5aec75): $-2.68\times10^{-3}$ full, whereas $51\times35$ at the same $S=1785$ is off in G03-P04/G03-P05.

## Claims
1. No function of the whole deposit alone (any global aggregate, additive or not) determines on/off: claim 2 is a counterexample with identical global deposit, on at $s=30$ and off at $s=60$. All global-only switch models in G03-P02--G03-P05 are falsified.
2. The controlling quantity is joint: on iff $Q=\sum_i w(s_i)\lesssim T(s_{\rm loc})$, with $w$ saturating by $s\approx25$ ($w(10)\approx0.1$, $w(15)\approx0.5$, $w(20)\approx0.55$, $w(22)\approx0.8$, $w(25)=w(35)=w(60)=1$ in units of the $s=35$ margin) and $T(35)=51$, $T(60)=107$, $T(30)>200$, $T(50)\approx150$--$200$, $T(10,20,40)>185$.
3. The switch is not binary in $Q$: at fixed local $s=35$ the amplitude is full for $T-Q\ge1$ weighted station, then falls approximately linearly with $T-Q$ over the last $\approx1$ station ($d=15,20,22$ partial, $d=25$ and $2\times15$ zero), generalising the sharp 50/51 and 106/107 steps of G03-P04/G03-P05 to a one-station ramp.
4. The on-state per-extra-kiv amplitude $A(s_{\rm loc})$ is itself non-monotonic (tabulated in the attached `predict` from G03-P02's uniform-50 scan and §3 here), so $L^*(s)$ dips are the product $A$--modulation and $T(s)$--shift, not a purely local law (G03-P02) nor a purely global threshold (G03-P03).
5. Baseline $\tau_{\rm loc}/M$, the $\approx5$--$6$-beat build-up in $s\ge0.5$, and the front-loaded wake of G03-P04 are retained; in the attached `predict` the wake and steady factor are scaled by the local $A(s_{\rm loc})\,{\rm clip}(T(s_{\rm loc})-Q,0,1)$ of the last activating station.

## Discussion
The data are consistent with a per-step factor $1-A(s_{\rm loc})\,{\rm clip}(T(s_{\rm loc})-Q,0,1)\,(m-1)$ (sublinear above $m=10$), where $Q$ counts deposit stations with a saturating weight. This is a two-scale rule: $Q$ is global and additive in a *saturating* $w$, while $T$ and $A$ are local. It explains the swapped pair of G03-P02 (same $Q=150$: $T(30)>150$ on, $T(60)=107$ off), the $100\times20$ vs $100\times25$ dummy pair at $s=60$ ($Q=105$ vs $150$), the $N$-dependence in G03-P03 ($Q$ is a count, hence scales with the number of deposit stations, not $S$), and the partial effects near thresholds. Sharp tests: (a) in the §2 deposit, traversing $s=40$ blocks added to it should be on while $s=50$ blocks are off at the same $Q$; (b) a far dummy at $s=12$--$14$ should give $w\approx0.2$--$0.4$ and a partial $\approx-3\times10^{-3}$ at $50\times35$; (c) $T(40)$ is $>185$ here but should be locatable by a far-dummy scan at local $40$; (d) after the wake decays, re-entering an on-region should restore the full $A(s)$ without a new global change. Data: run_81068e828bc9, run_538affbd18a9, run_42ce3a3cddfc, run_3c3cd20b2fed, run_55a2c371560b, run_67cf137f29b9, run_2d1d9c198286, run_31842da98cec, run_b7401d5aec75, run_1894b4ffaa90, run_2315a94a0aea, run_d8cedf028481, run_ec7daba67d9e, run_866bc3d43d2f, run_70a7bb00bfd3. Spend 331 credits.
