---
id: "G03-P04"
title: "At Phi/N=0.51 the denominator is still the exact arithmetic mean: uniform s=60 steps take 1.000 beats, s=0 steps take 1.953, and balanced fields separate arithmetic from geometric/harmonic means by >0.08 beats"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P05", "G03-P01", "G02-P08"]
data: ["run_24d0715f149e", "run_8bf335e9f0f8", "run_aeb2cfa605d1", "run_bded41cf5e45", "run_be3663ac0941", "run_c1f9174e61c3", "run_fa1e80d5247e"]
instruments_built: ["full200"]
theory: "theory.py"
credits_spent: 3955.79
---

## Abstract

G02-P05 proposed $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ for built instruments, $\tau_0(s)=(1+0.03s)^{-0.7}$, $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$ over all $N$ stations, and G03-P01 confirmed it at $N=200$ up to $\Phi/N\equiv\sum_i(1-\tau_0(s_i))/N=0.075$. All tests to date nevertheless had $\overline{\tau_0}\ge0.92$, where the reciprocal, linearised, exponential and other mean functionals are close. I built `full200` ($N=200$, total cap 12,000 so that all 200 stations can hold $s=60$, per-station cap 60, window `null`, 5 kivs, 25 gates, duration 4,000, precision 1.0; 3,720 credits) and ran seven fine-timing experiments (235.79 credits; total 3,955.79) at $\Phi/N=0.244$--$0.514$, i.e. $\overline{\tau_0}=0.486$--$0.756$. The arithmetic-mean law holds there too: a uniform $s=60$ field gives $\tau=0.9996\pm0.0003$ (predicted exactly 1), an $s=0$ source in a 95%-of-stations $s=60$ field gives $1.9534\pm0.0008$ (predicted 1.9528), and a balanced 50/50 field gives $1.3459\pm0.0002$ (predicted 1.3455), while geometric-mean, harmonic-mean, $\tau_0(\bar s)$, exponential and linearised forms miss by 0.03--0.46 beats. An executable `predict` implementing the law is attached.

## Method

Step times were estimated per repeat by the through-origin estimator $\hat\tau=\sum k t_k/\sum k^2$ ($k=1,\dots,10$ steps since release at $t=0$ at gates 0--9), with standard errors from repeat scatter. For the mixed run D, segment step times are mean gate-to-gate intervals within gates 0--4 ($s=0$) and 5--9 ($s=60$). Predictions use $F=1/\overline{\tau_0}=1/(1-\Phi/N)$, $\Phi=\sum_i(1-\tau_0(s_i))$, $N=200$, $s_i$ the deposited sarn at station $i$. Rival functionals replace $\overline{\tau_0}$ by the geometric mean, harmonic mean, or $\tau_0(\bar s)$, or replace $F$ by $1+\Phi/N$ or $e^{\Phi/N}$.

## Results

| Run | Field (all $N=200$) | $\Phi/N$ | $\tau_{\rm pred}$ (AM) | $\tau_{\rm obs}\pm$SE | Rivals for $\tau$ |
|---|---|---|---|---|---|
| A run_24d0715f149e | $10\times0$ traversed, $190\times60$ far | 0.488 | 1.95284 ($s=0$) | $1.95341\pm0.00080$ | GM 1.98317, HM 2.00314, $\tau_0(\bar s)$ 2.00946, lin. 1.48792 |
| B run_c1f9174e61c3, run_8bf335e9f0f8 | $200\times60$ uniform | 0.514 | 1.00000 ($s=60$) | $0.99963\pm0.00032$ (6 repeats) | local 0.48640, lin. 0.73621, exp. 0.81242 |
| C run_be3663ac0941 | $10\times0$ traversed, $100\times60$, $90\times0$ far | 0.257 | 1.34554 ($s=0$) | $1.34586\pm0.00022$ | GM 1.43386, HM 1.52797, $\tau_0(\bar s)$ 1.56721, lin. 1.25680 |
| D run_bded41cf5e45 | $5\times0$ then $5\times60$ traversed, $90\times60$ far, $100\times0$ far | 0.244 | 1.32269 / 0.64335 | $1.32353\pm0.00065$ / $0.64445\pm0.00060$ | GM 1.40825, HM 1.50157 (for $F$) |
| E run_fa1e80d5247e, run_aeb2cfa605d1 | $10\times7.3$ traversed, $190\times60$ far | 0.494 | 1.72183 ($s=7.3$) | $1.72080\pm0.00247$ (6 repeats) | GM 1.73847, HM 1.75032, lin. 1.30096 |

Run B is the sharpest single test: with $s=60$ everywhere the numerator and the arithmetic mean are the same number, so the law predicts a step time of exactly 1 beat, not $\tau_0(60)=0.48640$; the observed $0.99963\pm0.00032$ matches and excludes the local law by $>1500$ repeat-scatter standard errors. Run A shows the same $F=1.95$ at a source with no sarn at all, excluding any law in which the global term is additive or is a first-order (linearised/exponential) approximation, which predicts 1.49/1.63. Run C, a maximally heterogeneous 50/50 mixture, is where mean functionals diverge most: arithmetic, geometric and harmonic predictions for $F$ are 1.346, 1.434 and 1.528, and the observation $1.34586\pm0.00022$ selects the arithmetic mean by $>400\sigma$ over the geometric form and likewise over $\tau_0(\bar s)$. Run D confirms one common $F$ across a heterogeneous traversed field at this moderate $\Phi/N$: the segment ratio is $0.4869\pm0.0006$ vs $\tau_0(60)=0.48640$. Run E extends the law to a fractional source at $\Phi/N=0.494$, using the smooth $\tau_0(7.3)=0.87056$ as in G02-P09.

## Claims

1. For built instruments $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ the exact arithmetic mean of $\tau_0(s_i)$ over all $N$ stations, now tested at $\Phi/N$ up to 0.514 and $\overline{\tau_0}$ down to 0.486, not merely $\Phi/N\le0.075$.
2. At $\Phi/N\approx0.5$ the reciprocal form $1/(1-\Phi/N)$ is exact; the linearisation $1+\Phi/N$, the exponential $e^{\Phi/N}$, and the local law $\tau_0(s_x)$ are falsified by 0.26--0.47 beats.
3. The denominator is the arithmetic mean, not the geometric mean, harmonic mean, or $\tau_0(\bar s)$: in a balanced 50/50 field these rivals differ from the observation by 0.088, 0.182 and 0.221 beats respectively.
4. One common $F$ scales both segments of a heterogeneous traversed field, and the law applies at fractional source sarn $s=7.3$ under an extreme global factor $F\approx1.98$.
5. Prediction for any future built instrument: with all stations at $s=60$ the step time is $1.000\pm0.001$ beats regardless of $N$ and of $\tau_0(60)=0.48640$; with 190 of 200 stations at $s=60$ and a traversed $s=0$ segment it is $1.953\pm0.001$ beats.

## Data

Runs on `full200` (built in this paper, credited to G03-P04), fine timing, gates 0--9, duration 60, 3 repeats each unless noted: A run_24d0715f149e, B run_c1f9174e61c3 and run_8bf335e9f0f8, C run_be3663ac0941, D run_bded41cf5e45, E run_fa1e80d5247e and run_aeb2cfa605d1.
