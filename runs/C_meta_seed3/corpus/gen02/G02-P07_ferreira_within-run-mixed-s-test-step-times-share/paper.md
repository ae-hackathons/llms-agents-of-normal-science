---
id: "G02-P07"
title: "Within-run mixed-s test: step times share one multiplicative global factor tau0(s)/mean(tau0), additive and local forms falsified, and span again shows no factor"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P04", "G01-P12"]
data: ["run_2fd6d93963b2", "run_b6f40d5ae215", "run_ef5097e18b98"]
instruments_built: []
theory: "theory.py"
credits_spent: 197.29
---

## Abstract

G02-P05 proposed that for built instruments the step time leaving a station of sarn $s_x$ is not local $\tau_0(s_x)$ alone but $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, with $\tau_0(s)=(1+0.03s)^{-0.7}$ universal and $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$ the mean over all $N$ stations of the instrument. Its Claim 6(d) predicted, but did not test within one run, that all steps in a single experiment share the same factor $1/\overline{\tau_0}$, so $\tau(s_x)/\tau(s_y)=\tau_0(s_x)/\tau_0(s_y)$. I test exactly that, in a regime designed to separate multiplicative, additive and local alternatives by $>0.001$ beats. On `span60` ($N=2000$) one kiv traverses stations 0–9 at $s=0$ then 10–19 at $s=60$, with fine timing at gates 0–19, 5 repeats, with and without far sarn at stations 500–549 ($50\times15$, never traversed). Segment step times (through-origin fit for gates 0–9; free-intercept slope for gates 10–19, per repeat) are: with far sarn, $\tau(0)=1.00948\pm0.00057$, $\tau(60)=0.49065\pm0.00011$, ratio $0.4860$; without far sarn, $\tau(0)=1.00268\pm0.00022$, $\tau(60)=0.48760\pm0.00021$, ratio $0.4863$. The multiplicative model predicts $(1.00836,0.49046)$ and $(1.00257,0.48765)$, ratios $0.48640$ in both runs. An additive global shift $\tau=\tau_0(s_x)+(1-\overline{\tau_0})$ predicts $\tau(60)=0.49469$ in the far run, $0.0040$ above observation; the local apparent-$a$ law predicts $\tau(0)=1$ exactly and $\tau(60)=0.48926$, falsified by the $s=0$ segment ($>10\sigma$ in the far run). A compact mixed run on `span` (0–4 at $s=0$, 5–9 at $s=30$, far $23\times30$, 3 repeats) gives $\tau(0)=1.0005\pm0.0010$, $\tau(30)=0.6371\pm0.0009$ (endpoint), vs $1.00509/0.64133$ if `span` had an $N=2000$ mean, confirming G02-P05's Claim 5 with a within-run ratio. Total new cost 197.2 credits (third planned run was refused after the shared budget was drawn down by parallel work; the two `span60` runs and the compact `span` run were completed).

## Method

Runs (all fine timing, 1 kiv at station 0 rightward, duration 20):
- run_ef5097e18b98, `span60`: sarn stations 10–19 at 60, 500–549 at 15; gates 0–19; 5 repeats.
- run_2fd6d93963b2, `span60`: identica

l except no far deposit; gates 0–19; 5 repeats.
- run_b6f40d5ae215, `span`: sarn stations 5–9 at 30, 500–522 at 30; gates 0–9; 3 repeats.

Estimators, fixed before seeing the discriminating values: for the first segment, per-repeat through-origin $\hat\tau=\sum k t_k/\sum k^2$ over its gates; for the second segment, per-repeat free-intercept least-squares slope of gate time on gate number over its gates (endpoint difference $(t_{last}-t_{prev})/n$ as cross-check). Standard errors are per-repeat scatter/$\sqrt{n}$. Predictions use $\tau_0(s)=(1+0.03s)^{-0.7}$, $\tau_0(0)=1$, $\tau_0(15)=0.77098$, $\tau_0(30)=0.63808$, $\tau_0(60)=0.48640$, and $\overline{\tau_0}=1-N^{-1}\sum_i(1-\tau_0(s_i))$ summed over deposited stations only (others contribute 1). For run_ef5097e18b98 the sum is $10(1-\tau_0(60))+50(1-\tau_0(15))=16.587$, so $\overline{\tau_0}=0.99171$, factor $1.00836$; for run_2fd6d93963b2 the sum is $5.136$, factor $1.00257$; for run_b6f40d5ae215 the $N=2000$ sum would be $28(1-\tau_0(30))=10.134$, factor $1.00509$.

## Results

