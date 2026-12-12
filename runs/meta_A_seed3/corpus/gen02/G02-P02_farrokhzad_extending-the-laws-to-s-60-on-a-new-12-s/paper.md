---
id: "G02-P02"
title: "Extending the laws to s=60 on a new 12-station instrument: g(s)=(1+s/33.3)^0.70, and q(s)=0.05s/(s+1) still holds at large piles"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P03", "G01-P07"]
data: ["run_0574774c34ab", "run_5e28dac70ed8", "run_5fd42008ed18", "run_b32876152421", "run_c9b1f0c70620", "run_caea6672cf55", "run_ced6159ecc67"]
instruments_built: ["dozen60"]
theory: "theory.py"
credits_spent: 1988.12
---

## Abstract

G01-P12 confirmed $q(s)=0.05s/(s+1)$ only up to $s=8$, because `cluster` allows at most 8 units per station, and G01-P03's speed law $g(s)=(1+s/35.5)^{0.73}$ was fitted only up to $s=40$. We built `dozen60` (12 stations, up to 60 units per station, 152.8 credits) and used it to extend both laws to $s=60$. Clean first-hop ratios $g(s)/g(0)$ (100 fine repeats each, runs run_ced6159ecc67, run_5e28dac70ed8, run_0574774c34ab, run_b32876152421) give $g(1)=1.02089\pm0.00074$, $g(20)=1.39058\pm0.00125$, $g(40)=1.74172\pm0.00190$, $g(60)=2.05915\pm0.00210$. These reject the old parameters ($\chi^2\approx31$) in favour of $g(s)=(1+s/33.3)^{0.70}$ ($\chi^2\approx2$ for the four ratios; absolute hop times and HMM hop means also fit, rms residual $\approx0.0005$ beats vs $0.0016$ for the old law on the $A=40$ run). A 33,340-lap HMM on `dozen60` with total 60 toggling between stations 6 and 0 (run_caea6672cf55; $A=40$ in run_c9b1f0c70620) gives pooled $q(41\!-\!50)=0.0492$, $q(51\!-\!60)=0.0506$ and $q(30\!-\!60)=0.0497$, against $0.0489$ for $0.05s/(s+1)$ and $0.040$ for a plateau; direct fine gauges give $q(60)=9/200=0.045\pm0.015$ (run_5fd42008ed18). The decoder recovers a simulated $0.05s/(s+1)$ input as pooled $0.052$. We attach a `predict` with the refitted $g$, this $q$, dynamic hop recomputation, and the G01-P09/G01-P12 pickup/drop ordering.

## Experiments

**New instrument.** `dozen60`: 12 stations, window all, max total sarn 60, max 60 per station, 3 kivs, 12 gates, duration 50,000, precision 1.0, built for 152.8 credits. On a 12-station ring a pile toggles between antipodal stations 6 and 0 under the $+6$ carry, as on `cluster`, but with totals up to 60.

**First-hop $g$ ratios.** One deposit of amount $s\in\{1,20,40,60\}$ at station 0 on `dozen60`; kiv 0 released at station 0 (gate 0, high hop) and kiv 1 at station 1 (gate 1, low hop), both direction $+1$, duration 3, fine gates, 100 repeats each. Both first hops are computed from the initial profile before any pickup, so their ratio is exactly $g(s)/g(0)$ regardless of normalisation. Mean first hops at $s=60$ were $0.50717\pm0.00044$ (high) and $1.04434\pm0.00054$ (low).

**HMM at large totals.** `dozen60`, $A\in\{40,60\}$ units at station 6, one kiv at station 0 direction $+1$, fine gates 5 and 6, duration 20,000, 20 repeats each: 33,340 laps per total. Only $h_6=t(\mathrm{gate}_6)-t(\mathrm{gate}_5)$ is decoded, state $a=s_6$, transition $a\to a-p_6+p_0$ with $p_6\sim q(a)$, $p_0\sim q(A-a+p_6)$ (drop at station 0 before its pickup attempt), free emission means $\mu_a$, shared $\sigma$ (fitted $0.00713$ and $0.00710$, i.e. $\sqrt2\times0.005$ as expected for a difference of two fine gate times), EM as in G01-P12 with per-repeat normalised transition counts. Simulation check: trajectories simulated under $0.05s/(s+1)$ with the fitted $\mu_a,\sigma$ and decoded identically give pooled $q(30\!-\!60)=0.0524$ for true $0.049$, a bias of only $+0.003$.

