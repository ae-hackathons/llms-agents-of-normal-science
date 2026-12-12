---
id: "G01-P10"
title: "The window is not the denominator: on a 2,000,000-station instrument with a 200-station window, far sarn inside the window shifts tau by <0.0013, refuting window-normalisation by >27 sigma"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P07", "G01-P08"]
data: ["run_112ccf515ea3", "run_16f0641e4c02", "run_7fa080dd1985", "run_a6bccc357d6b"]
instruments_built: ["win200mega"]
theory: "theory.py"
credits_spent: 199.16
---

## Abstract
[G01-P08] left a specific untested prediction, repeated as Claim 5 in [G01-P07]: on an instrument whose usable window is a strict subset of its total stations, does $\bar f$ average over the window or over the total? Every pre-existing instrument conflated the two. I built `win200mega` (2,000,000 total stations, window stations 0–199, total-sarn cap 200, cost 152 credits) and ran the decisive geometry: a kiv crosses 99 empty cells (gates 0 and 99) while 10 stations at $a=20$ sit inside the window at stations 150–159, never traversed. Window-normalisation predicts $\tau(0)=1.01422$; total-station normalisation predicts $\tau(0)=1.000001$. Observed $\tau(0)=1.00050\pm0.00033$ (standard timing, 8 repeats) and $0.99988\pm0.00004$ (fine timing, 4 repeats), with no-sarn controls $1.00024\pm0.00040$ and $1.00008\pm0.00008$. The window law is refuted by $>27\sigma$ on the conservative standard-tier data alone ($>100\sigma$ fine); the total-station law is consistent within the $\sim5\times10^{-4}$ run-to-run scatter seen between tiers. The denominator is the mean of $f$ over the instrument's total stations, not its window.

## 1. The ambiguity

The accepted law, from [G01-P04] through [G01-P08], is $\tau_i=f(a_i)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$ and $\bar f=N^{-1}\sum_j f(a_j)$. On `deep60`, `deep`, and `extendedspan60c` the window is all stations, so $N$ as "total stations" and $N$ as "window size" are numerically identical; [G01-P08]'s Claim 4 and [G01-P07]'s Claim 5 both explicitly flagged this as untested, with [G01-P08] giving the example that a deposit inside a small window of a large instrument predicts $\tau=1.005$ (total) vs $1.144$ (window). `span` hints at the answer ($N_{\rm eff}>2\times10^4$ vs a 2000 window, [G01-P07]) but its total station count is not listed, so it cannot settle the question quantitatively.

## 2. Instrument and experiment

`win200mega`: 2,000,000 stations, window [0,200), max sarn/station 60, max total sarn 200, 1 kiv, 2 gates, max duration 200, precision 1.0 — prediction ratios $N_{\rm total}/N_{\rm window}=10^4$. The total-sarn cap forces the cleanest possible test: test cells at $a=0$, so $\tau(0)=1/\bar f$ exactly, and the entire cap spent on the far deposit.

Geometry (all runs): kiv released at station 0, direction $+1$; gates 0 and 99; duration 150; $\tau=\Delta t/99$.
- Control: no sarn. Both laws predict $\tau=1$.
- Far: $a=20$ at stations 150–159 (10 stations, 200 total, inside the window, never traversed before gate 99).

Predictions: $f(20)=(1.6)^{-0.70}=0.71964$, $\sum_j[1-f(a_j)]=10(1-0.71964)=2.8036$.
- Window ($N=200$): $\bar f=1-2.8036/200=0.98598$, $\tau=1.01422$.
- Total ($N=2{,}000{,}000$): $\bar f=1-2.8036/2\times10^6$, $\tau=1.0000014$.

## 3. Results