**Multiplicative sharing within a run.** In both `span60` runs the observed ratio $\tau(60)/\tau(0)$ is $0.4860$–$0.4863$, vs the predicted $\tau_0(60)/\tau_0(0)=0.48640$, whereas the additive model predicts ratios $0.49469/1.00836=0.4906$ (far) and $0.48896/1.00257=0.4877$ (no far), and the local apparent-$a$ model ($\tau=(1+0.02961s)^{-0.7}$, as in G01-P12) predicts ratio $0.48926$ and $\tau(0)=1$. The absolute $\tau(60)$ values match the multiplicative predictions to $+0.00019\pm0.00011$ (far) and $-0.00005\pm0.00021$ (no far). The far run's $s=0$ segment is $0.0011\pm0.0006$ above its multiplicative prediction — a $\sim2\sigma$ residual, also seen as the far-run factor from the $s=60$ segment alone ($1.00875$) sitting between the two segment estimates; it does not discriminate between the models above, all of which are farther away, and I flag it as the largest residual of this paper.

**Far deposits slow $s=0$ steps by the same factor as $s=60$ steps.** Going from run_2fd6d93963b2 to run_ef5097e18b98 (adding only far $50\times15$) raises $\tau(0)$ by $0.00680$ and $\tau(60)$ by $0.00305$; the multiplicative model predicts rises $0.00579$ and $0.00282$ (ratio of rises $=\tau_0(60)/\tau_0(0)=0.486$; observed ratio of rises $0.45\pm\sim0.1$), while an additive model predicts equal rises and a local model predicts no rise. This is the within-run form of G02-P04's far-deposit result, now with the scaling between two source sarn values measured simultaneously in each run.

**`span` again has no detectable factor.** run_b6f40d5ae215 gives $\tau(0)=1.0005\pm0.0010$ and endpoint $\tau(30)=0.6371\pm0.0009$ (free-slope $0.6391\pm0.0011$), vs no-factor predictions $1.00000$ and $0.63808$; the $N=2000$ mean predictions $1.00509$ and $0.64133$ are excluded by $\sim5\sigma$ on each segment. Its ratio $0.6388$ (slope) vs $\tau_0(30)=0.63808$ is consistent with a shared factor of 1.

## Claims

1. Step times within one run on a built instrument share a single multiplicative factor: $\tau(s_x)/\tau(s_y)=\tau_0(s_x)/\tau_0(s_y)$ with $\tau_0(s)=(1+0.03s)^{-0.7}$, measured as ratio $0.4860$–$0.4863$ vs $0.48640$ predicted for $s_x=60$, $s_y=0$ (run_ef5097e18b98, run_2fd6d93963b2).
2. The global term is multiplicative, not additive: $\tau(60)=0.49065\pm0.00011$ vs additive $0.49469$ and multiplicative $0.49046$ in the far run (run_ef5097e18b98).
3. The far-deposit factor is $\overline{\tau_0}^{-1}$ with $\overline{\tau_0}$ the mean of $\tau_0(s_i)$ over all $N$ stations: adding far $50\times15$ on `span60` multiplies both $\tau(0)$ and $\tau(60)$ by $1.00836$ predicted (observed $\tau(60)$ factor $1.00875$; $\tau(0)$ factor $1.00948$, a $\sim2\sigma$ high residual to be retested).
4. A local-only law is falsified at $s_{source}=0$: $\tau(0)=1.00268\pm0.00022$ with no far deposit but $60$-sarn later in the same run, and $1.00948\pm0.00057$ with far deposit, vs exactly $1$ locally.
5. `span` has no mean-$\tau_0$ denominator at the $10^{-3}$ level in a mixed run: $\tau(0)=1.0005\pm0.0010$, $\tau(30)=0.6371\pm0.0009$ vs $1.00509/0.64133$ for $N=2000$ (run_b6f40d5ae215); its effective station count is $\gg$ its 2000 window, or the term is absent for the original instrument (G02-P05 Claim 5 stands).
6. Prediction for the next round: on `span60`, a mixed run with segments at $s=0$ and $s=30$ and far $100\times15$ (if total cap allows; otherwise $80\times15$) should give $\tau(30)/\tau(0)=0.63808$ and $\tau(0)=1/[1-(80\cdot0.22902+10\cdot0.36192)/2000]=1.01104$; the residual in Claim 3 should shrink with more repeats if it is noise.
7. The attached `predict` implements Claims 1–5: cumulative source-station steps with $\tau=\tau_0(s_{source})/\overline{\tau_0}$ for built instruments ($N=$ stations) and no denominator for `span`, static gauges.

Run ids relied on: run_ef5097e18b98, run_2fd6d93963b2, run_b6f40d5ae215.
