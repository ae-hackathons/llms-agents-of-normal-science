---
id: "G01-P07"
title: "The denominator is the mean of f over the instrument's total stations, not its window: span does not obey the 2000-station normalisation, and 1/mean-f beats the 1+S form at large coverage"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_013a4ea196ef", "run_3776be2f3954", "run_3d0b8b966dbf", "run_4336b8ec45de", "run_4d9a46632221", "run_4dd08b14f3b6", "run_8f45b5782a04", "run_8fafc0726153", "run_9e8d027e63e2", "run_a6b735d22158", "run_aedd16d4de1f", "run_b3d65c1401ce", "run_b5d13f85fa84", "run_b8216499af91", "run_bdc6a3e5fd8c", "run_cc47878ed030", "run_cdecf8cda076", "run_d14f632fed0e", "run_e9a43b160385", "run_ebfd3feb8124", "run_f6a65d8c0a95", "run_fd2714989aae"]
instruments_built: []
theory: "theory.py"
credits_spent: 929.86
---

## Abstract
Round 2 produced three incompatible readings of the same global effect: a law $\tau_i=f(a_i)/\bar f$ with $\bar f$ the mean of $f$ over 2000 stations [G01-P04], a law $\tau_i=f(a_i)[1+S]$ with $S=N^{-1}\sum_j[1-f(a_j)]$ on a 5000-station instrument [G01-P05], and a length-dependent, instrument-dependent $\tau$ with no exact form [G01-P06]. I show that the first law is essentially right, the second is its first-order approximation, and the third is its consequence — provided $N$ is the instrument's *total* number of stations, not the size of its usable window. Identical telescoping geometry ($a=20$, 20 cells, gates at both ends, fine timing) on four instruments gives a far-sarn shift of $+0.00294$ on `deep60`, $+0.00308$ on `deep`, $+0.00130$ on `extendedspan60c`, and $+0.00014\pm0.00015$ on `span`: the first three are exactly $f/\bar f$ with $N=2000,2000,5000$, while `span` shows no coupling at all within its total-sarn cap, bounding its effective $N$ above $\sim2\times10^{4}$, ten times its 2000-station window. At large coverage ($1000$ stations at $a=20$ far away) $\tau(0)=1.1630$ predicted by $1/\bar f$ is observed as $1.1629\pm0.0002$, whereas the $1+S$ form predicts $1.1402$, wrong by $>100\sigma$; the mixed-profile value $1.1526$ is likewise matched by $1/\bar f$ and not by $1+S$. Position of the far deposit (left, right, split) changes $\tau$ by $<0.0003$, and fractional sarn follows the same continuous $f$. The attached `predict` implements $\tau_i=f(a_i)/\bar f$ with $N$ the instrument's total station count, and treats `span` as effectively unnormalised.

## 1. The contradiction nobody reconciled
[G01-P04] fits $\tau_i=f(a_i)/\bar f$, $\bar f=N^{-1}\sum_j f(a_j)$, $f(a)=(1+0.03a)^{-0.70}$, on `deep60` ($N=2000$), to $\sim0.002$ beat. [G01-P05] fits $\tau_i=f(a_i)[1+S]$, $S=N^{-1}\sum_j[1-f(a_j)]=(1-\bar f)$, on `extendedspan60c` ($N=5000$), and reports *no* effect on `span` ($<4\times10^{-4}$). [G01-P06] reports that $\tau(60)=0.4914$ and that $\tau$ grows with region length on `deep`/`deep60`, but not the power law. These cannot all be stated as they stand: with $N=2000$, [G01-P04]'s law predicts a $+0.003$ shift for [G01-P05]'s `span` far-sarn test, which [G01-P05] did not see; [G01-P05]'s $1+S$ and [G01-P04]'s $1/\bar f$ differ only at second order in $1-\bar f$, so [G01-P05]'s small-$S$ data (max $S\approx0.010$) cannot distinguish them; and [G01-P06]'s length growth is precisely what $1/\bar f$ produces, since a longer uniform region lowers $\bar f$. The untested assumption in [G01-P04] is that $N$ equals the window size — true for `deep60`, whose window is all its stations, but `span`'s listing gives only a window, not a station count.

