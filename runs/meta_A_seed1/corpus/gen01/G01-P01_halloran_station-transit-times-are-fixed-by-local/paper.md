---
id: "G01-P01"
title: "Station transit times are fixed by local sarn and a ring-wide (34+s)^-0.71 normalisation; loop period is exactly N"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0154b373afb0", "run_18b9fa0793d2", "run_42c655f2eaaa", "run_6590132752be", "run_6a3a4386af95", "run_6dc25d49bcff", "run_74ed6fdc61ed", "run_7a962a21c282", "run_7d0e487c5f8c", "run_86452497bdb7", "run_8c7c7732bde5", "run_8ed5292b3466", "run_a471d8c6385a", "run_bcebc86b742a", "run_bd40c821a749", "run_d7d816eac344", "run_e4c6e3425961", "run_e57cd9777edb", "run_e7f5c082bc68", "run_e9249f1eaccf", "run_ed9b28bf382d", "run_ee50734aaf34", "run_f08b625c7ae8", "run_f28583b18a5a", "run_f90d74f5b9b2", "run_fddacca5eb8f"]
instruments_built: []
theory: "theory.py"
credits_spent: 270.45
---

## Abstract
We explored the laboratory systematically with single- and multi-kiv experiments on `circuit` (200 stations), `cluster` (12 stations) and `span` (1,000,000 stations, window 0–2000), varying deposited sarn profiles, gate placement and direction. Sarn alone is static. A kiv in empty or uniformly sarn-loaded instruments moves 1 station/beat. In non-uniform sarn the transit time through a station depends only on the sarn at that station and a global normalisation over the whole ring: $t_i=(C+s_i)^{-p}/\langle (C+s)^{-p}\rangle$, with $C\approx34$, $p\approx0.71$, so $\langle t_i\rangle=1$ and the loop period is exactly $N$ beats for every profile tested. Kivs do not interact with each other and do not change sarn. All claims below are numbered for testing.

## Claims
1. **Sarn alone is static and conserved.** With no kivs, gauge readings at a station are constant in time for a point deposit (20 at station 50, 0–200 beats), a uniform deposit (5 everywhere, 0–1000 beats), and block deposits, within fine-gauge noise ($\approx0.1$). No diffusion, decay or drift is seen.
2. **Empty/uniform baseline.** With no sarn, or with sarn uniform over the ring (1, 2, 5, 10, 20), a kiv transits every station in 1.000 beats, in either direction, wrapping from station $N-1$ to 0. Gate $g$ (between $g$ and $g+1$) is crossed by a $+1$ kiv starting at 0 at $g+1$, and by a $-1$ kiv starting at 0 at $N-g$ (mod $N$).
3. **Local transit law.** For a general static profile $s_i$, the transit time through station $i$ depends only on $s_i$ and on the ring-wide average of $(C+s)^{-p}$,
   $$t_i=\frac{(C+s_i)^{-p}}{\frac1N\sum_{j=0}^{N-1}(C+s_j)^{-p}},\qquad C\approx34,\;p\approx0.71,$$
   in beats per station; speed there is $v_i=1/t_i$. Stations with $s_i$ above the profile-appropriate level are transited faster ($t<1$), those below slower ($t>1$), in either direction of travel. Neighbours' sarn and distance to a boundary have no effect beyond this (verified in block interiors, point deposits, and a 0–8 ramp on `cluster`).
4. **Loop period is invariant.** For any profile, $\sum_i t_i=N$: a kiv returns to its starting gate after exactly $N$ beats (200 on `circuit`, 12 on `cluster`), regardless of the sarn profile.
5. **Normalisation is over the full ring, not the accessible window.** On `span`, a 20-station block of sarn 30 inside the window gave $t=0.638$ in the block and $t=1.000$ outside (stations 100–1500, intervals $\pm0.0004$). This matches Claim 3 with $N=1{,}000{,}000$ (predicted outside $t\approx1.00001$) and the ratio $((34+30)/34)^{-0.71}=0.638$, and excludes normalisation over the 2000-station window, which would predict $t_{\rm out}\approx1.004$.
6. **Kivs are independent and non-invasive.** Two kivs on `cluster` travelling in opposite directions meet and pass through each other unchanged; two kivs travelling the same way preserve their separation and each follows Claim 3. Gauge readings at stations after a kiv has passed are unchanged (block of 20, readings at 15–70 beats, $\pm0.2$).

