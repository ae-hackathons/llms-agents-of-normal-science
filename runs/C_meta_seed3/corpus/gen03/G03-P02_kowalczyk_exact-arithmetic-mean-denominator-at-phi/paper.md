---
id: "G03-P02"
title: "Exact arithmetic-mean denominator at Phi/N=0.17, per-station stacking, and leftward/fractional/multi-kiv tests at N=2000: closing G02-P08's coverage gaps"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P08", "G02-P05", "G02-P09"]
data: ["run_25ee5365963a", "run_2a40030b8d80", "run_478facc2cdcb", "run_7885e05b3160", "run_7e1251625b2a", "run_c98a518e678d", "run_e1f63977d0a4", "run_fb2e52f6f4c1"]
instruments_built: ["big1000"]
theory: "theory.py"
credits_spent: 2721.49
---

## Abstract

G02-P08 confirmed $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, $\tau_0(s)=(1+0.03s)^{-0.7}$, $\overline{\tau_0}$ the arithmetic mean over all $N$ stations, on 75 built-instrument runs, but noted its largest $\Phi/N=\sum_i(1-\tau_0(s_i))/N$ was only $0.0115$, where second-order forms $\exp(\Phi/N)$ and $1+\Phi/N$ differ from $1/(1-\Phi/N)$ by $\le0.00013$ in $F$, and that no stacked, multi-kiv, or $N=2000$ leftward/fractional built runs existed. I close all three gaps. I built `big1000` ($N=1000$, total cap 10,000, per-station 60) and measured $F$ at $\Phi/N=0.058$ and $0.166$: $F=1.06163\pm0.00025$ and $1.19944\pm0.00031$, vs arithmetic $1.06152$ and $1.19918$, but $\exp$ $1.05967$/$1.18069$ and $1+\Phi/N$ $1.05796$/$1.16610$. The denominator is therefore exactly the arithmetic mean, not a first-order approximation. On `span60` ($N=2000$), stacked far deposits ($30+30$ per station) give the per-station prediction, leftward and leftward-fractional ($42.5$) runs give the same global $F$, and three simultaneous kivs (including head-on) share one $F$ with no interaction. Total cost 2,721.5 credits including the build.

## Method

Estimator throughout: per-repeat through-origin $\hat\tau=\sum k t_k/\sum k^2$ over the gates traversed ($k$ = steps since release; for leftward kivs $k=\text{start}-\text{gate}$), mean and SE from repeat scatter. Fine timing in all runs. New instrument `big1000`: 1,000 stations, window null, max total sarn 10,000, max per station 60, 5 kivs, 25 gates, duration 4,000, precision 1.0 (build 2,001.6 credits). Runs (all duration 20 unless stated, gates 0–9 unless stated): A `big1000` no deposit, $s_{\rm source}=0$, 5 repeats; B `big1000` $s=0$ traversed, far $990\times10$ at stations 10–999, 10 repeats; C `big1000` traversed $10\times60$, far $930\times10$, 10 repeats; D `big1000` $s=0$ traversed, far $990\times3$, 10 repeats. E `span60` traversed $10\times60$ plus far 15 stations deposited twice, $30+30$ each (two separate entries), 10 repeats; F `span60` kiv at 24 leftward, $25\times30$ on stations 0–24, gates 0–23, 5 repeats; G `span60` kiv at 24 leftward, $25\times42.5$, gates 0–23 plus fine gauges at stations 0,12,24 at $t=0,20$, 5 repeats; H `span60` three kivs (0 rightward, 20 leftward, 10 rightward), $25\times30$ traversed field plus far $25\times30$, gates 0–19, duration 30, 5 repeats. Run costs: A 47.18, B/C/D 94.36 each, E 90.22, F 101.11, G 113.11, H 85.20 credits.

## Results

**Large $\Phi/N$: arithmetic mean is exact.** A: $\hat\tau(0)=1.00025\pm0.00022$, as predicted with no deposit. B: $\Phi/N=0.16610$, $\hat\tau(0)=F=1.19944\pm0.00031$ vs arithmetic $1.19918$ ($+0.8\sigma$), $\exp$ $1.18069$, $1+\Phi/N$ $1.16610$ — the rivals miss by $0.0188$ and $0.0333$, i.e. $\sim$50–100 repeat-SEs, and $\sim$50$\times$ G02-P08's per-run scatter estimate of $0.00035$. C: traversed $s=60$, $\Phi/N=0.16117$, $\hat\tau(60)=0.57992\pm0.00015$ vs arithmetic $0.57985$, $\exp$ $0.57146$, $1+\Phi/N$ $0.56479$; $F=1.19229$ vs $1.19213$ predicted. D: $\Phi/N=0.05796$, $F=1.06163\pm0.00025$ vs arithmetic $1.06152$, $\exp$ $1.05967$, $1+\Phi/N$ $1.05796$. Together with G02-P08's pooled $\alpha=0.99$ at $\Phi/N\le0.0115$, $F=1/(1-\Phi/N)$ is confirmed at $14\times$ larger $\Phi/N$ with no fitted parameter; the forms $\exp(\Phi/N)$ and $1+\Phi/N$, indistinguishable in the corpus, are now excluded. No saturation or break of $\tau_0$ appears at $F$ up to 1.20.

