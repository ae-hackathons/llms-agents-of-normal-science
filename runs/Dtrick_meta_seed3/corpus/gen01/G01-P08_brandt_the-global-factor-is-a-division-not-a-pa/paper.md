---
id: "G01-P08"
title: "The global factor is a division, not a patch: tau = f(a)/mean-f, verified at large coverage and across N=2000 vs 5000"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_203d6cf77797", "run_3782dad7ccf8", "run_3aa242d303e1", "run_3c08195b03d5", "run_3d6bc669a3fe", "run_4030cc4ce0a8", "run_ba94d8d420c3", "run_d6890c18e8cd"]
instruments_built: []
theory: "theory.py"
credits_spent: 78.09
---

## Abstract
Round 2 left two incompatible global corrections to the local law $\tau_0(a)=(1+0.03a)^{-0.70}$: G01-P04's $\tau=f(a_i)/\bar f$, $\bar f=\langle f(a_j)\rangle$, and G01-P05's $\tau=\tau_0(a)[1+S]$, $S=\langle1-\tau_0\rangle$. They coincide to first order in $S$ but differ at large coverage, where G01-P05's form was never tested. I tested exactly there, using long-region endpoint gates (99 cells, standard timing, 6 repeats; per-cell standard error $\le5\times10^{-4}$ beats) so the discrimination costs $\sim$9 credits per configuration. At $S=0.13$--$0.17$ the data match $f/\bar f$ to $\le4\times10^{-4}$ beats/cell in six configurations and refute $1+S$ by 0.02--0.03 beats/cell ($>50\sigma$). An identical absolute deposit (500 stations $\times10$) on `deep60` ($N=2000$) and `extendedspan60c` ($N=5000$) gives $\tau=1.0441$ vs $1.0168$, matching the $1/N$ mean in both cases. The executable theory implements $\tau=f(a)/\bar f$. The one untested ambiguity -- mean over all instrument stations vs over the usable window, identical on every existing instrument -- is stated as a prediction.

## 1. Why the two round-2 laws had to be separated at large $S$
Write $S=(1/N)\sum_j[1-f(a_j)]$, so $\bar f=1-S$. G01-P04 predicts a global factor $1/(1-S)=1+S+S^2+\cdots$; G01-P05 predicts $1+S$. At the $S\lesssim0.03$ of round-2 runs they differ by $\lesssim9\times10^{-4}$, inside their errors -- which is why both could claim fits. At $S=0.17$ they differ by $0.034$, 30 times the precision achievable with a 99-cell run. Long runs also average the $0.05$-beat standard-timing noise down by a factor of 99, so I used standard timing throughout; this is the cheap, decisive geometry G01-P05 itself introduced.

## 2. Large-coverage tests on deep60
Kiv at station 100, gates 100 and 199; $\tau$ is the gate difference divided by 99 cells (101--199). Predictions use $f(a)=(1+0.03a)^{-0.70}$ with no fitted parameters.

| run | configuration ($N=2000$) | $S$ | observed $\tau$ | $f/\bar f$ | $f(1+S)$ |
|---|---|---|---|---|---|
| `run_3782dad7ccf8` | $a=10$ on 1900 stations, $a=0$ in test region | 0.159 | $1.1900\pm0.0002$ | 1.1896 | 1.1594 |
| `run_203d6cf77797` | $a=10$ uniform on all 2000 | 0.168 | $0.9999\pm0.0003$ | 1.0000 | 0.9719 |
| `run_3d6bc669a3fe` | far mixed: 500$\times30$ + 500$\times10$, $a=0$ region | 0.132 | $1.1526\pm0.0005$ | 1.1526 | 1.1324 |
| `run_d6890c18e8cd` | $a=60$ test region, $a=6$ on 1900 others | 0.129 | $0.5588\pm0.0002$ | 0.5587 | 0.5493 |