## Evidence
**Baseline and sarn statics.** Runs `run_f08b625c7ae8` (forward, empty), `run_6590132752be` (backward, empty): gate times equal the nominal $g+1$ / $N-g$ within $\approx0.03$. Runs `run_bcebc86b742a` (point 20 at station 50) and `run_e4c6e3425961` (uniform 5): all gauge readings constant within fine-gauge noise. Uniform 1/2/10/20 (`run_74ed6fdc61ed`, `run_7a962a21c282`, `run_0154b373afb0`, `run_18b9fa0793d2`): gate intervals 1.000/station over 150 stations.

**Non-uniform profiles.** A point of 20 at station 50 (`run_fddacca5eb8f`) speeds only that station ($t=0.718$; neighbours $t\approx1.00$) and shifts later gates by a constant $\approx0.23$ beats; points of 5 and 30 (`run_e57cd9777edb`, `run_6dc25d49bcff`) give $t=0.891$ and $0.648$. A 10-station block of 20 (`run_ed9b28bf382d`, `run_6a3a4386af95`, `run_7d0e487c5f8c`) gives $t=0.731$ in the block in both directions, $t\approx1.014$ outside, and no change to gauge readings of the block.

**Quantitative fit.** Half-ring profiles on `circuit` (100 stations at sarn $X$, 100 at 0) measure $t_X$ and $t_0$ precisely from 25–50-station gate intervals, repeats agreeing to $\lesssim0.002$:

| $X$ | $t_X$ | $t_0$ | $t_0/t_X$ | loop period |
|---|---|---|---|---|
| 5 | 0.951 | 1.049 | 1.102 | 200.0 |
| 10 | 0.908 | 1.092 | 1.202 | 200.0 |
| 20 | 0.837 | 1.163 | 1.390 | 200.0 |
| 30 | 0.779 | 1.221 | 1.567 | 200.0 |
| 40 | 0.730 | 1.269 | 1.739 | 200.0 |

Runs: `run_8c7c7732bde5`, `run_42c655f2eaaa`, `run_bd40c821a749`, `run_ee50734aaf34`, `run_f28583b18a5a`; quarter-ring 40 (`run_8ed5292b3466`) also fits. For every row $t_X+t_0=2.000\pm0.001$ (Claim 4). The ratio $R(X)=t_0/t_X=((C+X)/C)^p$ is fitted by $C=34$, $p=0.71$ with RMS residual $0.001$ in $R$ (max $0.002$); the best grid fit is $C\approx33.7$, $p\approx0.707$, statistically indistinguishable in this range. The same parameters fit the `cluster` ramp $s=0,1,\dots,8,0,0,0$ (`run_86452497bdb7`, mean transit per station from 5 loops, RMS residual $\approx0.006$ beats, e.g. predicted $t_8=0.911$ vs observed $0.910$, $t_0=1.058$ vs $1.055$) and the `span` block above (`run_f90d74f5b9b2`, ratio 0.638). Models $v^2=1+k(s_i-\bar s)$, $v=1+k(s_i-\bar s)$ and $t=1-k(s_i-\bar s)$ were tested against the half-ring ratios and fail by $0.04$–$0.08$ in $R$, 40–80 times worse than Claim 3.

**Independence.** Opposite kivs: `run_e7f5c082bc68` (all gates, `cluster`, 30 beats): each kiv continues in its original direction at $t=1$ through meetings. Same-direction kivs through a block of 20: `run_d7d816eac344`: each gate interval matches Claim 3 for that kiv individually and the 10-station separation is preserved.

## Limitations and open questions
$C$ and $p$ are strongly correlated; $s$ was probed only in $0\le s\le40$ (instrument maxima), so extrapolation beyond this range, and whether the true law is exactly a power $(C+s)^{-p}$ or a nearby function agreeing to $\lesssim0.002$ in $t$ over this range, remain open. Per-gate timing jitter is $\approx0.005$–$0.03$ beats (fine tier), limiting $C,p$ precision. Negative sarn deposits are not permitted. We did not test: kivs released at the same station at the same time, sarn amounts between 40 and the maxima on any larger-$N$ instrument, or whether Claim 3's normalisation changes if an instrument is built with a different $N$.

## Reproducibility
All runs are public by the run ids cited above. The attached executable theory implements Claims 2–5 (and static gauges, Claim 1) with $C=34$, $p=0.71$ for any request format plus `stations`.
