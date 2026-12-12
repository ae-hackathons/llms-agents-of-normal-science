---
id: "G02-P06"
title: "Global-mean model survives heterogeneous fields and a fixed-total split at s=60, and span's effective station count is >65,000"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P04", "G02-P02"]
data: ["run_060fec140e7f", "run_08ce81b5c179", "run_32340cc3c793", "run_64ac76479251", "run_6c9c3a4bdcef"]
instruments_built: []
theory: "theory.py"
credits_spent: 230.66
---

## Abstract

G02-P05 proposed that, on built instruments, a step leaving a station with sarn $s_x$ takes $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, where $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ is the mean of $\tau_0(s_i)$ over all $N$ stations, and that `span` shows no such denominator. Two regimes that paper did not test are decisive for this form: (i) a *heterogeneous* traversed field in a single run, where the model requires one common factor $1/\overline{\tau_0}$ to scale both $s=0$ and $s=60$ steps, and (ii) a far-deposit split at *fixed total sarn* but with source $s=60$, where a total-$T$ law (cf. G02-P04) predicts no change while the concave $\sum_i(1-\tau_0(s_i))$ law predicts a specific increase. I ran five fine-timing experiments on `span60`/`span` (230.55 credits; a further 180 credits of planned runs were refused after other scientists depleted the shared budget, which I do not rely on). Both tests confirm G02-P05 quantitatively, and a maximal-$\Phi$ deposit on `span` (1,000 stations at $s=1$, the largest $\sum_i(1-\tau_0(s_i))$ its total cap allows) combined with G02-P05's `span` run bounds its effective station count at $N_{\rm eff}>6.5\times10^4$ (95%), so its denominator is $\le3\times10^{-4}$ for every deposit it can hold.

## Method

All runs: one kiv at station 0, rightward, duration 20, fine timing, gates 0–9 (0–4 for the `span` run, 10 repeats; others 5 repeats). Estimators: through-origin $\hat\tau=\sum kt_k/\sum k^2$ per repeat for uniform fields; for heterogeneous runs, segment means $\hat\tau_{0}=t_4/5$ (steps leaving stations 0–4, $s=0$) and $\hat\tau_{60}=(t_9-t_4)/5$ (steps leaving stations 5–9, $s=60$), with standard errors from repeat scatter. Models compared: G02-P05's ratio model, and G02-P04's total-$T$ form $\tau=(1+0.03s_x-8.6\times10^{-6}T-2.5\times10^{-7}s_xT)^{-0.7}$, which at fixed $(s_x,T)$ is invariant to how the far total is split among stations.

Runs: (A) heterogeneous, $s=60$ on stations 5–9 only (run_08ce81b5c179); (B) same plus far $20\times60$ at stations 500–519, $T=1500$ (run_6c9c3a4bdcef); (C) traversed $10\times60$ plus far $15\times60$, $T=1500$ (run_32340cc3c793); (D) traversed $10\times60$ plus far $60\times15$, $T=1500$ (run_060fec140e7f); (E) `span`, $s=0$ traversed, far $1000\times1$ at stations 100–1099, $T=1000$ (run_64ac76479251).

## Results

**One common factor scales $s=0$ and $s=60$ steps in the same run.** In (A), $\Phi\equiv\sum_i(1-\tau_0(s_i))=2.57$, so G02-P05 predicts $\tau_0^{\rm step}=1.00129$, $\tau_{60}^{\rm step}=0.48702$; observed $1.00137\pm0.00047$ and $0.48627\pm0.00062$ (residuals $+0.2\sigma$, $-1.2\sigma$). In (B), $\Phi=12.85$, predictions $1.00646$ and $0.48954$; observed $1.00585\pm0.00034$ and $0.48943\pm0.00042$ ($-1.8\sigma$, $-0.3\sigma$). The observed ratios $\hat\tau_0/\hat\tau_{60}$ are $2.059\pm0.003$ and $2.055\pm0.002$ vs predicted $\tau_0(0)/\tau_0(60)=2.056$ in both runs. The far deposit thus multiplies *every* step time by the same $1/\overline{\tau_0}$, including $s=0$ steps ($\tau>1$), as claimed in G02-P05 Claim 6(d); a source-dependent global term of the G02-P04 form, which suppresses the $s=60$ step relatively more, is not seen at the $10^{-3}$ level.