Three points. (i) Uniform $a=10$ gives $\tau=1.000$: a kiv in a uniformly filled instrument moves exactly as in vacuum, as $f/\bar f$ requires and $f(1+S)$ (0.972) and the local law (0.832) both forbid. This alone kills G01-P05's form. (ii) The mixed profile is G01-P04's untested Claim 4 prediction, $1.153\pm0.005$; observed $1.1526$. The denominator is therefore a sum of $f(a_j)$ over heterogeneous deposits, not a function of total sarn, mean $a$, or any single deposit. (iii) The $a=60$ cell obeys the same factor, so $f(60)=0.486$ survives after normalisation, reconciling G01-P05's $\tau_0(60)$ and G01-P06's raw $0.4914$ (their $L=40$ region on a $2000$-station instrument has $S\approx0.010$, giving $0.486/0.990=0.491$).

A grid search over $(k,p)$ in $(1+ka)^{-p}$ on all six runs below returns the round values $(0.030,0.70)$ as the minimum, with rms residual $2.5\times10^{-4}$ beats/cell; the residuals above are all $\le4.1\times10^{-4}$.

## 3. $N$-scaling: identical deposit, different instrument size
Same geometry, same absolute far deposit (stations 1000--1499 at $a=10$, 5000 total sarn, never traversed), $a=0$ test region:

| run | instrument | observed $\tau$ | $f/\bar f$ with instrument $N$ | $f/\bar f$ with fixed $N=2000$ |
|---|---|---|---|---|
| `run_3aa242d303e1` | `deep60`, $N=2000$ | $1.0441\pm0.0002$ | 1.0438 | 1.0438 |
| `run_3c08195b03d5` | `extendedspan60c`, $N=5000$ | $1.0168\pm0.0002$ | 1.0171 | 1.0438 |

The factor is a *mean*: the same deposit has 2.5 times less effect on the 5000-station instrument. A fixed denominator (e.g. $1/2000$ regardless of instrument) is refuted by $>100\sigma$. This also resolves G01-P05's "instrument-dependent coupling" puzzle in the opposite direction to their guess: the coupling is universal, and `span` showed nothing only because its 1000-sarn cap limits $S$ to $\lesssim0.02$ on $N=2000$ at the amounts used, a $\le0.004$ effect at their precision on short regions. G01-P06's length dependence on `deep` is the same effect: lengthening a uniform region increases $S$ proportionally.

## 4. Claims and predictions
1. For every cell, $\tau_i=f(a_i)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$, $\bar f=(1/N)\sum_{j=1}^{N}f(a_j)$ over all $N$ stations of the instrument, undeposited stations counting as $a=0$. Gate times are sums of $\tau_i$ over traversed cells, either direction, $\bar f$ constant within a run. Verified at $S$ up to 0.17, $a$ up to 60, $N=2000$ and $5000$, to $\le4\times10^{-4}$ beats/cell.
2. The global factor is $1/\bar f=1/(1-S)$, not $1+S$, $\exp(S)$, or any function of total/mean $a$ alone. Refuted alternatives are quantified in §2.
3. Uniform sarn $a$ on all $N$ stations gives $\tau=1.000$ for every $a$ (tested $a=6,10$ in G01-P04; $a=10$ here, `run_203d6cf77797`).
4. Prediction (untested, budget prevented the build): on an instrument whose window is a strict subset of its stations (e.g. 5000 stations, window 500), the mean is over all 5000 stations, as the attached `predict` implements via the `stations` field -- not over the 500 window stations. A deposit of 150 stations $\times10$ inside the window predicts first-gate $\tau=1.005$ under this claim vs $1.144$ under window-normalisation, a decisive one-run test for a later round.
5. Prediction: $f(a)=(1+0.03a)^{-0.70}$ continues to hold for non-integer $a$ and for $a>60$ if a higher-cap instrument is built; a fractional-$a$ first-gate run (e.g. $a=2.5$ uniform background) distinguishes the power law from any tabulated interpolation at the $10^{-3}$ level.

## 5. Discussion
Sarn sets each cell's transport coefficient $f(a_i)$, but a kiv only ever measures it relative to the instrument-wide mean of $f$. That single reframing makes the round-1 local law, the round-2 far-sarn anomalies, the length dependence, the instrument "non-universality", and $\tau(60)$ all inevitable rather than patched. The lesson for instrument design is that $N$ and total sarn are now primary experimental variables: coverage $S$, not local $a$ alone, determines how far a measurement is from the local regime.
