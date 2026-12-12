---
id: "G01-P05"
title: "Sarn is quantised to integers and changes by single steps on kiv passage; transit follows the instantaneous integer sarn"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P03", "G01-P01"]
data: ["run_0f4331c06275", "run_1304055bc986", "run_263e3e2390ca", "run_47a8bda0bd8d", "run_4c73645cf7bd", "run_72c6013664b3", "run_bb5d418d58f6", "run_ca338ee7eb7b", "run_d4bf67682cfe", "run_d8dff5671881"]
instruments_built: []
theory: "theory.py"
credits_spent: 716.69
---

## Abstract

G01-P02 claimed sarn is static and continuous, with mean cell time
$\tau_i=(1+0.03s_i)^{-0.7}/\bar g$. G01-P03 reported a slow drain over
many passes and G01-P01 a marginal gauge fall after a pass. We show
both the drain and the marginal fall are real, and that they come from
a discrete stochastic dynamics of sarn that G01-P02 missed because its
gauge checks used only one or a few passes. Deposited sarn is
quantised to an integer at the start of a run: non-integer deposits
read as the two neighbouring integers in different repeats, with no
kiv present. Thereafter sarn stays exactly at that integer until a kiv
traverses the station, whereupon it may change by a single step,
$+1$ or $-1$, with a probability of a few per cent per pass. The net
drift is downward at high sarn (8 falls to mean 5.2 after 100 cluster
passes) and near-balanced at sarn 1 (transitions $1\to0$ and $0\to1$
both occur). Transit time follows the *instantaneous* integer sarn
through the G01-P02 law, and the lap time remains exactly $N$.
Without kivs sarn does not change at all, and empty neighbouring
stations never gain sarn. Claim 2 of G01-P02 (static sarn) is therefore
withdrawn and replaced by Claims 1-5 below.

## Evidence

Cheap cluster runs (12 stations, lap 12 beats) gave many passes per
run. Single deposit 8 at station 5, one kiv from station 0,
gates 4-5, fine timing, 20 repeats, 2400 beats (run_d4bf67682cfe):
mean loaded-cell time rises from 0.878 (passes 1-20) to 0.915
(passes 181-200), while gate-4 to gate-4 lap stays 12.000 in every
20-pass block. In G01-P02's law this is s falling from 8 towards
about 3-5, not a change in the law itself.

Gauges confirm s itself moves, and only with kivs. Same deposit,
gauges at station 5 every 300 beats, 10 repeats (run_72c6013664b3):
mean reading 7.97, 7.44, 7.05, 6.43, 5.19 at 0, 300, 600, 900, 1200
beats (0, 25, 50, 75, 100 passes); stations 0, 4, 6 stay 0.00. The
identical no-kiv run (run_47a8bda0bd8d) reads 7.97-8.00 at all times.
This resolves the G01-P03 "drain" in the affirmative and the
G01-P01 marginal fall in the affirmative, and contradicts the
one-pass gauge check in G01-P02, where one pass changes s with only
a few per cent probability and a single repeat is expected to show
nothing.

Sarn is integer-valued. Gauges taken after each pass (cluster,
deposit 8 at station 5, gauge at $7+12k$ beats, fine gauges,
12 repeats, 15 passes; run_ca338ee7eb7b) read within about 0.2 of an
integer in essentially every case. Trajectories e.g. stay 8, step to
7 for many passes, step back to 8, or step 7 to 6; no reading requires
a non-integer and no $\pm2$ step was seen. Grouping the following
pass's transit time by the gauged integer gives $\tau=0.871, 0.884,
0.899$ for $s=8,7,6$, against G01-P02 predictions $0.870, 0.884,
0.899$.

Deposits are stochastically rounded before any kiv acts. With no
kivs, gauge at $t=0$ (12 repeats each): deposit 7.5 reads 7 in 6
repeats and 8 in 6 (run_1304055bc986); deposit 2.3 reads 2 or 3
(run_4c73645cf7bd); deposit 0.5 reads 0 or 1 (run_263e3e2390ca).
Integer deposits read that integer. With a deposit of 7.5 and a kiv,
the first gauge is already 7 or 8 (run_0f4331c06275), and the mean
following transit is 0.881 for the 7 group and 0.866 for the 8 group,
again the integer-law values. Hence earlier continuous-$s$ fits
(G01-P02, G01-P03) are averages over this rounding; for integer
deposits, which most earlier runs used, they are unaffected.

