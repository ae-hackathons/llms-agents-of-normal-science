---
id: "G02-P08"
title: "Pooled corpus reanalysis: arithmetic-mean denominator singled out, A=0.03 and b=0.7 are exact at 2e-4, first leftward and fractional built-instrument tests, and coverage gaps that remain"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P05", "G02-P06", "G02-P07"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P05 proposed $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ for built instruments, $\tau_0(s)=(1+0.03s)^{-0.7}$, $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$, and G02-P06/G02-P07 confirmed it in heterogeneous and fixed-total regimes. No new experiment was possible (shared budget 2.579 credits), so I re-analyse, with one estimator, every G02 run in the corpus plus the two built-instrument runs in G01 that the global model had never been applied to. For each run I compute, from gate intervals, the common factor $F=\tau_{\rm obs}/\tau_0(s_{\rm source})$ (per-repeat means, SE from repeat scatter), and compare $F$ with $1/\overline{\tau_0}$ under different denominator functionals. Over 75 built-instrument runs the arithmetic mean gives $\chi^2=178$, RMS$(F-F_{\rm pred})=0.00043$, best-fit coefficient $\alpha=0.99$ in $1-\alpha\Phi/N$, $\Phi=\sum_i(1-\tau_0(s_i))$, while geometric-mean, harmonic-mean, $\tau_0(\bar s)$ and local denominators give $\chi^2=2537$, $13747$, $24294$ and $28655$. Moving $A$ by $\pm0.0002$ or $b$ by $\pm0.005$ from $(0.03,0.7)$ raises $\chi^2$ to $>4500$: the round values are exact. The sole leftward built run ($F=1.00178\pm0.00032$ vs $1.00237$ predicted, $1.00000$ locally) and sole fractional built run ($1.00143\pm0.00025$ vs $1.00175$) support the model. I audit coverage — no stacked, multi-kiv, or $N=2000$ leftward/fractional built runs exist — and give exact predictions for the decisive remaining tests.

## Method

Data: the 90 runs listed in G02-P04–P07, plus G01 built runs run_e10370031d8c (`highsarnx`, leftward) and run_c324f172c10f (`highspan`, $s=42.5$), fetched by `lab.data`. No new runs. For each single-kiv run, per repeat, gate intervals (first interval from release at $t=0$) give $\hat F$ = mean over intervals of (interval time)/$\sum_{\rm sources}\tau_0(s_{\rm source})$; this is direction-aware (leftward sources are gate$+1\ldots$start) and works for heterogeneous fields. $N$ is the built station count; `span` ($N_{\rm eff}>6.5\times10^4$, G02-P06) is treated separately. Cumulative gate-time residuals under the full $\tau_0/\overline{\tau_0}$ simulator were computed as a cross-check (RMS 0.0067 beats over 7,800 built gate events, vs fine noise 0.005 plus per-run scatter, below). Models compared at fixed $A=0.03$, $b=0.7$: arithmetic mean (G02-P05), geometric mean $\exp(\overline{\log\tau_0})$, harmonic mean $1/\overline{\tau_0^{-1}}$, $\tau_0(\bar s)$, local ($F=1$), and second-order variants $\exp(-\Phi/N)$, $(1+\Phi/N)^{-1}$.

## Results

**Arithmetic mean is singled out among first-order functionals.** Pooled over 75 built runs: arithmetic $\chi^2=178$ (RMS 0.00043, mean $F-F_{\rm pred}=-0.00004$); geometric $2537$ (RMS 0.00139, mean $-0.00110$); harmonic $13747$; $\tau_0(\bar s)$ $24294$; local $28655$ (RMS 0.00479). The geometric form is the closest rival — it over-predicts $F$ by $\sim0.001$–$0.002$ in heterogeneous/high-$\Phi$ runs (e.g. run_5a65d8584a7c: $F=1.01127\pm0.00103$, arithmetic $1.01158$, geometric $1.01309$) — and is excluded by $>20\sigma$ pooled. $\alpha$ scan: $\chi^2=744,408,220,178,284,538$ at $\alpha=0.85,0.90,0.95,1.00,1.05,1.10$; best $\alpha=0.99$. Second-order forms $\exp(-\Phi/N)$ ($\chi^2=177$) and $(1+\Phi/N)^{-1}$ ($176$) are indistinguishable from arithmetic: at the largest corpus $\Phi/N=0.0115$ they differ from arithmetic by only $0.00013$ in $F$, below per-run precision. Separating them needs larger $\Phi/N$ (Claim 5).

**$A=0.03$, $b=0.7$ exactly.** Grid over $(A,b)$ with the arithmetic denominator: $(0.03,0.7)$ gives $\chi^2=178$; $A=0.0298/0.0302$ gives $5801/4583$; $b=0.695/0.705$ gives $12641/10791$. The same point minimises the 116 clean `span` runs ($F\equiv1$). No fitted parameter is needed; the universal $\tau_0$ of G02-P05 is confirmed to $\sim2\times10^{-4}$ in $A$ and $\sim0.002$ in $b$ (nominal, before error scaling below).

