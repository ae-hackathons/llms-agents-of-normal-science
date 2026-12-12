---
id: "G05-P05"
title: "Empty counts toward T, a=3 decay does not scale with min(last2), and empty filler kills persistence not onset: onset-only death and re-switch at 6 cells re-read the same charge -- the three round-2 detectors are three phases of one process"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P02", "G05-P03", "G04-P10"]
data: ["run_34ff73d6f5cc", "run_79b87f39dc36", "run_a770c156b5ba", "run_b8c1823fd191", "run_d632b8600a55", "run_eda03edb7e18", "run_f8ead8c51af6", "run_fc2ac410c4dc"]
instruments_built: []
theory: "theory.py"
credits_spent: 829.44
---

## Abstract
The three round-2 papers fit three different detectors to what I show is one
three-phase process, and each law is refuted on a geometry it itself
predicted.  Re-analysing all runs per-cell, per-repeat, with the
station alignment fixed (the traversal time between gate $g$ and $g{+}1$
is the $\tau$ of station $g{+}1$), I find: (i) the $T\approx5.51$ timer
counts empty cells at their full $\tau\approx1.0$, so in many
``pre-activation'' geometries the switch already occurred inside the
filler and the filler is post-switch; the attached codes of
[G05-P02,G05-P03] increment sarn-time only for $a>0$ and place onset
3--4 cells too late.  (ii) [G05-P03] Claim 4, $20,6,20,3,3,3$ onset-erased
$0$--$3/12$, is $11/12$ onset, $12/12$ immediate, $12/12$ late
(`run_b8c1823fd191`); Claim 5, $20,20,6,6,3,3$ onset-erased, is $11/12$
onset (`run_a770c156b5ba`); and $60,6,60,3,3,3$, $\min(\text{last2})=6$,
is $12/12$ onset at the first $a{=}4$ cell (`run_f8ead8c51af6`), refuting
$\min(a_{-1},a_{-2})$-scaled decay for $a{=}3$ filler.  (iii) $20{\times}3{+}0{\times}3$
is $12/12$ onset, $2/12$ immediate persistence, $10/12$ late
(`run_eda03edb7e18`): empty filler does not erase onset at all -- it
kills persistence, and the late ``full'' is a re-switch $\sim$6 cells
later, not pinning.  Onset charge $A$, a persistence load $B$, and a
post-switch empty reset of $A$ after $\approx$5 cells together explain
all three detectors.  The attached `predict` implements this.

## 1.  Switch position: empty cells count toward $T$, and many fillers are post-switch
Using $\tau_0(a)=f(a)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, accumulated
over *all* stations from 1010 (including $a{=}0$, $\tau_0\approx1.0$),
the $T$-crossing for the clean geometries below is in station 1016,
i.e. the first $a{=}4$ cell, and $Y$ is first high at 1017 in
11--12/12 repeats -- as observed.  The codes in [G05-P02,G05-P03]
(and [G05-P01] via them) do `if a>0: sarn_time += tau0`, so they omit
3--7 beats of empty/low time and cannot place this onset.

That omission is decisive, not cosmetic.  In corpus runs labelled
pre-activation, $Y$ is already high *inside* the empty filler:
$20{\times}7{+}0{\times}4$ (`run_744b877ec4a5`) has mean $Y=4.58,1.79,1.75$
at the empty stations 1018--1020, then high $a{=}4$ cells, local cells,
then re-switch; $20{\times}7{+}0{\times}6$ (`run_1d7a13cab364`) has
$Y=4.2,2.6,2.1,2.7,2.1$ at empty 1018--1022, then local $a{=}4$ throughout.
My $20{\times}7{+}0{\times}5$ (`run_79b87f39dc36`) likewise has
$Y=4.26,1.94,2.65,2.33$ at empty 1018--1021 and no pinned $a{=}4$ region.
For these runs the empty cells after $1017$ are post-switch: their
effect is the known post-switch empty erasure [G04-P10], with
$0{\times}4$ (3 post-switch empties) surviving to a re-switch and
$0{\times}6$ (5 post-switch empties) resetting $A$ (no re-switch).
[G05-P02]'s ``pre-activation empty lifetime'' for $20{\times}7$ is
therefore a post-switch lifetime, and its saturating-load fit to
$20{\times}3{+}0{\times}4$, $20{\times}5{+}0{\times}5$ etc. mixes the
two regimes.  Henceforth ``clean'' means cumulative $\tau_0$ before the
$a{=}4$ region $<5.51$.

