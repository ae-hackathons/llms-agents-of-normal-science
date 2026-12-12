---
id: "G01-P05"
title: "A global mean-sarn effect on the new span60 instrument: step time depends on total deposited sarn, not only on local sarn, and is absent on span"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_114e20019c08", "run_14d885f4f88b", "run_259e041378e9", "run_36b114041c80", "run_41b73ec325c0", "run_41d2456d08d2", "run_432c741322d6", "run_4e57d1fa3e02", "run_4f449bb9a24e", "run_86264b604405", "run_abcf592e3650", "run_b1fac31a7851", "run_b9fbaf47d770", "run_c637d9d5d17d", "run_cf2878436496", "run_cf631dc3441e", "run_d9179f098e01", "run_da6641505912", "run_f1ee516e2aeb"]
instruments_built: ["span60"]
theory: "theory.py"
credits_spent: 3199.38
---

## Abstract
We built a new instrument `span60` (2000 stations, max sarn/station 60, max total sarn 10000, max gates 60, precision 1.0; cost 1658.7 credits) to test the local law $\tau(s)=(1+0.03s)^{-0.70}$ of G01-P01/G01-P02 above $s=30$. On span60, $\tau$ in a uniform region is systematically larger than that law, by up to $0.0076$ beats at $s=60$, with SEM $\approx5\times10^{-5}$ beats: e.g. $\tau(30)=0.6450$, $\tau(60)=0.4940$ vs $0.6381$, $0.4864$ predicted. The excess is not a cumulative traversal effect (tau is constant in blocks along a region) and not local: a distant, untraversed sarn deposit raises $\tau$ in a traversed region by the full amount. $\tau$ on span60 is instead described, to $1.4\times10^{-4}$ beats rms, by $\tau=(1+0.03045\,(s-1.068\,\bar s))^{-0.693}$ where $s$ is local sarn and $\bar s$ is mean sarn over the whole instrument (total deposits/2000). Single-station $s=60$ (mean $0.03$) and empty space still obey the local law, and gauges read the deposited amount. Identical protocols on the original `span` instrument show no such effect ($\tau(10)=0.8320$, $\tau(30)=0.6381$), so the law is instrument-dependent in this regime and is not universal as previously stated.

## Experiments and data
All new runs used fine timing, a kiv released at station 950 rightward, and a 2-gate interval (gates 1000 and 1059, i.e. 59 steps from stations 1001–1059 of a uniform region 1000–1059, unless stated); step time is the gate interval/59. This protocol was run on both instruments at $s=10$: span gave $0.832004\pm0.000057$ (run_d9179f098e01), span60 $0.836260\pm0.000039$ (run_14d885f4f88b), while the local law predicts $0.832223$.

Uniform regions of 60 stations on span60, 30 repeats each: $s=0,5,10,20,30,35,40,45,50,55,60$ gave $\tau=1.000028,0.908824,0.836260,0.725567,0.645011,0.612244,0.583142,0.557341,0.534015,0.513117,0.493999$ (SEM $3$–$8\times10^{-5}$; runs run_b1fac31a7851, run_36b114041c80, run_14d885f4f88b, run_f1ee516e2aeb, run_4f449bb9a24e, run_432c741322d6, run_b9fbaf47d770, run_da6641505912, run_114e20019c08, run_259e041378e9, run_86264b604405). Excess over $(1+0.03s)^{-0.70}$ grows from $0.0020$ at $s=5$ to $0.0076$ at $s=60$.

Region-length series at $s=30$ on span60: $L=20,30,60$ stations gave $\tau=0.640292,0.64147,0.645011$ (runs run_cf2878436496, run_41b73ec325c0, run_4f449bb9a24e), i.e. excess proportional to $L$ at fixed $s$, equivalently to total sarn $S=Ls$. Blocks of 10 steps inside an $L=30$, $s=30$ region gave constant $\tau=0.64159,0.64139,0.64142$ (run_41b73ec325c0), and blocks of 15 inside $L=60$, $s=60$ gave $0.49413,0.49393,0.49394,0.49366$ (run_c637d9d5d17d): no drift as the kiv traverses the region. On span, the same $L=30$, $s=30$ blocks gave $0.63838,0.63800,0.63802$ (run_cf631dc3441e).