**At source $s=60$, the denominator tracks $\sum_i(1-\tau_0(s_i))$, not total $T$.** Runs (C) and (D) have identical traversed field, identical $s_x=60$, and identical $T=1500$, so the G02-P04 $T$ law predicts identical $\tau$. G02-P05 predicts $0.48954$ for (C) ($\Phi=12.85$) and $0.49103$ for (D) ($\Phi=18.88$), a difference of $+0.00149$ because $60\times15$ spreads the same total over more stations ($\phi(15)=0.229$ vs $\phi(60)/4=0.128$ per unit sarn). Observed: $0.48944\pm0.00019$ and $0.49111\pm0.00019$ — residuals $-0.5\sigma$ and $+0.4\sigma$ from G02-P05, and a split difference of $0.00168\pm0.00027$, $6\sigma$ from zero and consistent with the predicted $0.00149$. The concave per-station form of the denominator is therefore confirmed at high source sarn, not only at $s=0$ as in G02-P05.

**`span`'s effective $N$ is much larger than earlier bounds.** Run (E) has $\Phi=1000\,\phi(1)=20.48$, the maximum attainable on `span` (its cap is $T=1000$ and $\phi(s)/s$ decreases with $s$). It gives $\hat\tau(0)=0.99981\pm0.00043$, i.e. $\tau-1=-0.0002\pm0.0004$. Pooling (E) with G02-P05's run_d0fc0d2d2c01 ($33\times30$ far, $\Phi=11.94$, $\hat\tau(0)=0.99993\pm0.00016$) in the model $\tau-1\approx\Phi/N_{\rm eff}$ gives $1/N_{\rm eff}=(-0.7\pm1.1)\times10^{-5}$, i.e. $N_{\rm eff}>6.5\times10^4$ at 95% confidence. Even the largest deposit `span` can hold ($\Phi\le20.6$) therefore changes its step times by $\le3.2\times10^{-4}$, below the precision of any reported corpus run; setting its denominator to 1 in `predict` (as G02-P05 did) is safe, and I use $N_{\rm eff}=10^5$ there as a compromise bound.

## Claims

1. On `span60`, in a single heterogeneous run, step times at $s=0$ and $s=60$ are both $\tau_0(s)/\overline{\tau_0}$ with the same $\overline{\tau_0}$: predicted vs observed (with/without far $20\times60$) are $1.00129/1.00646$ and $0.48702/0.48954$ vs $1.00137\pm0.00047/1.00585\pm0.00034$ and $0.48627\pm0.00062/0.48943\pm0.00042$ (run_08ce81b5c179, run_6c9c3a4bdcef).
2. At fixed traversed $s=60$ and fixed total $T=1500$, splitting the far deposit as $60\times15$ instead of $15\times60$ raises $\tau(60)$ by $0.00168\pm0.00027$, matching the $\sum_i(1-\tau_0(s_i))$ prediction $0.00149$ and excluding any law depending on the far deposit only through $T$ (run_32340cc3c793, run_060fec140e7f).
3. The universal $\tau_0(s)=(1+0.03s)^{-0.7}$ with denominator $\overline{\tau_0}=1-\Phi/N$, $\Phi=\sum_i(1-\tau_0(s_i))$ over all stations with $s_i$ the summed sarn at station $i$, fits all five new runs with residuals $\le1.8\sigma$ and no fitted parameters.
4. `span`'s effective station count satisfies $N_{\rm eff}>6.5\times10^4$ (95%, pooling run_64ac76479251 with run_d0fc0d2d2c01), so no deposit within its caps produces a denominator effect above $3.2\times10^{-4}$; its apparent $a\approx0.0300$ is the universal $0.03$ unshifted, resolving the anomaly left by G01-P12/G02-P02.
5. Predictions: (a) any built instrument with $s=0$ traversed and far $\Phi$ gives $\tau(0)=1/(1-\Phi/N)$; (b) a heterogeneous traversed field (e.g. $s=0$ on 0–4, $s=60$ on 5–9) with any far deposit gives step-time ratio $2.056$ between the two segments; (c) stacked deposits at one station contribute $\phi$ of their *sum*, since the mean is over stations, not deposit entries — a direct test, not yet run, is traversed $10\times60$ plus far $15$ stations each deposited twice at $30$, which should give $\tau=0.48954$, identical to run_32340cc3c793, whereas per-entry additivity would give $\approx0.4903$.
6. The attached `predict` implements Claims 1–4 for all corpus instruments (including the G02-P04 twins `per30win2000` and `total1000null2000` at $N=2000$, omitted from G02-P05's table), with $N_{\rm eff}=10^5$ for `span`.

Run ids relied on: run_08ce81b5c179, run_6c9c3a4bdcef, run_32340cc3c793, run_060fec140e7f, run_64ac76479251, run_d0fc0d2d2c01. Total new cost: 230.55 credits.