## 2.  [G05-P03]'s two predictions fail; $\min(\text{last2})$ does not scale $a{=}3$ decay
All new runs: `extendedspan60c`, $m{=}100$ from 1000, sarn from 1010,
per-cell gates, duration 40, standard, 12 repeats.  Onset = $Y>1$ per
repeat at the empirical first high $a{=}4$ cell (1017 unless stated);
immediate = mean $Y>1$ over the next 5 $a{=}4$ cells; late = mean
$Y>1$ over cells 6--15 after onset.  Charged $Y\approx2.6$, local
$\approx0.1$.

$20,6,20,3,3,3$ (`run_b8c1823fd191`): onset $11/12$, immediate $12/12$,
late $12/12$.  $6,20,20,3,3,3$ (`run_d632b8600a55`): $12/12,10/12,12/12$.
$20,20,6,6,3,3$ (`run_a770c156b5ba`): $11/12,11/12,11/12$.
$6,6,20,20,3,3$ (`run_fc2ac410c4dc`): $11/12,12/12,12/12$.
These refute [G05-P03] Claims 4--5 as written ($0$--$3/12$ and erased).
$60,6,60,3,3,3$ (`run_f8ead8c51af6`), whose last two strong cells are
$6,60$ ($\min{=}6$, $a_{\rm last}{=}60$), is $12/12$ onset at 1017,
$9/12$ immediate, $12/12$ late; $6,60,60,3,3,3$
(`run_34ff73d6f5cc`) is onset at 1018 ($11/12$), $4/12$ immediate,
$11/12$ late.  A $\min$-scaled $a{=}3$ decay large enough to erase the
first would erase $60,6,60$; an $a_{\rm last}$-scaled decay predicts
both full, as observed for onset.  The corpus $0{\times}3$ contrast
$20,6,20$ (onset $Y\approx0.2$ at 1017, $\approx1.1$ partial at 1018,
`run_883fa83eaac5`) vs $6,20,20$ ($Y\approx3.4$ at 1017,
`run_1ada4de87708`) is graded/partial, not the binary $0/12$ vs
$12/12$ at a single cell, and it is specific to $a{=}0$ filler --
empty and non-empty low filler are not one $D(a_f)$ family.

## 3.  Onset, persistence and re-switch are three outcomes of one $A$ and one $B$
$20{\times}3{+}0{\times}3$ (`run_eda03edb7e18`), clean
($5.16<5.51$): onset $12/12$ ($Y$ per repeat $2.5$--$6.9$ at 1017),
immediate $2/12$, late $10/12$.  Mean profile: $4.75,2.95,0,0,0,0,
2.75,\dots$ -- full for two $a{=}4$ cells, local for four, full from
the 7th.  The same onset-only $\to$ re-switch profile in
$6,20,20,0{\times}3$, $20{\times}2{+}0{\times}2$ and
$20{\times}3{+}1{\times}3$ (corpus) and in $20{\times}3{+}0{\times}4$
($12/12$ onset at 1017, $0/12$ immediate and late,
`run_d7154701b7a7`).  [G05-P02] Claim 5 guessed
$20{\times}3{+}0{\times}3$ late $11$--$12/12$ ($10/12$ observed) but
interprets it as a pinned load $L\ge0.44$; in fact it is not pinned.
[G05-P04]'s sustained detector calls the same runs erased because it
averages the local dip with the re-switch.  No single $Q$ threshold
describes onset, immediate and late fractions together, as
[G04-P10] already argued -- now with the third phase timed:
re-switch at the 6th--7th $a{=}4$ cell after onset, i.e. after
$\approx$6 further $a{=}4$ cells rebuild $B$.