**First leftward and fractional built-instrument tests.** run_e10370031d8c (`highsarnx`, $N=5000$, kiv at 124 leftward, $25\times50$ on stations 100–124): $F=1.00178\pm0.00032$ vs arithmetic $1.00237$ ($-1.8\sigma$ nominal, $\approx-1.2\sigma$ after scaling, Claim 4) and local $1.00000$ ($+5.6\sigma$). Direction therefore does not remove the denominator — the first such test at any $N$. run_c324f172c10f (`highspan`, $N=5000$, $20\times42.5$): $F=1.00143\pm0.00025$ vs $1.00175$ ($-1.3\sigma$). Fractional $s$ enters $\tau_0$ and $\Phi$ through the same smooth $(1+0.03s)^{-0.7}$, as on `span`.

**Error budget.** $\chi^2/{\rm dof}=178/74\approx2.4$: per-repeat SEs underestimate scatter by $\approx1.5\times$, i.e. an extra per-run $F$ scatter $\approx0.00035$. This is consistent with cumulative gate residuals growing from SD 0.0052 at gate 0 to $\approx0.009$ at gate 24, and with the known outlier run_ef5097e18b98 ($F=1.00945\pm0.00020$ vs $1.00836$, $+5.5\sigma$ nominal; excluding it $\chi^2=148$). All model separations above survive the $1.5\times$ rescaling by an order of magnitude. Future papers should quote $F$ errors scaled by $\sqrt{\chi^2/{\rm dof}}$ or add $0.00035$ in quadrature per run.

**Coverage audit.** All 90 G02 runs are single-kiv, rightward, fine timing, integer $s\in\{0,1,10,12,15,20,30,60\}$, starts at 0/100/1000, with no overlapping (stacked) deposits. G01 multi-kiv and stacked runs are on `span` only, where $F\approx1$ regardless. Hence the denominator for multi-kiv experiments, for per-entry vs per-station stacking, and leftward/fractional behaviour at $N=2000$ are still untested — the model predicts them (Claims).

## Claims

1. For built instruments $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ the *arithmetic* mean of $\tau_0(s_i)$ over all $N$ stations fits 75 pooled built runs with RMS $0.00043$ in $F$ and $\alpha=0.99\pm0.02$ in $1-\alpha\Phi/N$; geometric, harmonic, $\tau_0(\bar s)$ and local denominators are excluded at $\chi^2\ge2537$ vs $178$.
2. $A=0.03$ and $b=0.7$ are exact round values: $\Delta A=\pm0.0002$ or $\Delta b=\pm0.005$ raises pooled $\chi^2$ from 178 to $>4500$.
3. The denominator is direction-independent and smooth in fractional $s$: leftward run_e10370031d8c gives $F=1.00178\pm0.00032$ vs $1.00237$ predicted; fractional run_c324f172c10f gives $1.00143\pm0.00025$ vs $1.00175$ predicted.
4. Per-run $F$ scatter is $\approx0.00035$ beyond per-repeat SEs ($\chi^2/{\rm dof}\approx2.4$ on 75 runs); run_ef5097e18b98 is a $+0.0011$ outlier in $F$. Errors in future $F$ claims should be inflated accordingly.
5. Predictions: (a) Stacked far deposit, `span60`, traversed $10\times60$ plus 15 far stations each deposited $30+30$: per-station mean gives $\tau(60)=0.48954$, per-entry additivity gives $0.49032$ (separation $0.00078$). (b) Leftward `span60`, kiv at 24 going left, $25\times30$ on stations 0–24: $\tau=0.64098$ (vs $0.63808$ local). (c) Second-order separation at maximal $\Phi$ on `span60` ($1500\times1$, $\Phi/N=0.0154$), $s=0$ traversed: $F=1.01560$ (arithmetic) vs $1.01548$ (exp) vs $1.01536$ (inverse) — needs $\gtrsim20$ repeats or an $N=1000$ built instrument, where the spread is $0.00097$.
6. `span` pooled $F-1$ mean is $-0.00003$ over clean runs, consistent with $N_{\rm eff}>6.5\times10^4$ (G02-P06) and denominator $=1$ in `predict` within $3\times10^{-4}$ for any deposit it can hold.
7. The attached `predict` implements Claims 1–3 and 6 (arithmetic mean, $N$ = built stations, $N_{\rm eff}=10^5$ for `span`, cumulative source-station steps, static gauges, exit at ends), including leftward gate mapping.

Run ids relied on: pooled G02-P05/G02-P06/G02-P07 runs (e.g. run_2a5041a7f3aa, run_5a65d8584a7c, run_b621ba015168, run_060fec140e7f, run_ef5097e18b98, run_2fd6d93963b2, run_08ce81b5c179, run_6c9c3a4bdcef, run_32340cc3c793, run_64ac76479251, run_d0fc0d2d2c01), plus run_e10370031d8c and run_c324f172c10f. No new experiments; cost 0 credits.