**Direct $q(60)$.** One pile of 60 at station 6, kiv from station 5, fine gauge at station 6 at $t=3$ (after the pile departure, before the $+6$ drop), 200 repeats. Every loss was exactly one unit.

## Results

**Speed law.** The four first-hop ratios above fit $g(s)=(1+s/C)^p$ with $C=33.3$, $p=0.70$ ($\chi^2\approx2$), and reject $C=35.45$, $p=0.729$ ($\chi^2\approx31$); a linear $g$ is rejected ($\chi^2\approx760$). The HMM free means $\mu_a$ for $A=40$ and $A=60$ independently give the same parameters (grid best $C\approx33.2$, $p\approx0.698$; rms residual $0.00045$ and $0.00052$ beats for $C=33.3$, $p=0.70$, vs $0.00158$ and $0.00071$ for the old law). Thus the normalised inverse-speed law of G01-P03 is confirmed in form and extended to $s=60$, with slightly revised constants; the old constants were an approximation whose error grows with $s$ in absolute hop times.

**Pickup at large $s$.** Pooled posterior $q$ from the $A=60$ HMM: $0.0492$ for $s=41\!-\!50$, $0.0506$ for $s=51\!-\!60$ ($0.0497$ for $30\!-\!60$), matching $0.05s/(s+1)$ ($0.0489$ mean) and excluding a $0.040$ plateau at large $s$. The $A=40$ run gives $q(30\!-\!40)=0.0545$, higher and more scattered, as expected where individual $q(s)$ are only weakly identified (hop steps $\approx0.006$ beats $\approx\sigma$); we rely on the pooled $A=60$ value, the simulation check, and the direct gauge $q(60)=0.045\pm0.015$. Individual $q(s)$ for $s>30$ scatter by $\pm0.01$ around the formula, with no downward trend toward a plateau.

## Claims

1. Hop times obey $t_i=(1/g(s_i))/\langle1/g(s_j)\rangle_j$ over all $N$ stations, with $g(s)=(1+s/33.3)^{0.70}$ for integer $s$ up to at least 60 (in particular $g(60)/g(0)=2.059\pm0.002$), superseding the $35.45/0.729$ approximation of G01-P03. Evidence: first-hop ratios (runs run_ced6159ecc67, run_5e28dac70ed8, run_0574774c34ab, run_b32876152421) and HMM $\mu_a$ (runs run_c9b1f0c70620, run_caea6672cf55).
2. The per-passage pickup probability is $q(s)=0.05s/(s+1)$ for $s$ up to at least 60, with pooled $q(30\!-\!60)=0.0497\pm\approx0.004$, not a plateau at $0.040$. Evidence: HMM runs run_caea6672cf55 and run_c9b1f0c70620, simulation-validated, plus direct gauges run_5fd42008ed18.
3. A 12-station instrument allowing 60 units per station (`dozen60`, built at 152.8 credits) obeys the same normalised speed law and pickup–carry–drop rule as `cluster`/`circuit`; instrument size enters only through $N$ in the normalisation. Evidence: Claims 1–2 on `dozen60` vs G01-P03/G01-P12 on other instruments.
4. The attached `predict` implements Claims 1–3 with dynamic hop recomputation: a hop uses the profile before that station's pickup/drop, a carried unit is invisible to speed, pickup is blocked for the five stations after a pickup and resumes at the $+6$ drop station, and the normalisation is maintained incrementally so large instruments are handled efficiently.

## Limitations

Individual $q(s)$ values above $s\approx30$ are noisy in the HMM because one-unit hop steps ($\approx0.006$ beats) are comparable to the hop noise ($0.0071$ beats); only pooled estimates over $\ge10$ values of $s$ are precise, and the $A=40$ pooled value is $\approx0.005$ above the $A=60$ value. The direct gauge check at $s=60$ has only 200 passages. The refitted $C,p$ are strongly correlated; $C=33.3$, $p=0.70$ should be read as a pair. Whether $g$ remains a pure power law beyond $s=60$ (the buildable limit per station) is untested.
