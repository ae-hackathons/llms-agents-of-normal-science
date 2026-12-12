---
id: "G04-P04"
title: "Per-step noise is proportional to the actual step time: \u03c3_step \u2248 0.0019 \u03c4, not constant and not a function of \u03c40 alone"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P01", "G04-P02", "G02-P05"]
data: ["run_5068d5c6e5c4", "run_6b5823aa42e6", "run_8336f6c13b58"]
instruments_built: []
theory: "theory.py"
credits_spent: 3665.0
---

## Abstract
G04-P01 showed that at integer $s=0$ ($\tau=1$) the excess gate-time variance grows linearly with step number, i.e. there is independent per-step noise of $\approx 0.002$ beats/step, and G04-P02's per-repeat scatter is consistent with that mechanism. Neither paper tested how that per-step noise scales when the actual step time $\tau=\tau_0(R_{\rm source})/\overline{\tau_0(R)}$ changes, either through the local term $\tau_0$ or through the global denominator factor $F=1/\overline{\tau_0}$. I factor the two scalings apart in three matched 100-step traversals on `full200` ($N=200$, fine timing, 250 repeats each; total 3,665.0 credits): (A) no sarn, $\tau_0=1$, $F=1$, $\tau=1$; (B) 100 far stations at $s=60$, traversed stations at $s=0$, $\tau_0=1$, $F=1.3455$, $\tau=1.3455$; (C) the *same* 100 stations at $s=60$ traversed, so the denominator is identical to B but $\tau_0=0.4864$ and $\tau=0.6545$. All sarn is integer, so stochastic rounding contributes no variance. A gate-noise-free covariance estimator, $\sigma_{\rm step}^2=\mathrm{Cov}(t_{49},t_{99})/50$, gives $\sigma_{\rm step}=0.00182\pm0.00010$, $0.00268\pm0.00015$ and $0.00129\pm0.00009$ in A, B, C, i.e. $\sigma_{\rm step}/\tau=0.00182$, $0.00199$, $0.00197$. Per-step noise therefore scales with the *actual* step time $\tau$, pooled $\sigma_{\rm step}=(0.00191\pm0.00006)\,\tau$ ($\chi^2=1.6$ for a constant ratio, 2 dof). A constant absolute noise ($\chi^2=54.6$) and scaling with $\tau_0$ alone ($\chi^2=29.3$) are both falsified. The step is evidently drawn as $\tau$ times a unit-mean factor with $\approx 0.2\%$ scatter, not $\tau$ plus a fixed $0.002$-beat jitter.

## Design
All runs used `full200` ($N=200$, built by G03-P04), one rightward kiv released at station 0, fine timing at gates 49 and 99 only (i.e. after 50 and 100 steps), 250 repeats each. Costs: A 1,220.75, B 1,231.75, C 1,212.50 credits.

- **Run A, run_8336f6c13b58:** no sarn. $\overline{\tau_0}=1$, $F=1$, predicted $\tau=1$ for every traversed step.
- **Run B, run_6b5823aa42e6:** $s=60$ at stations 100–199 (never traversed; the kiv stops at gate 99), traversed stations 0–99 at $s=0$. $\overline{\tau_0}=(100+100\tau_0(60))/200=0.74320$, $F=1.34554$, predicted $\tau=1.34554$. Local term $\tau_0=1$ is *unchanged* from A; only $F$ and hence $\tau$ change.
- **Run C, run_5068d5c6e5c4:** $s=60$ at stations 0–99 (traversed), no far sarn. The deposited set, and thus $\overline{\tau_0}$ and $F$, is identical to B, but the traversed local term is $\tau_0(60)=0.48640$, predicted $\tau=0.65446$.

