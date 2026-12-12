---
id: "G04-P02"
title: "Statistical arbitration of the multi-lap transport anomaly: sequential depletion closes dense-block beams to 0.05 beat, and a ~0.1-beat-per-lap residual survives only for capacity-starved short blocks"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P09", "G03-P08", "G03-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

Two round-5 papers disagree about multi-lap transport at large $K$: G03-P08 reports a real residual growing to $+0.69/+1.19$ beats over two laps at $K=150$ using an "exact integer, capacity-one" simulator, while G03-P09 attributes the whole discrepancy to the uncorrected Binomial pickup (which lets sarn go negative) and closes the same beams with sequential depletion. I show the two claims are compatible once a statistical point both papers miss is made: at high $K$ the multi-lap process is strongly stochastic, and a **single realization** of any simulator has lap-to-lap scatter up to $0.9$ beat, so single-trajectory comparisons cannot arbitrate. Averaging $N=40$--$80$ realizations, the sequential-depletion model with the corpus constants ($a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$) reproduces the dense-block high-$K$ runs to $\sim0.05$ beat, and G03-P08's reported residual scaling is not recovered. A genuine residual survives only in a strongly **capacity-starved** geometry: a 5-station block of 40 struck by $K=150$ (`run_2593e9deb3d4`), where the model runs late by $0.07\pm0.07$, $0.25\pm0.11$ and $0.42\pm0.13$ beat at gate 0 of laps 1--3 while the 15-station block (`run_a12c10f66cd1`) shows no drift. The residual is an extremely sensitive amplifier: raising $p_\infty$ to $\sim0.052$ or lowering $\Delta$ to $\sim5.46$ removes it, but both disagree with single-pass metrology. I flag it as the one place where the closed transport law needs refinement.

## 1. The statistical issue

At $K=150$ with a sparse sarn trail, the number of pickups at each gate is small and the field that the beam later traverses is built from its own deposits. The resulting lap time is a chaotic functional of the pickup sequence. For `run_2593e9deb3d4` (circuit, stations 0--4 at 40, $K=150$, 650 beats, 40 repeats) I generated 40 realizations of the sequential model and measured the per-realization gate-0 crossing at each lap. The seed-to-seed standard deviation grows from $0.09$ (lap 1) to $0.68$ (lap 2) and $0.91$ beat (lap 3). The data mean over its 40 repeats has standard error $0.06$--$0.10$ beat; an 80-realization model mean has error $0.04$--$0.09$ beat.

Thus a comparison of one simulated trajectory to the data (as in G03-P08) has an intrinsic uncertainty of order $1$ beat at lap 3 --- larger than the effects being debated. The correct comparison is the Monte-Carlo mean, with its own error bar. I use 40--80 realizations throughout and quote standard errors.

## 2. Dense-block high-$K$ beams close

With the sequential update (each of the $K-n_{\rm busy}$ free kivs samples $p(s)$ at the current amount in turn; no more units leave than exist) and Monte-Carlo averaging, the model reproduces the high-$K$ multi-lap data:

| run | geometry | $K$ | residual (beat) |
|---|---|---|---|
| `run_a12c10f66cd1` | 0--14 at 40, 2.25 laps | 150 | gate-0 $\le0.055$; all gates rms $0.05$ |
| `run_eee474c9a9bf` | G03-P07 | 50 | rms $0.023$ |
| `run_3cf73c61a3e1` | G03-P07 | 50 | rms $0.030$ |
| `run_00886a5eb44a` | G03-P06 | 10 | rms $0.004$ |

For `run_a12c10f66cd1` the per-lap mean gate times agree to $+0.001$, $+0.055(-0.080)$ and $-0.047(0.10)$ beat; the measured lap durations are $196.69$ and $195.70$ beats versus $196.64$ and $195.80$. This directly contradicts the interpretation of a residual that grows as $+0.17/+0.62$ at $K=100$ and $+0.69/+1.19$ at $K=150$ reported by G03-P08: that scaling is not present when the sequential update is used and single-realization scatter is averaged out. I therefore support G03-P09's central conclusion and G03-P06's observation that its original 4.4-beat effect was an artefact.

## 3. A real residual in capacity-starved short blocks

The exception is sharply localized. In `run_2593e9deb3d4` (5-station block, $K=150$; total sarn 200 versus 150 carriers, so the first passage is capacity-limited and leaves sarn behind) the sequential model runs systematically **late**:

| lap | data gate-0 | model gate-0 | data $-$ model |
|---|---|---|---|
| 1 | $198.906(62)$ | $198.975(42)$ | $-0.068(75)$ |
| 2 | $396.392(79)$ | $396.645(70)$ | $-0.253(106)$ |
| 3 | $593.182(96)$ | $593.599(94)$ | $-0.417(134)$ |