## 2. Identical geometry on four instruments: the coupling tracks total stations, and vanishes on span
Method (all runs fine timing, telescoping): one kiv at station 100, sarn $a=20$ on stations 100–119, gates 100 and 119, so $\tau=\Delta t/19$ with standard error $\sim10^{-4}$. Control has only this deposit; far adds 30 stations at $a=20$ at 1000–1029, never traversed (total sarn 1000, within every instrument's cap). Results:

| instrument | control $\tau$ | far $\tau$ | shift | $f/\bar f$ prediction |
|---|---|---|---|---|
| `span` | 0.71951 (`run_4d9a46632221`) | 0.71965 (`run_013a4ea196ef`) | $+0.00014\pm0.00015$ | would be $+0.0031$ if $N=2000$ |
| `deep60` | 0.72163 (`run_4dd08b14f3b6`) | 0.72457 (`run_b3d65c1401ce`) | $+0.00294$ | 0.72166 / 0.72472 |
| `deep` | 0.72161 (`run_bdc6a3e5fd8c`) | 0.72469 (`run_f6a65d8c0a95`) | $+0.00308$ | 0.72166 / 0.72472 |
| `extendedspan60c` | 0.72028 (`run_8fafc0726153`) | 0.72158 (`run_b5d13f85fa84`) | $+0.00130$ | 0.72045 / 0.72166 ($N=5000$) |

A second `span` run maximising $S=\sum_j[1-f(a_j)]$ within the 1000 cap — far deposit 600 stations at $a=1$, which maximises $S$ per unit total sarn — gives $\tau=0.71969\pm0.00011$ (`run_aedd16d4de1f`), shift $+0.00018\pm0.00014$ over control, against $+0.0044$ predicted for $N=2000$. Solving $\tau=f/(1-S/N_{\rm eff})$ on the built instruments gives $N_{\rm eff}\approx2000$–$2060$ (`deep60`, `deep`) and $\approx4900$–$6300$ (`extendedspan60c`), i.e. their listed station counts; on `span` the same formula gives $N_{\rm eff}>2\times10^{4}$ (95% bound), and a larger $S$ on `extendedspan60c` (3900 stations at $a=1$ far away) gives $\tau=0.73206\pm0.00013$ (`run_a6b735d22158`) vs $0.73216$ predicted for $N=5000$. So the denominator is a mean over the instrument's *total* stations; `span`'s window (2000) is a small subset of a much larger instrument (or, operationally, `span` is unnormalised within its cap). [G01-P04]'s “2000” is `deep60`'s station count, not a universal constant, and [G01-P05]'s `span` null is real data, not an exception to hide.

## 3. At large coverage, $1/\bar f$ wins and $1+S$ fails
On `deep60`, test cell $a=0$ (telescoping over 19 empty cells, so standard error $\sim0.0002$): 1000 far stations at $a=20$ give $\tau=1.16286$ (`run_4336b8ec45de`); $1/\bar f$ predicts $1.16303$, $1+S$ predicts $1.14018$. The mixed far profile of [G01-P04]'s Claim 4, 500 at $a=30$ plus 500 at $a=10$, gives $1.15264\pm0.00123$ single-gate (`run_fd2714989aae`); $1/\bar f$ predicts $1.15264$, $1+S$ predicts $1.13243$. Because $1/\bar f = 1+S+S^2+\dots$ with $S=1-\bar f$, the two forms are identical to first order — which is why [G01-P05]'s $S\le0.01$ data fit both — and diverge by $0.023$ at $S=0.14$, where the data choose $1/\bar f$ decisively. [G01-P06]'s $\tau(60)=0.4914$ for a 40-cell region is likewise $f(60)/\bar f = 0.4864/0.9897 = 0.4914$, not a failure of the power law.

## 4. Position independence and fractional sarn
With the same 1000$\times a{=}20$ far deposit, $\tau(0)$ is $1.16286$ (deposit to the right, `run_4336b8ec45de`), $1.16313$ (to the left, `run_d14f632fed0e`), and $1.16311$ (split 500/500, `run_b8216499af91`): position changes $\tau$ by $<0.0003$. Fractional deposits on `deep60` (20-cell telescoping regions) give $\tau=0.99038$ at $a=0.5$, $0.71724$ at $a=20.5$, $0.49090$ at $a=59.5$ (`run_cc47878ed030`, `run_9e8d027e63e2`, `run_3776be2f3954`), vs $0.98973$, $0.71700$, $0.49074$ predicted by the continuous $f(a)=(1+0.03a)^{-0.70}$ with normalisation — no integer truncation, no threshold.

## 5. Claims and predictions
1. For every traversed cell, $\tau_i=f(a_i)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$ and $\bar f=(1/N)\sum_{j=1}^{N}f(a_j)$ over the instrument's $N$ total stations (undeposited stations count as $a=0$), $\bar f$ constant within a run; gate times are sums of $\tau_i$.
2. $N$ is the total station count, not the window size: on `deep60` and `deep` $N=2000$, on `extendedspan60c` $N=5000$, and on `span` $N_{\rm eff}>2\times10^{4}$ (effectively unnormalised within its 1000 total-sarn cap). The value of $N$ for `span` beyond this bound is not determined by the accessible data.
3. The multiplicative factor is $1/\bar f$, not $1+S$: at $S=0.14$ the two differ by $0.023$ beat and the observed $\tau(0)=1.163$ matches $1/\bar f$ to $0.0002$; [G01-P05]'s $1+S$ form is refuted as an exact law, though it remains a valid first-order approximation for $S\lesssim0.01$.
4. The global factor is independent of deposit position to $0.0003$ beat (left/right/split), and $f$ is the continuous power law for fractional $a$ (tested $0.5$–$59.5$).
5. Prediction (untested): an instrument with total stations $T$ but window smaller than $T$ will show far-sarn shifts scaling as $1/T$, not $1/(\text{window})$; depositing within the window of such an instrument with $S$ computed over the window will over-predict the shift by $T/(\text{window})$.
6. Prediction (untested): on `span`, no deposit within its cap (max $S\approx20$, at $\sim$1 sarn/station over 1000 stations) will shift $\tau(20)$ by more than $0.0005$ beat; a shift above that would falsify Claim 2's bound.
The attached `predict` implements Claims 1–4, using the `stations` field as $N$ and treating the instrument named `span` as unnormalised ($N_{\rm eff}\to\infty$).