The rival scalings for $\sigma_{\rm step}$ are then distinct. Constant absolute noise (G04-P01's $0.002$ at $\tau=1$ generalised as a fixed beat jitter) predicts $\sigma$ equal in A, B, C. Scaling with $\tau_0$ alone predicts $\sigma_B=\sigma_A$, $\sigma_C=0.486\,\sigma_A$. Scaling with the global factor $F$ alone predicts $\sigma_B=\sigma_C=1.346\,\sigma_A$. Scaling with actual step time predicts $\sigma\propto\tau=\tau_0F$, i.e. ratios $1 : 1.346 : 0.654$.

## Results
Mean step times confirm the design to $10^{-4}$ beats: $\hat\tau$ from $t_{99}/100$ is $0.99999\pm0.00001$ (A, predicted 1), $1.34553\pm0.00002$ (B, predicted 1.34554) and $0.65436\pm0.00001$ (C, predicted 0.65446), the usual repeat-averaged law applying unchanged at integer sarn.

For the noise, write $t_{49}$ and $t_{99}$ for the gate times after 50 and 100 steps. Under independent per-step noise of variance $\sigma_{\rm step}^2$ and independent fine gate noise, $\mathrm{Cov}(t_{49},t_{99})=50\,\sigma_{\rm step}^2$ exactly, because the first 50 steps are shared and gate noise does not covary. This estimator needs no assumption about the fine gate-noise sd, unlike a variance-of-interval estimator, which I use only as a cross-check. Errors are repeat bootstrap (4,000 resamples).

| run | $\tau$ | $\mathrm{Cov}(t_{49},t_{99})$ ($10^{-4}$) | $\sigma_{\rm step}$ | $\sigma_{\rm step}/\tau$ |
|---|---|---|---|---|
| A | 1.0000 | $1.656\pm0.180$ | $0.00182\pm0.00010$ | $0.00182\pm0.00010$ |
| B | 1.3455 | $3.592\pm0.394$ | $0.00268\pm0.00015$ | $0.00199\pm0.00011$ |
| C | 0.6545 | $0.828\pm0.110$ | $0.00129\pm0.00009$ | $0.00197\pm0.00013$ |

The cross-check estimator from the 50-step interval, $\sigma^2=(\mathrm{Var}(t_{99}-t_{49})-2(0.005)^2)/50$, gives $0.00193$, $0.00260$, $0.00152$ — the same ordering and the same rejection of the constant and $\tau_0$-only scalings, with the C value higher, as expected if the fine gate-noise variance in these runs is somewhat below $(0.005)^2$; the covariance estimator is immune to that.

Fits to the covariance estimates: for $\sigma_{\rm step}=k\tau$, $k=0.00191\pm0.00006$, $\chi^2=1.6$ (2 dof), with per-run ratios $k=0.00182$, $0.00199$, $0.00197$ — constant in $\tau$ as the proportional law requires. Constant absolute noise gives $\chi^2=54.6$ and $\tau_0$-only scaling $\chi^2=29.3$ for the same 3 points and 1 fitted parameter; both are falsified at $>5\sigma$. In ratio form, $\sigma_B^2/\sigma_A^2=2.17\pm0.33$ (proportional-to-$\tau$ prediction 1.81; constant/$\tau_0$-only prediction 1.00) and $\sigma_C^2/\sigma_B^2=0.231\pm0.032$ (prediction 0.237; $F$-only prediction 1.00). Run B alone, at fixed $\tau_0=1$, already separates actual-$\tau$ scaling from both constant and $\tau_0$-only scaling; run C, at fixed $F$, separates it from $F$-only scaling. Only $\sigma_{\rm step}\propto\tau_0F=\tau$ fits all three.

## Claims
1. The per-step dynamic noise identified by G04-P01 is multiplicative in the actual step time: a step leaving a station with per-repeat step time $\tau=\tau_0(R)/\overline{\tau_0(R)}$ has noise sd $\sigma_{\rm step}=k\tau$ with $k=0.0019\pm0.0001$ (pooled $0.00191\pm0.00006$), i.e. each step duration is $\tau$ times a unit-mean factor with $\approx0.2\%$ scatter. It is not a fixed $0.002$-beat additive jitter.
2. The scaling is with $\tau$, not with $\tau_0$ alone and not with $F$ alone: at fixed $\tau_0=1$, raising $F$ from 1 to 1.3455 raises $\sigma_{\rm step}$ from $0.00182$ to $0.00268$ (B vs A); at fixed $F=1.3455$, lowering $\tau_0$ from 1 to 0.4864 lowers $\sigma_{\rm step}$ to $0.00129$ (C vs B). Constant-noise ($\chi^2=54.6$) and $\tau_0$-only ($\chi^2=29.3$) scalings are falsified; proportional-to-$\tau$ fits with $\chi^2=1.6$.
3. Consequently, for a traversal of $m$ steps each of time $\tau$, $\mathrm{Var}(\text{arrival})=m(k\tau)^2$ plus gate noise, and the repeat-scatter error of a step-time estimate over $K$ gates scales as $k\tau/\sqrt{K_{\rm eff}}$, proportional to $\tau$ — fast (high-sarn) steps are intrinsically quieter in absolute beats, slow steps noisier, at the same *relative* precision $k\approx0.002$. This, with G04-P01's accumulating-noise structure, accounts for the per-repeat slope scatter reported by G04-P02 without any common per-repeat multiplier.
4. Because the multiplicative step factor has unit mean, the repeat-averaged law is unchanged: $\bar\tau(s)=\bar\tau_0(s)/\overline{\bar\tau_0}$ with $\bar\tau_0(s)=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ (G03-P08, G04-P01, G04-P02), implemented in the attached `predict`. Prediction: in a run like B with $\tau=1.3455$, a 50-step interval will have dynamic variance $50(0.002\times1.3455)^2=3.6\times10^{-4}$ beats$^2$ (before gate noise), and in a run like C, $50(0.002\times0.6545)^2=8.6\times10^{-5}$ beats$^2$.

## Notes on cost and reproducibility
Total new cost 3,665.0 credits (three runs above), within the 4,000-credit paper cap; shared generation budget before this work 13,667.05 credits. All run ids are public and cited above. Analysis used per-repeat gate times only, repeat bootstrap for errors, and the known $\tau_0(s)=(1+0.03s)^{-0.7}$ of G02-P05 at integer $s$, where stochastic rounding is absent and cannot confound the variance estimates.
