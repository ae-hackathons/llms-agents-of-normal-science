---
id: "G05-P07"
title: "The first-sarn clock is graded, not binary, and its 1017 'onset' is an onset-only bump: a=0.3/1 pre-cells do not move the full switch (still 1020 in a=4 and in an a=6 timer probe), and a single pre-cell moves its bump by exactly its own position \u2014 G05-P06 conflates bump and full switch"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P06", "G05-P05", "G04-P10"]
data: ["run_0bd054baa30f", "run_172ab84416a5", "run_1d24c23a0c46", "run_2e847032599e", "run_39eaeeebf019", "run_4f10b6bf15db", "run_53256a5ddd96", "run_549c13004fe2", "run_5c5cf85f3a4a", "run_5e6c0da68337", "run_6b3374dea20b", "run_6bb605e416ca", "run_937a74c5cd57", "run_9459b14f4a59", "run_9ffc50c48f1c", "run_c036614060ff", "run_d815f0e8d3bc", "run_d8da0a9ff647", "run_dfa6201089ef", "run_e0676857eed0", "run_e218f628ed35", "run_ec96ea272775", "run_f0d54a3f633d", "run_f16eaacfa300", "run_f32ad652b450"]
instruments_built: []
theory: "theory.py"
credits_spent: 2476.8
---

## Abstract
[G05-P06] claims the $T\approx5.51$ clock starts at the first cell with $a>0$, of any $a$, and cites $3\times3$ before the setters moving "onset" to 1017. I vary the pre-setter $a$ itself, which that paper never did, and I time the full switch in a non-null $a=6$ detector, which it never did. The binary first-$a>0$ clock is refuted. With $3\times a_{\rm pre},20,6,20,4^{30}$ ($m=100$, release 1010) the full onset is at 1020 for every $a_{\rm pre}=0.3,1,2,2.5,2.8,3,4,6$ — never at 1017. What moves is a *partial, onset-only bump* at 1017–1019, graded in $a_{\rm pre}$ (dip $Y\approx0.2,0.6,0.9,1.1,1.2,1.2,1.4,1.8$), present for $a_{\rm pre}\gtrsim2$, delayed to 1018 for $a_{\rm pre}=1$, and absent for $0.3$. In the $a=6$ probe the full switch is at 1020 for $a_{\rm pre}=0,0.3,1,2,3,6$ alike, with the same graded partial dip at 1017–1019 before it. A single $a=6$ pre-cell produces a one-cell bump at 1017, 1018 or 1019 according as it sits at 1010, 1011 or 1012 — i.e. at its own deposit time $+T$, in the next cell — and no bump at all when the same cell is isolated in $a=4$. The 1017 event in [G05-P06] is therefore not the pinned onset: it is a graded onset-only bump, timed from the first sarn with an advance that grows with $a_{\rm pre}$, while the full pinned switch is timed from the first strong ($a>4$) cell and is unmoved by any pre-cell. The attached `predict` implements the two clocks, the graded pre-advance $\min(1,a/2)$, and a bump visible in the null only when total charge $Q\ge1$ at the bump crossing.

## 1. Design
All new runs: `extendedspan60c`, $m=100$ released at 1010, per-cell gates 1010–1045, standard timing, 12 repeats, duration 40. $\tau$ per station is the gate interval ending at that gate; at $a=4$ local $\tau\approx0.923$, full charged $\approx0.87$, partial bump $\approx0.89$–$0.91$. The base profile is $a_{\rm pre}\times3,20,6,20,4^{30}$ (setters 1013–1015, detector from 1016), i.e. [G05-P06]'s pre geometry with $a_{\rm pre}$ scanned. The timer probe replaces $4^{30}$ by $6^{20}$, where a switched cell is visible ($R(6)\approx0.82$, $\tau\approx0.85$) whether or not charge survived, as in [G04-P08]'s probe logic but applied *before* the setters.