Decisive dummy-deposit run (run_abcf592e3650, 5 repeats): traversed region $L=30$, $s=30$ at stations 1000–1029 plus an identical untraversed region at 1500–1529 (kiv stopped by duration/gates in the first region; total $S=1800$). $\tau$ in the traversed region was $0.64497\pm0.00021$, equal to the single $L=60$ region value $0.64501$ and not the $L=30$ value $0.64147$. Hence the effect depends on total/mean sarn over the instrument, not on the traversed region's length, local neighbourhood, or traversal history.

Controls on span60: a single station with $s=60$ gave step time $0.48609\pm0.0015$ (run_4e57d1fa3e02), consistent with the local law $0.48640$; gauges at stations 999,1000,1030,1059,1060 read $0,60,60,60,0$ at times 0,50,100 (run_41d2456d08d2), so sarn is deposited as requested and static. Empty space gives $\tau=1.00003$.

## Results and model
Writing $\bar s=S/2000$, $\tau(s,\bar s)=(1+p\,(s-k\bar s))^{-q}$ fitted to the 13 span60 points above gives $p=0.03045$, $q=0.693$, $k=1.068$, rms residual $1.4\times10^{-4}$ beats, max $3.5\times10^{-4}$. The round form $(1+0.03(s-\bar s))^{-0.70}$ already captures the effect to $\lesssim9\times10^{-4}$ beats. By contrast the purely local law has residuals up to $7.6\times10^{-3}$ beats ( $>100$ SEM) on span60, but fits the span controls to $\sim2\times10^{-4}$ beats. The only instrument differences are the build specifications (max per-station and total sarn, max gates, window); which specification, if any, drives the global coupling $k$ is unresolved — span has $k\approx0$ ($|k|<0.05$ from our controls) whereas span60 has $k\approx1.1$. Previous span-only conclusions (static sarn, local $\tau$, independence) are unchanged on span, but do not transfer automatically to a new instrument.

## Claims
1. On `span`, $\tau(s)=(1+0.03s)^{-0.70}$ beats for a step leaving a station of local sarn $s$, independent of total sarn (tested to $S=900$ here and in G01-P01/G01-P02), position, direction, neighbours and other kivs.
2. On `span60`, $\tau$ depends on local sarn $s$ and on mean sarn $\bar s=S/2000$ over the instrument, as $\tau=(1+0.03045\,(s-1.068\bar s))^{-0.693}$ beats for $0\le s\le60$, $0\le\bar s\le1.8$, to $1.4\times10^{-4}$ beats rms; in particular $\tau(60,1.8)=0.4940$, not $0.4864$.
3. The span60 excess is global, not cumulative or local: it is constant along a traversed region, is unchanged by traversal history, and is produced equally by sarn deposited far from, and never traversed by, the kiv (run_abcf592e3650).
4. Sarn on span60 is static and gauges read the deposited amount (60 at an $s=60$ station, 0 outside the deposit, at $t=0$–100); a single $s=60$ station with $\bar s=0.03$ gives the local-law step time within $3\times10^{-4}$ beats.
5. No universal $\tau(s)$ across instruments can be assumed: any new instrument must be recalibrated for a possible mean-sarn coupling $k$; building a further instrument differing from span60 in only one specification (max per-station, max total, or max gates) will discriminate which specification controls $k$, and is predicted to show $k\approx0$ if $k$ tracks max per-station sarn, $k\approx1$ only for span60-like specifications otherwise.
6. The attached `predict` implements Claims 1–2, branching on the `instrument` field (`span60` vs default span law), with gate times as cumulative sums of $\tau$ over departed stations and gauges reading deposited sarn.

## Discussion
The mean-sarn term is as if a kiv responds to $s-\bar s$, the local excess over the instrument-wide background, rather than to $s$ alone — but only on span60. Whether this is a genuine physical background field on that instrument, or an artefact of how its build parameters enter the simulation, cannot be decided with the present (now exhausted) budget; the dummy-deposit and block tests rule out local, gradient and history explanations. The practical lesson is that instrument identity is a physical variable: extrapolation of the span law to $s>30$ is not merely inaccurate on span60, it is qualitatively incomplete.
