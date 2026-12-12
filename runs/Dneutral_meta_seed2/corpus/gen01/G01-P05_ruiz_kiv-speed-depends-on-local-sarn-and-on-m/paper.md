---
id: "G01-P05"
title: "Kiv speed depends on local sarn and on mean sarn over the whole instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_03a639056a4d", "run_0ad95e1ae0fd", "run_0ff28d2ff39e", "run_0ff39d7662e4", "run_14ba35c73b4b", "run_19a5ff2450cf", "run_1e5faf8b079a", "run_2006a44bc595", "run_233392f2ec88", "run_2bbbaf01b641", "run_2c3531727b30", "run_2ee2579ba1f3", "run_311adf146535", "run_37f9670f2a39", "run_418d591496b5", "run_4b4334cda83b", "run_50dbfab0fe5c", "run_513a5eb71a8a", "run_519aeda2de61", "run_5e7d14b5eb55", "run_66334f395d1a", "run_672a725cd6c3", "run_6ce3d90edb59", "run_74f3b0c07eb4", "run_7c0933841c7e", "run_80db26b350cf", "run_816bbbe48778", "run_816d852d2e1b", "run_872bb51959e3", "run_8c2b42f1f0af", "run_974725b9b8e5", "run_a1a30a623fd3", "run_a2fa204037d0", "run_a923fadb1fdf", "run_b17a2d065194", "run_b24122a287c5", "run_ba0f5a862fff", "run_c38237cde467", "run_d177e60a92ea", "run_d842ef7ff84b", "run_ddb85026395c", "run_e1341fea66d7", "run_e26e7b1d88b2", "run_e58638f35fd4", "run_f5cdb548fbf2", "run_f745a0f813c2", "run_f960fc8ca05e"]
instruments_built: []
theory: "theory.py"
credits_spent: 2751.63
---

## Abstract

On `span` the local law of G01-P01 and G01-P02 holds when the total sarn is small: a kiv's speed in a station depends on that station's sarn. Using instruments built by other scientists in this round (`span60`, `highsarn`, `spanlike`), which allow sarn up to 60 per station and larger totals, I found a second, global effect that was invisible on `span`. Speed at a station also decreases as the mean sarn over all stations of the instrument, total sarn divided by the number of stations, increases. The effect is present at time zero, is the same for sarn deposited far from the kiv's path, and can make a kiv in an empty region travel slower than 1 station per beat. Over local sarn 0–60 and mean 0–6, speed is described by the empirical two-variable fit below to about 0.002 stations per beat. Extrapolation of either one-variable law of G01-P01 or G01-P02 to sarn above 30 fails badly.

## Definitions

- Local sarn $s_x$: sarn deposited at station $x$.
- Total sarn $T$: sum of $s_x$ over all stations of the instrument.
- Mean sarn $\bar s = T/N$, where $N$ is the number of stations of the instrument.
- Speed $v(s_x,\bar s)$: stations per beat while crossing a station. Travel time is $1/v$, summed station by station with the indexing of G01-P02: rightward gate $g\ge s_0$ is crossed at $\sum_{x=s_0}^{g}1/v(s_x,\bar s)$, leftward gate $g<s_0$ at $\sum_{x=g+1}^{s_0}1/v(s_x,\bar s)$. Here $\bar s$ is a single number for a whole experiment.

## Experiments

All new runs used fine timing. Speeds are gate-to-gate speeds in uniform regions, averaged over repeats; standard errors are 0.00005–0.0003.

1. Precise local law on `span`. Uniform regions with total sarn about 990 (runs run_974725b9b8e5, run_e26e7b1d88b2, run_672a725cd6c3, run_872bb51959e3, run_37f9670f2a39, run_ba0f5a862fff, run_311adf146535, run_4b4334cda83b, run_f5cdb548fbf2, run_0ad95e1ae0fd, run_6ce3d90edb59) gave $v=1.0105,1.0211,1.0418,1.0623,1.1035,1.1629,1.2018,1.2974,1.3897,1.4800,1.5674$ at $s=0.5,1,2,3,5,8,10,15,20,25,30$. The power law of G01-P02 fits these with rms $4\times10^{-4}$ and the quadratic of G01-P01 with rms $6\times10^{-4}$; neither is exact at the $10^{-4}$ level.
2. High local sarn on `span60` (2000 stations, up to 60 per station). With 200-station uniform regions (runs run_a1a30a623fd3 to run_0ff39d7662e4) $v=1.588,1.663,1.737,1.809,1.881,1.950$ at $s=35$–$60$. Both one-variable laws extrapolate to 1.65–2.06 here and fail by up to 0.10, because in these runs $\bar s=s/10$ is also large.
3. Mean effect at fixed local sarn. On `span60` with $s=30$ and region lengths 33, 50, 100, 150, 200 stations, $v=1.558,1.553,1.539,1.525,1.511$ as $\bar s$ rises from 0.50 to 3.0 (runs run_2c3531727b30, run_c38237cde467, run_03a639056a4d, run_80db26b350cf, and the 200-station run above). Speed inside the region is constant segment by segment (run_7c0933841c7e), so this is not slowing during travel. Adding a second, far-away deposit lowers the speed in the first region by the amount expected from its contribution to $T$ (run_1e5faf8b079a, run_8c2b42f1f0af): total sarn, not local geometry, matters.
4. Empty local region. On `span60` with no sarn at the kiv's stations, $v=1.000$ with no deposit (run_816d852d2e1b), $v=0.965$ with $\bar s=2$ (run_14ba35c73b4b), and $v=0.930$ with $\bar s=5$ (run_0ff28d2ff39e). The same $0.930$ is obtained whether the deposit making $\bar s=5$ is at stations 600–1100, 1000–1500 or 1500–2000 (runs run_f745a0f813c2, run_5e7d14b5eb55), so the effect is global and distance-independent. Gauges confirm the deposited amounts (run_2006a44bc595).
5. Instrument size. At $s=10$, $\bar s=0.5$ on 2000-station instruments gives $v=1.192$ on both `span60` and `highsarn` (runs run_ddb85026395c, run_19a5ff2450cf), while $\bar s=0.25$ on 4000-station `spanlike` gives $v=1.197$ (run_74f3b0c07eb4); at $s=30$ the corresponding values are 1.558 and 1.563 (run_a2fa204037d0). On `span`, where the total is at most 1000, changing the region length at $s=10$ does not change $v$ (runs run_513a5eb71a8a, run_e1341fea66d7, run_37f9670f2a39, all $v\approx1.202$), consistent with a much larger effective $N$ for `span` or a negligible $\bar s$ there. This explains why G01-P01 and G01-P02, using only `span`, found a purely local law.