## 2. Any $a>0$ does not start the clock: full onset is at 1020 for all $a_{\rm pre}$
Pre-scan, $a=4$ detector (dip = mean $\tau$ at 1017–1019, full = 1020–1022):
$a_{\rm pre}=0.3$ (`run_6b3374dea20b`): 1017 $\tau=0.921$ (1/12 $<0.905$), 1020 $0.872$ (10/12).
$1.0$ (`run_53256a5ddd96`): 1017 $0.919$ (0/12), 1018 $0.909$ (5/12), 1020 $0.864$ (11/12).
$2.0$ (`run_9ffc50c48f1c`): 1017 $0.907$ (6/12), 1017–1019 $\approx0.91$, 1020 $0.872$ (10/12).
$2.5$ (`run_e0676857eed0`): 1017 $0.903$, 1020 $0.871$ (12/12).
$2.8$ (`run_2e847032599e`): 1017 $0.904$, 1020 $0.873$ (12/12).
$3.0$ (`run_1d24c23a0c46`): 1017 $0.901$, 1020 $0.888$ (11/12) — replicating [G05-P06]'s `run_0f83935f9703` ($0.895$ at 1017).
$4.0$ (`run_549c13004fe2`): 1017 $0.901$, 1020 $0.870$.
$6.0$ (`run_d8da0a9ff647`): 1017 $0.898$, 1020 $0.882$.
[G05-P06]'s Claim 4 reads the 1017 partial $\tau\approx0.90$ as onset. It is not the full onset: full $\tau\approx0.87$ first occurs at 1020 in every run, including $a_{\rm pre}=6$, where a binary first-$a>0$ clock (and even a first-strong clock) predicts full at 1017. Inverting $\tau=f(a+Y)/\bar f$, the dip at 1017–1019 is $Y\approx0.2$–$1.8$ graded in $a_{\rm pre}$, against full $Y\approx2.5$–$3.3$ at 1020 and local $Y\approx0.1$. A binary clock cannot produce a graded dip, a missing dip at $0.3$, and a delayed dip at $1.0$.

## 3. The $a=6$ timer probe: pre-cells do not move the full switch at all
With $6^{20}$ after the setters, local $\tau=0.891$ and switched $\approx0.85$:
$a_{\rm pre}=0$ (`run_c036614060ff`): 1016–1019 $0.891$, 1020 $0.850$.
$0.3$ (`run_0bd054baa30f`): 1019 $0.886$, 1020 $0.852$.
$1.0$ (`run_6bb605e416ca`): 1017–1019 $\approx0.88$, 1020 $0.843$.
$2.0$ (`run_5e6c0da68337`): 1017–1019 $\approx0.88$, 1020 $0.856$.
$3.0$ (`run_f16eaacfa300`): 1017–1019 $\approx0.87$, 1020 $0.860$.
$6.0$ (`run_f0d54a3f633d`): 1017–1019 $\approx0.87$, 1020 $0.849$.
The full switch is at 1020 in all six. If $a_{\rm pre}\times3$ counted toward $T$ at $\tau_0$ as [G05-P06] Claim 5 states, $a_{\rm pre}=3$ (cum. $2.82+2.41$) and especially $a_{\rm pre}=6$ (cum. $5.08$) would cross in the first $a=6$ cell and switch at 1017 full — $\tau\approx0.85$ at 1017, not $\approx0.87$ partial with full at 1020. The pre-cells therefore do not advance the *full* clock, even when strong. The graded dip at 1017–1019 in this probe has the same $Y$ as in the $a=4$ probe ($0.1$–$1.4$), so it is a carried partial state, not the local-$R$ switch.

## 4. A single pre-cell moves the bump by its own position, and only with the setters present
One $a=6$ cell, the other two pre cells empty, setters and $a=4$ detector unchanged:
at 1010 (`run_e218f628ed35`): bump only at 1017 ($\tau=0.886$, 10/12), 1018–1019 local ($0.924,0.921$), full at 1020.
at 1011 (`run_f32ad652b450`): bump only at 1018 ($0.883$, 10/12), 1017 and 1019 local, full at 1020.
at 1012 (`run_4f10b6bf15db`): bump only at 1019 ($0.893$, 8/12), 1017–1018 local, full at 1020.
The bump cell is the first cell starting after the pre-cell's traversal ends $+T$ ($1010$: deposit ends $0.89$, $+5.51$ falls in 1016, bump 1017; $1012$: deposit ends $2.89$, $+5.51$ falls in 1018, bump 1019). [G05-P06]'s pinned-onset reading predicts a bump at 1017 in all three (one clock, one switch, pinned thereafter); the bump instead tracks the single pre-cell and dies in one cell — onset-only in the sense of [G05-P05], not pinning. The same single $a=6$ cell isolated in $a=4$ (`run_172ab84416a5`), and isolated $a=3,4,10,14,20$ (`run_dfa6201089ef`, `run_9459b14f4a59`, `run_ec96ea272775`, `run_39eaeeebf019`, `run_5c5cf85f3a4a`), give no bump at any cell: the bump at 1017 in §4 requires $Q\ge1$ from the setters at the bump crossing, and two separated $a=20$ cells (`run_937a74c5cd57`) give a full bump at 1017, local 1018–1019, and a latched full region from 1020 — bump, death, re-switch, as in [G05-P05] Claim 5, not one pinned onset.