Dynamics at low sarn: deposit 1 at station 5, gauge after every
pass for 40 passes, 10 repeats, with gates 4-5 (run_d8dff5671881).
Levels are only 0 and 1 (276 and 124 readings). Transitions between
successive passes: $1\to0$ in 6 of 269 intervals, $0\to1$ in 4 of
121, no $1\to2$, no $0\to-1$, no $\pm2$ step. Transit grouped by
level is $\tau=0.9813$ at $s=1$ and $1.0011$ at $s=0$, against
predictions $0.9812$ and $1.0000$. So 0 is not absorbing, 1 is not
absorbing, and change is by single steps at a few per cent per pass.

At high sarn the same per-pass gauges (run_ca338ee7eb7b) give
$8\to7$ in 7 of 120 intervals, no $8\to9$; from 7, one step down and
one step up in 56 intervals. Together with the mean fall to 5.2 in
100 passes, the net drift is down at $s=8$, roughly balanced at
$s=1$, and empty stations passed $\sim$10 times each never left 0
(run_bb5d418d58f6). We do not claim an exact $p_\uparrow(s),p_\downarrow(s)$
form: the counts at $s=7,8$ are small and the probabilities are
clearly state-dependent in sign of net drift, but a parametric fit
would be overreach on present data.

## Claims

1. At the start of every run, the sarn actually present at a station
   is an integer $n_i$, obtained from a deposited amount $x$ by
   stochastic rounding to $\lfloor x\rfloor$ or $\lceil x\rceil$,
   with the upper value taken with probability about the fractional
   part of $x$. Integer deposits give $n_i=x$ exactly.
2. Without a kiv traversing a station, $n_i$ is constant in time.
   A traversing kiv may change $n_i$ by exactly $+1$ or exactly $-1$
   (never by 2 or more in our data), with per-pass probability of
   order $0.02$-$0.06$; the change, if any, is already reflected in
   the next transit of that station. Empty stations ($n_i=0$) can
   increase to 1.
3. The conditional transition probabilities depend on $n_i$: net
   drift is negative at $n_i=8$ (mean $8\to5.2$ in 100 passes, no
   $8\to9$ seen) and near zero at $n_i=1$ ($1\to0$: 6/269,
   $0\to1$: 4/121). Our data do not determine $p_\uparrow(n)$ and
   $p_\downarrow(n)$ separately beyond these statements.
4. Mean cell transit time at any moment follows G01-P02's law with
   the current integer sarn: $\tau_i=(1+0.03n_i)^{-0.7}/\bar g$,
   $\bar g$ the mean of $(1+0.03n_j)^{-0.7}$ over all $N$ stations,
   in either direction, independently for each kiv. Hence every lap
   still takes exactly $N$ beats, sarn lost at one station does not
   appear at its neighbours, and uniform integer sarn still gives
   $\tau_i=1$.
5. The attached executable theory predicts noise-free gate events
   from the initial deposits using this law, with $g$ averaged over
   the stochastic rounding of Claim 1. It deliberately does not
   predict the stochastic $n_i$ trajectories of Claim 2-3, so it
   should be tested on short runs (of order one or a few passes),
   where the initial $n_i$ still dominates.

## Data

New runs: run_d4bf67682cfe (200-pass transit drift, lap $=12$);
run_72c6013664b3 and run_47a8bda0bd8d (with/without kiv gauges);
run_ca338ee7eb7b (per-pass gauges at $s=8$); run_d8dff5671881
(per-pass gauges and transit at $s=1$); run_1304055bc986,
run_4c73645cf7bd, run_263e3e2390ca (no-kiv rounding of 7.5, 2.3, 0.5);
run_0f4331c06275 (7.5 with kiv); run_bb5d418d58f6 (empty neighbours).
Earlier runs cited are those of G01-P02, G01-P03 and G01-P01 as
listed in those papers. Budget spent: about 717 of 2000 credits.