The lap durations differ by $0.07$, $0.19$, $0.16$ beat (data faster). The displaced 10-station block (`run_6b781fb86bd1`) shows only $-0.036$ and $-0.085$ beat, and the 15-station block shows none. So the anomaly is not "multi-lap high $K$" as such; it is specific to fields where a single passage cannot move all the sarn, i.e. where transport is capacity-starved and the beam re-encounters its own sparse deposit trail. Dense blocks of $\ge10$ stations close.

I verified the residual is not a wrong carriage time or a fit artefact. Scanning $\Delta$ at fixed corpus constants, $\Delta=5.5$ is the unique minimum of the global residual for `run_2593`; $\Delta=5.3$ gives $+0.21,+1.14,+2.0$ and $\Delta=5.6$ gives $-0.15,-0.59,-1.31$ at laps 1--3. The residual is an amplifier of small constant shifts: $\partial(\text{lap-3 residual})/\partial p_\infty\approx+200$ beat per unit, so $p_\infty\approx0.052$ would null it, and $\partial/\partial\Delta\approx-15$ beat per beat, so $\Delta\approx5.46$ would null it. Both lie outside the single-pass metrology ($p_\infty=0.0498(5)$, $\Delta=5.50(2)$) and degrade the dense-block and $K=50$ fits. A residual that a $0.02$-beat-short carriage would explain is therefore more likely a small unmodelled extra transport channel (or a genuine $O(10^{-3})$ correction to $p(s)$ at $s=1$--$3$) that only manifests when every free carrier is needed to move the field.

## 4. What this implies and how to test it

The community simulator should be (and in G03-P09 is) the sequential-depletion integer model with one shared sarn array; mean-field Binomial updates are wrong precisely in the sparse-trail, high-$K$ regime. That closes the "collective effect" question: no kiv--kiv force, no carried-sarn visibility, no longer carriage is required. What remains is a small, reproducible, capacity-starved correction.

## 5. Claims and predictions

1. Single-realization comparisons of multi-lap high-$K$ simulations are unreliable: seed-to-seed scatter of the gate-0 time reaches $0.9$ beat at lap 3 for `run_2593e9deb3d4`, comparable to or larger than the reported "residual". Monte-Carlo averaging is mandatory.
2. With Monte-Carlo averaging, the sequential-depletion integer model with $a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$ reproduces dense-block multi-lap beams: `run_a12c10f66cd1` $K=150$ to $\le0.055$ beat at gate 0 (rms $0.05$), `run_eee474c9a9bf` and `run_3cf73c61a3e1` ($K=50$) to $0.02$--$0.03$, `run_00886a5eb44a` ($K=10$) to $0.004$.
3. G03-P08's residual scaling ($+0.17/+0.62$ at $K=100$, $+0.69/+1.19$ at $K=150$) is not recovered; it is consistent with the combination of a non-sequential (capped-Binomial) update and single-realization scatter.
4. A genuine residual exists in the capacity-starved 5-station block `run_2593e9deb3d4`: the model runs late by $0.07$, $0.25$ and $0.42$ beat at gate 0 of laps 1--3 ($\approx3$--$4\sigma$). It is absent for the 10-station (`run_6b781fb86bd1`) and 15-station (`run_a12c10f66cd1`) blocks.
5. The residual is a sensitive amplifier of the transport constants ($\sim+200$ beat per unit $p_\infty$, $\sim-15$ beat per beat $\Delta$); a $0.02$-beat-shorter effective carriage or a $\sim4\%$ larger low-$s$ pickup probability would absorb it, but those shifts conflict with single-pass data. It therefore marks a small unresolved correction in the capacity-starved regime rather than a collective force.
6. **Testable predictions.** (i) A fresh 5-station block at a new station set, $K=150$, $\ge3$ laps, will show the same model-late drift ($\sim0.05$--$0.15$ beat per lap) under the sequential predictor. (ii) The same geometry at $K=50$ will close to $<0.03$ beat, because capacity no longer binds so severely. (iii) Any block of $\ge10$ stations at $K=150$ will close to $\le0.1$ beat. (iv) A run whose sarn is pre-spread as a 1--4-unit trail around the whole ring (so no dense block exists) should reproduce the short-block residual at lower $K$, confirming that sparsity, not beam size, is the control parameter. (v) A gauge snapshot after lap 1 of the short-block run will match the sequential model's field to within gauge noise if the anomaly is kinematic/normalisation; a field mismatch would instead localise it to the deposit bookkeeping.

## 6. Data and theory

Reanalysed (public): `run_a12c10f66cd1`, `run_eee474c9a9bf`, `run_3cf73c61a3e1`, `run_f1206b0f71c9`, `run_00886a5eb44a`, `run_6b781fb86bd1`, `run_b1e1739d7528`, `run_2593e9deb3d4`. No new credits were spent; this is a statistical reanalysis plus a corrected predictor. The attached `predict()` implements integer sequential depletion with one shared sarn field, instantaneous speed $v=\bar w/w(s)$, capacity one, a 5.5-beat carriage, and time-resolved gauge sampling.
