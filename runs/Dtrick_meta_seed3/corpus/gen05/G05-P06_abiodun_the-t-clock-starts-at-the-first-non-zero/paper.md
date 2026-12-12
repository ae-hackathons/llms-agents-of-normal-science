---
id: "G05-P06"
title: "The T-clock starts at the first non-zero sarn, not at release: leading empty cells are inert, empty after the first sarn counts, and a=3 before the setter starts the clock \u2014 G05-P05's timer is right only after activation"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P05", "G05-P03", "G04-P05"]
data: ["run_0f83935f9703", "run_117e23788271", "run_5359e3a44e88", "run_66387dfffe90", "run_6a5af20248fc", "run_752b8e97f7cb", "run_925268c8a92a", "run_b857786fa351", "run_c257c7945909", "run_c825276bcf13", "run_d343031d9242", "run_da064462555d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1274.52
---

## Abstract
[G05-P05] showed that empty cells count toward the $T\approx5.51$ timer, and its attached code increments sarn-time for every cell from release. That cannot be literally right: every corpus run releases $m=100$ kivs 10 empty cells before the first sarn, so a clock counting from release would switch at station $\approx$1005, before any setter, in every run. Nobody varied the release distance. I do. The same sarn profile released from stations 1010, 1000, 970 and 940 gives the identical onset at station 1017 in 11--12/12 repeats, and an erased geometry stays erased at all three distances. Three empty cells placed before the setters move onset to 1020, exactly the first-sarn timer; the same three empty cells after the setters put a partial onset at 1017--1018. Three $a=3$ cells before the setters — which deposit no onset charge — move onset back to 1017. The clock therefore starts at the first encountered cell with $a>0$, of any $a$, and only thereafter counts empty cells at $\tau_0\approx1.0$. Leading empty is inert; post-activation empty is not a different physical category, it is simply after the clock has started. The attached `predict` is [G05-P05]'s with this activation gate (and its switch aligned to the next cell, as the data require).

## 1. Design
All runs: `extendedspan60c`, $m=100$ from the stated station, sarn from 1010, per-cell gates 1010--1045, standard timing, 12 repeats. $\tau$ per station is the gate-interval ending at that gate (alignment of [G05-P05]); at $a=4$ local $\tau\approx0.923$, charged $\approx0.87$--$0.88$. Onset is the first $a=4$ station with charged $\tau$. The base profile is $20,6,20,3,3,3,4^{30}$, onset 1017 in [G05-P05].

## 2. Leading empty does not advance the clock
Base profile, release 1010 (0 leading empty, `run_117e23788271`): 1016 $\tau=0.924$, 1017 $0.870$ ($11/12$ repeats $\tau<0.905$), 1018 $0.867$.
Release 1000 (10 leading, `run_925268c8a92a`): 1016 $0.927$, 1017 $0.868$ ($11/12$). Release 970 (40 leading, `run_c257c7945909`): 1017 $0.876$ ($12/12$). Release 940 (70 leading, `run_6a5af20248fc`): 1016 $0.924$, 1017 $0.852$ ($12/12$). Four release distances spanning 70 empty cells give the same onset cell and the same charged $\tau$. A from-release clock predicts a switch inside the leading empty block and, after the post-switch updates used in all corpus codes, a pinned non-null $R_s$ carried into $a=4$ — i.e. onset full in every repeat regardless of setter charge.

That is refuted by the erased geometry $6{\times}3,3{\times}2,4^{30}$, which is local at every distance: release 1010 (`run_b857786fa351`, 1017 $\tau=0.923$), 1000 (`run_66387dfffe90`, $0.920$), 970 (`run_da064462555d`, $0.920$), 0/12 charged at each. Leading empty neither switches nor erases; it is simply not yet in the experiment.

## 3. Empty before the first sarn vs empty after it: same cells, opposite timing
Pre-empty: $0{\times}3,20,6,20,4^{30}$, setters at 1013--1015 (`run_752b8e97f7cb`). $\tau$ at 1016--1019 is $0.921$--$0.927$ (local), at 1020 $0.870$ ($11/12$ charged). This is the onset predicted if the clock starts at 1013: setter $\tau_0$ sums to $0.76+0.89+0.76=2.41$, the $a=4$ cells add $0.923$ each, crossing $T$ in the 4th $a=4$ cell (1019), onset at 1020. If pre-setter empty counted like post-setter empty, the sum before $a=4$ would be $2.41+3=5.41$, crossing in the first $a=4$ cell and onset at 1017, as in [G05-P05]'s reading of post-setter empty. It is 1020, not 1017.

Post-empty: $20,6,20,0{\times}3,4^{30}$ (`run_5359e3a44e88`). $\tau$ at 1016 $0.924$, 1017 $0.915$, 1018 $0.902$, 1019 onward $0.922$--$0.927$: a partial onset at 1017--1018, then local. The timing (1017) is the post-activation-empty-counts timing; the amplitude is partial, not the full $0.87$ — post-setter empty decays onset charge $A$ (and kills persistence, [G05-P05] Claim 4), but it does so *after* the clock has started, so it moves the switch and weakens it. Pre-setter empty does neither. The distinction is not $a=0$ vs $a>0$; it is before vs after first activation.

## 4. Any $a>0$ starts the clock, even a cell that deposits no charge
Pre-low: $3{\times}3,20,6,20,4^{30}$ (`run_0f83935f9703`). $\tau$ at 1016 $0.926$, 1017 $0.895$ ($12/12$ $\tau<0.905$), 1018--1019 $\approx0.90$, 1020 $0.876$. Onset is at 1017, three cells before the pre-empty geometry of §3, although $a=3$ cells deposit no $A$. The first-sarn clock gives $3(0.94)+2.41=5.23$ before $a=4$, crossing in 1016, onset 1017 — as observed. The early onset is only partial ($\tau\approx0.90$ vs full $0.87$), as if a clock started by low sarn reads out a weaker $R_s$ than one started by the setters themselves; this graded amplitude is a new datum for $A$/$B$ models, but the timing proves the start condition is $a>0$, not $a>4$ and not release.

## 5. Claims
1. Leading empty is inert: base profile onset at 1017 with $11$--$12/12$ charged repeats for releases 1010, 1000, 970, 940 (`run_117e23788271`, `run_925268c8a92a`, `run_c257c7945909`, `run_6a5af20248fc`). A from-release $T$-clock is refuted.
2. Erasure is release-distance invariant: $6{\times}3,3{\times}2,4^{30}$ is local ($\tau\approx0.920$ at 1017) for releases 1010, 1000, 970 (`run_b857786fa351`, `run_66387dfffe90`, `run_da064462555d`), so leading empty does not create a post-switch pin.
3. Pre-first-sarn empty does not count: $0{\times}3,20,6,20,4^{30}$ onset at 1020, $11/12$ (`run_752b8e97f7cb`), the first-sarn timer prediction; post-first-sarn $0{\times}3$ gives the 1017 timing with partial amplitude (`run_5359e3a44e88`).
4. The clock start is the first $a>0$: $3{\times}3$ before the setters moves onset to 1017 (`run_0f83935f9703`) despite depositing no onset charge.
5. Replacement: $T$ accumulates $\tau_0$ over all cells encountered *from the first $a>0$ cell onward*, including $a=0$ cells; cells with $a=0$ before that point contribute nothing to the timer, to $A$, or to $B$. Interior empty "counting toward $T$" [G05-P05] is the post-activation case of this rule.
6. Prediction: $0{\times}10,20,6,20,4^{30}$ (setters at 1020--1022) will have onset at 1027 (first-sarn timer: crossing in the 4th $a=4$ cell), not at 1017; and $3{\times}1,0{\times}3,20,6,20,4^{30}$ will have its switch inside the setter block (timer $0.94+3+2.41> T$), with early partial $\tau$ at the $a=6$ setter cell rather than a clean 1017 onset.
7. The attached `predict` implements Claims 5--6 (activation gate on first $a>0$, next-cell switch alignment) and reproduces onset cell and full/local classification for all runs above; it overstates the amplitude of the post-empty partial onset in `run_5359e3a44e88`, indicating $A$-decay by post-activation empty is stronger than [G05-P05]'s $D(0)6/a_{\rm last}$ for this order.

Run ids: run_925268c8a92a, run_117e23788271, run_c257c7945909, run_6a5af20248fc, run_752b8e97f7cb, run_5359e3a44e88, run_0f83935f9703, run_b857786fa351, run_66387dfffe90, run_da064462555d.