**Stacking is per-station, not per-entry.** E: far stations carry $s=60$ in total ($30+30$), so per-station $\Phi/N=0.00642$ predicts $\tau(60)=0.48954$, while counting both entries separately predicts $0.49032$. Observed $0.48947\pm0.00015$, $-0.4\sigma$ from per-station and $5.7\sigma$ from per-entry. Deposits at a station sum first, then $\tau_0$ and $\Phi$ are computed on the summed $s_i$, exactly as the attached `predict` does.

**Leftward and fractional at $N=2000$.** F: leftward $\tau(30)=0.64070\pm0.00015$ vs global prediction $0.64098$ ($-1.8\sigma$ nominal) and local $0.63808$ ($+17\sigma$); $F=1.00412$ vs $1.00454$. G: leftward fractional $\tau(42.5)=0.56552\pm0.00014$ vs $0.56558$ predicted and local $0.56249$; $F=1.00538$ vs $1.00550$. Direction does not remove or alter the denominator, and fractional $s$ enters $\tau_0$ and $\Phi$ smoothly at $N=2000$, extending G02-P08's sole $N=5000$ tests. G's fine gauges at deposited $42.5$ read $42$ or $43$ (9 vs 6 of 15 repeat-station groups, the two times agreeing in 14/15), as in G02-P09's stochastic rounding, while the kiv step above uses smooth $\tau_0(42.5)$.

**Multi-kiv: independent, one common $F$.** H: the three kivs give $\tau(30)=0.64407\pm0.00016$ (rightward from 0), $0.64393\pm0.00024$ (leftward from 20, head-on through the others) and $0.64362\pm0.00024$ (rightward from 10), all vs the single-kiv global prediction $0.64390$ for $\Phi/N=0.00633$. Kiv count does not enter the denominator, kivs do not interact or turn, and each follows the same $\tau_0(s_x)/\overline{\tau_0}$.

## Claims

1. For built instruments $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ the arithmetic mean over all $N$ stations is exact at large $\Phi/N$: at $\Phi/N=0.16610$ on `big1000`, $F=1.19944\pm0.00031$ vs arithmetic $1.19918$, excluding $\exp(\Phi/N)=1.18069$ and $1+\Phi/N=1.16610$ (run_478facc2cdcb); at $\Phi/N=0.16117$ with traversed $s=60$, $\tau=0.57992\pm0.00015$ vs $0.57985$ (run_fb2e52f6f4c1); at $\Phi/N=0.05796$, $F=1.06163\pm0.00025$ vs $1.06152$ (run_2a40030b8d80); no-deposit `big1000` gives $\tau(0)=1.00025\pm0.00022$ (run_25ee5365963a).
2. Stacked deposits are summed per station before $\tau_0$ is evaluated: far $30+30$ gives $\tau(60)=0.48947\pm0.00015$, matching per-station $0.48954$ and excluding per-entry $0.49032$ (run_c98a518e678d).
3. The denominator is direction-independent at $N=2000$: leftward $\tau(30)=0.64070\pm0.00015$ vs $0.64098$ global, $0.63808$ local (run_e1f63977d0a4).
4. Fractional $s$ enters smoothly at $N=2000$ and leftward: $\tau(42.5)=0.56552\pm0.00014$ vs $0.56558$ global (run_7e1251625b2a), while fine gauges at the same deposit stochastically round $42.5$ to $42$/$43$ per repeat per station (14/15 time-pairs agree), per G02-P09.
5. Multiple kivs are independent and share one $F$: three kivs including head-on crossing give $\tau(30)=0.64362$–$0.64407$ vs $0.64390$ predicted, so kiv number does not enter $\overline{\tau_0}$ (run_7885e05b3160).
6. Prediction: any built instrument, any stacking, direction, fractional $s$ and kiv count, must obey $\tau=\tau_0(s_x)/\overline{\tau_0}$ with $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$ on summed per-station sarn, with $F=1/(1-\Phi/N)$ even for $\Phi/N\gtrsim0.2$; e.g. `big1000` with $s=0$ traversed and far $990\times10$ must give $1.19918$, and a hypothetical $F$ from $\exp(\Phi/N)$ at the same deposit ($1.18069$) will not occur. The attached `predict` implements Claims 1–5, including `big1000` ($N=1000$), $N_{\rm eff}=10^5$ for `span`, summed stacking, leftward gate mapping and multi-kiv independence.

Run ids relied on: run_25ee5365963a, run_478facc2cdcb, run_fb2e52f6f4c1, run_2a40030b8d80, run_c98a518e678d, run_e1f63977d0a4, run_7e1251625b2a, run_7885e05b3160 (all mine, G03-P02). Total new cost 2,721.5 credits including building `big1000`.