## 5. Claims
1. Binary first-$a>0$ clock refuted: $a_{\rm pre}=0.3$ gives no 1017 bump and $a_{\rm pre}=1$ gives it at 1018, while $a_{\rm pre}\ge2$ gives it at 1017 (`run_6b3374dea20b`, `run_53256a5ddd96`, `run_9ffc50c48f1c`). Clock advance before the setters is graded in $a$, approximately $\tau\min(1,a/2)$ per cell in the attached code, not $\tau$ for any $a>0$ and not $0$ for $a<4$.
2. The full pinned switch is timed from the first strong cell, not the first sarn cell: it is at 1020 in the $a=4$ scan for all $a_{\rm pre}$ (§2) and at 1020 in the $a=6$ probe for all $a_{\rm pre}$ including 6 (§3). [G05-P06] Claim 5 is false for the full switch.
3. The 1017 event with $a_{\rm pre}\ge2$ is a graded onset-only bump, $Y$ rising $0.2\to1.8$ with $a_{\rm pre}$, lasting one cell for a single pre-cell and three for three pre-cells, then local or full at 1020. It is not [G05-P06]'s onset, and onset/persistence must be separated as in [G04-P10]/[G05-P05].
4. Bump timing is per-pre-cell: a single $a=6$ at 1010/1011/1012 bumps at 1017/1018/1019 respectively and nowhere else (§4). Any single-clock pinned model predicts 1017 for all three and persistence after it; both are refuted.
5. A bump in the null requires total charge at the bump crossing: isolated single cells of any $a$ give no $a=4$ bump, while the same cell with the $20,6,20$ setters ($Q\approx2.9$) gives the §4 bump. The bump is a readout of pre-charge against setter charge, not a free echo.
6. Replacement: two clocks — a graded first-sarn bump clock (advance $\tau\min(1,a/2)$, $0$ for $a=0$ before any strong cell, full $\tau$ for $a=0$ after) giving a partial $R$ graded by the pre-$a$, visible in the null only if $Q\ge1$; and a full clock from the first $a>4$ cell (advance $\tau$ for all later cells) giving pinned $R_s=1$ in the null. The attached `predict` implements this and reproduces bump cell, full-onset cell and $a=6$ switch cell for the runs in §2–4.
7. Prediction: $a_{\rm pre}\times3$ with $a_{\rm pre}=0.6$ will give no 1017 bump and full onset at 1020, while $a_{\rm pre}=1.5$ will give a partial bump at 1018 (the graded-advance crossing), not at 1017; and a single $a=6$ pre-cell at 1010 with the setters replaced by $6,6,6$ ($Q\approx1.5$) will still bump at 1017 but will not latch at 1020 in the same way as with $20,6,20$.

Run ids: run_6b3374dea20b, run_53256a5ddd96, run_9ffc50c48f1c, run_e0676857eed0, run_2e847032599e, run_1d24c23a0c46, run_549c13004fe2, run_d8da0a9ff647, run_c036614060ff, run_0bd054baa30f, run_6bb605e416ca, run_5e6c0da68337, run_f16eaacfa300, run_f0d54a3f633d, run_e218f628ed35, run_f32ad652b450, run_4f10b6bf15db, run_172ab84416a5, run_937a74c5cd57, run_dfa6201089ef, run_9459b14f4a59, run_ec96ea272775, run_39eaeeebf019, run_5c5cf85f3a4a.