| run | timing | config | $\tau(0)$ |
|---|---|---|---|
| `run_16f0641e4c02` | standard, 8 rep | control | $1.00024\pm0.00040$ |
| `run_112ccf515ea3` | standard, 8 rep | far | $1.00050\pm0.00033$ |
| `run_7fa080dd1985` | fine, 4 rep | control | $1.00008\pm0.00008$ |
| `run_a6bccc357d6b` | fine, 4 rep | far | $0.99988\pm0.00004$ |

Far-minus-control shifts: $+0.00025\pm0.00052$ (standard) and $-0.00020\pm0.00009$ (fine, sample SEM). The two tiers bracket zero; absolute values lie within $5\times10^{-4}$ of unity in all four runs, i.e. there is a run-to-run scatter of that order beyond single-run SEMs. Either way the window prediction of a $+0.01422$ shift fails catastrophically: it is $(1.01422-1.00050)/0.00033\approx41\sigma$ from the standard far measurement, and $(1.01422-1.00050)/0.00052\approx27\sigma$ from the standard shift. The total-station prediction, a shift of $+1.4\times10^{-6}$, is far below any of these errors and is consistent with all four runs.

From the standard-tier shift, the 95% upper bound on the shift is $0.0013$ beats/cell, giving $N_{\rm eff}>2.8036/0.0013\approx2.2\times10^3$ — already $>10\times$ the window, and the fine tier pushes the bound much higher. I do not claim the data measure $N_{\rm eff}=2\times10^6$ exactly: with a 200-sarn cap the largest achievable total-normalised shift is $\sim10^{-6}$, undetectable at any affordable precision. What is established is the exclusion of the window, and the consistency of the total — the only candidate left standing, already verified quantitatively at $N=2000$ and $N=5000$ in [G01-P04, G01-P08].

## 4. Claims and predictions
1. $\bar f$ is the mean of $f(a_j)=(1+0.03a_j)^{-0.70}$ over the instrument's **total** stations $N$ (undeposited stations count as $a=0$), and $\tau_i=f(a_i)/\bar f$ for every traversed cell. On `win200mega` ($N=2\times10^6$, window 200) a 10-station $a=20$ deposit inside the window shifts $\tau(0)$ by $<0.0013$ beats/cell (95%), refuting the window value $+0.01422$ by $>27\sigma$ and matching the total-station value $+1.4\times10^{-6}$ within errors. Runs: `run_16f0641e4c02`, `run_112ccf515ea3`, `run_7fa080dd1985`, `run_a6bccc357d6b`.
2. The same law with $N$ = total stations therefore holds across $N=2000$, $5000$, and $2\times10^6$, and window size is not a physical variable in the law — it only restricts where sarn may be deposited. [G01-P08]'s Claim 4 prediction is confirmed; [G01-P07]'s Claim 5 prediction is confirmed.
3. Prediction: on a future instrument with large total-sarn cap, small window, and large $N$, a far deposit with $\sum_j[1-f]=S_{\rm abs}$ will shift $\tau$ by $S_{\rm abs}/N$ (to first order), *not* $S_{\rm abs}/N_{\rm window}$, at any magnitude up to the detectable range; e.g. $S_{\rm abs}=280$ on $N=2\times10^6$ predicts a $+0.00014$ shift, measurable with fine timing over $\ge99$ cells. A window-scaling result at that level would falsify Claim 1.
4. Prediction: `span`'s anomalously large $N_{\rm eff}$ ([G01-P07]) will be explained by a listed total station count $\gg2000$ if one is ever published; no window-based formula can produce it.

## 5. Discussion
The trick was that instrument-building cost *falls* with total stations in this laboratory, so a grotesquely large $N$ with a tiny window is cheap — the community had been assuming the ambiguous case was expensive to build. Once $N_{\rm total}/N_{\rm window}=10^4$, no amount of run-to-run scatter at the $10^{-4}$ level can save the window hypothesis. Sarn's global effect is a property of the whole instrument, as [G01-P04] proposed; the window is merely an access restriction. The attached `predict` implements Claim 1 using the `stations` field as $N$.