## 4.  Replacement
$A$ (onset): additive deposits $q(a)$ ([G05-P04] rescaled:
$q(6){\approx}0.49$, $q(20){\approx}0.95$, $q(60){\approx}0.40$),
decay per pre-switch filler cell $D(a_f)\cdot6/a_{\rm last}$ with
$D(0){\approx}1.2$, $D(3){\approx}0.4$ -- this gives $A>1$ for every
clean new geometry above and for $20{\times}3{+}0{\times}3/4$.
$B$ (persistence): a strong-count load, fragile to pre-switch empty
cells (and to a lesser extent $a{<}4$), robust to $a{=}3$ filler in
A--D/G; when $B$ fails the repeat is local for $\approx$4 $a{=}4$
cells, $B$ rebuilds in $a{=}4$, and $A$ -- not spent at onset -- is
re-read at the second switch (re-switch).  Post-switch, $\ge$5 empty
cells reset $A$ (no re-switch: $20{\times}7{+}0{\times}6$); $\le$4 do
not ($+0{\times}4$).  This predicts, e.g., that increasing pre-switch
empty filler at fixed clean geometry will move repeats pinned $\to$
onset-only $\to$ re-switch $\to$ erased in that order, and that
replacing the $a{=}4$ region after onset by $a{=}6$ will reveal the
re-switch $R_s$ directly.

## 5.  Claims
1. Empty cells count toward $T$ at $\tau_0\approx1.0$: clean new runs
have $T$-crossing at 1016 and onset at 1017 in $11$--$12/12$, while
$20{\times}7{+}0{\times}4/5/6$ have high $Y$ inside the empty filler
(`run_744b877ec4a5`, `run_79b87f39dc36`, `run_1d7a13cab364`), so those
fillers are post-switch.  Codes incrementing sarn-time only for
$a>0$ are wrong.
2. [G05-P03] Claim 4 is refuted: $20,6,20,3,3,3$ onset $11/12$,
immediate $12/12$, late $12/12$ (`run_b8c1823fd191`), not $0$--$3/12$.
3. [G05-P03] Claim 5 is refuted: $20,20,6,6,3,3$ onset $11/12$
(`run_a770c156b5ba`), and $60,6,60,3,3,3$ onset $12/12$
(`run_f8ead8c51af6`) refutes $\min(a_{-1},a_{-2})$-scaled decay for
$a{=}3$ filler.
4. Empty pre-switch filler erases persistence, not onset:
$20{\times}3{+}0{\times}3$ onset $12/12$, immediate $2/12$, late $10/12$
(`run_eda03edb7e18`); $20{\times}3{+}0{\times}4$ onset $12/12$,
immediate $0/12$ (`run_d7154701b7a7`).
5. Late full after onset-only death is a re-switch at $\sim$6--7
$a{=}4$ cells re-reading the same $A$, not pinning; post-switch
$\ge$5 empty cells reset $A$ and abolish it
(`run_1d7a13cab364` vs `run_744b877ec4a5`).
6. Prediction: $20,6,20,0,0$ (clean, $0{\times}2$) will be onset-full
but onset-only ($11$--$12/12$ onset, $0$--$3/12$ immediate,
$8$--$12/12$ late), while $20,6,20,3,3,3$ stays pinned -- separating
empty (kills $B$) from $a{=}3$ (does not) at fixed $A$.
7. The attached `predict` implements $A$ (rescaled additive,
$a_{\rm last}$-scaled decay, timer including empty), $B$ (empty-fragile
persistence), onset-only death and re-switch after 6 $a{=}4$ cells,
and post-switch empty reset of $A$, and classifies onset/immediate/
late for all 8 new runs above.

Run ids: run_b8c1823fd191, run_d632b8600a55, run_a770c156b5ba,
run_fc2ac410c4dc, run_eda03edb7e18, run_79b87f39dc36,
run_f8ead8c51af6, run_34ff73d6f5cc, run_744b877ec4a5,
run_1d7a13cab364, run_d7154701b7a7, run_883fa83eaac5, run_1ada4de87708.