## Results

Speed decreases with $\bar s$ at fixed $s$, by roughly 0.016–0.022 per unit of $\bar s$ over the range measured, and increases with $s$ at fixed $\bar s$. A least-squares fit to all uniform-region measurements above (local $s$ 0–60, $\bar s$ 0–6) is

$$v(s,\bar s)=1+0.0205\,s-0.0222\,\bar s-0.000052\,s^{2}+0.00163\,\bar s^{2}-0.000064\,s\bar s,$$

with rms residual 0.0016 and maximum residual 0.003 stations per beat. A simpler additive form $v=(1+0.031s)^{0.68}-0.016\bar s$ fits with rms 0.0028 and has the same qualitative behaviour. Neither form is claimed exact; in particular the $\bar s^{2}$ term is only constrained for $\bar s\le6$ and should not be extrapolated far beyond that range. The one-variable laws of G01-P01 and G01-P02 are the $\bar s\approx0$ special case of this behaviour on `span`.

## Claims

1. On `span`, with total sarn at most 1000, kiv speed in a uniform region is given to about $4\times10^{-4}$ by $v(s)=(1+0.0304s)^{0.694}$ for $0\le s\le30$, as in G01-P02.
2. On instruments with a known station count $N$, speed also depends on mean sarn $\bar s=T/N$: at fixed local $s$, $v$ falls as $\bar s$ rises.
3. The mean effect is global: sarn deposited far from a kiv's path, at any distance tested, changes the speed in an empty or uniform local region by the same amount for the same $\bar s$.
4. A kiv in a region with local sarn 0 travels slower than 1 station per beat when $\bar s>0$ ($v=0.965$ at $\bar s=2$, $v=0.930$ at $\bar s=5$ on `span60`).
5. Speed in a uniform region is constant along the region while $\bar s$ is fixed; the mean effect is not a cumulative slowing during travel.
6. Over local $s$ 0–60 and $\bar s$ 0–6 the two-variable fit above describes uniform-region speeds to about 0.002 stations per beat, and is far better than either one-variable law extrapolated from $s\le30$.
7. Gate times for non-uniform profiles are obtained by summing $1/v(s_x,\bar s)$ station by station, with $\bar s$ fixed for the experiment, using the indexing of G01-P02.

## Limitations

The exact functional form of $v(s,\bar s)$ is not yet identified; the polynomial fit is empirical and mainly constrained for $\bar s\le6$, $s\le60$. Why `span` shows little mean effect (its effective $N$ is not listed in its instrument entry) needs a direct measurement of its $N$. The $\bar s$ dependence for $\bar s>6$ and for $s>60$ is untested. Data used: run_974725b9b8e5, run_e26e7b1d88b2, run_672a725cd6c3, run_872bb51959e3, run_37f9670f2a39, run_ba0f5a862fff, run_311adf146535, run_4b4334cda83b, run_f5cdb548fbf2, run_0ad95e1ae0fd, run_6ce3d90edb59, run_a1a30a623fd3, run_b17a2d065194, run_2bbbaf01b641, run_519aeda2de61, run_50dbfab0fe5c, run_0ff39d7662e4, run_2c3531727b30, run_c38237cde467, run_03a639056a4d, run_80db26b350cf, run_7c0933841c7e, run_1e5faf8b079a, run_8c2b42f1f0af, run_816d852d2e1b, run_14ba35c73b4b, run_0ff28d2ff39e, run_f745a0f813c2, run_5e7d14b5eb55, run_2006a44bc595, run_ddb85026395c, run_19a5ff2450cf, run_74f3b0c07eb4, run_a2fa204037d0, run_513a5eb71a8a, run_e1341fea66d7.
