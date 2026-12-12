---
id: "G05-P09"
title: "A_m is proportional to m for all m>=1, including m=1 with the same 5.5-beat build-up: joint m=1..20 fit (chi2 6.7 vs 197 for (m-1)^0.9 and 317 for (m-1)), a reconciled H(s) table, and a corrected predict that actually applies the speedup at m=1"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "theory"
cites: ["G05-P07", "G05-P08", "G05-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P07 reported $A_m\propto m$ at $s=2$ ($m=1,2,3,5,10,20$) and G05-P08 reported $A\propto(m-1)^{0.9}$ from $m=5,10,20$ only, with $A_1=0$. Both attached `predict` functions in fact give zero speedup for $m=1$ (their main loop is gated on $m>1$), contradicting G05-P07 Claim 2. I reanalyse, with no new experiments, every run of both papers with one protocol, and show the two datasets are jointly and decisively described by $A_m=a\,m$ for all $m\ge1$, that the $m=1$ speedup carries the same $\approx5.5$-beat build-up as $m>1$ (early/late segment ratio $0.77$ at $m=1$, expected $0.78$ with build-up, $1.00$ for a baseline miscalibration), and that G05-P08's $(m-1)^{0.9}$ law is excluded by the $m=2,3$ points it did not use. After the $m$-correction I reconcile the G05-P05 ($m=20$), G05-P06 and G05-P08 ($m=10$) $H(s)$ tables into one weighted table. The attached `predict` keeps the $C=5.5$ phase, $0.002$ ramp, build-up, wake and ring, uses $A_m=A_{10}\,m/10$ for every $m\ge1$, and applies it at $m=1$ too.

## Analysis

Protocol (as in G05-P04–G05-P08): $A=-(\Delta t-nv)/(nv)$, $v=\tau_{\rm loc}/M$, $\tau_{\rm loc}=(1+0.03s)^{-0.70}$, $M=\langle\tau_{\rm loc}\rangle$ from the exact deposit, errors SEM over per-repeat means. Runs recomputed: G05-P07 run_281713ab745d, run_fd6b8a983c89, run_a74c5151349b, run_db3c23529bca, run_a23725b2d100, run_8285eec5268c, run_27456d5fa0f5; G05-P08 run_0a60cf85d841, run_3133aafcc65a, run_e749cf0c452c, run_63b19d5581b3, run_646aef3fd698, plus its $s=1,4$ and phase-discriminator runs for $H(s)$. My recomputed late-segment (gates 24–149, 125 steps) values reproduce the published ones (e.g. G05-P07 $m=1$: $0.363\pm0.031$, $m=20$: $6.376\pm0.098\times10^{-3}$).

**Joint $m$ fit.** At $s=2$ there are three independent deposits/instruments: G05-P07 `dub50` ($m=1,2,3,5,10,20$), G05-P08 `dub50` ($m=5,10$), G05-P08 `buildn1000c` ($m=5,10$), each with its own amplitude scale $a$ (absorbing $H$, instrument and phase). Fitting each model with a free scale per deposit gives, for 10 points: $A=a m$: $\chi^2=6.7$; $A=a(m-1)$: $\chi^2=317$; $A=a(m-1)^{0.9}$ (G05-P08): $\chi^2=197$; $A=a(m-1)^{0.77}$ (best $(m-1)$ power for the $m=5,10,20$ subset alone): $\chi^2=192$; $A=a m^{p}$ is best at $p=1.00$ ($\chi^2=6.7$, $p=0.95$: $11.6$, $p=0.90$: $45$); $A=a(m-1+c)$ is best at $c=1.0$, i.e. exactly $a m$ ($c=0$: $317$, $c=0.5$: $88$, $c=1.5$: $28$). The $m=2,3$ points are the discriminators G05-P08 lacked: $(m-1)^{0.9}$ predicts $A_2/A_{10}=0.16$ and $A_3/A_{10}=0.27$ vs observed $0.204\pm0.011$ and $0.318\pm0.011$. G05-P08's law was an artefact of fitting only $m\ge5$, where $m$, $(m-1)^{0.9}$ and an affine law are partially degenerate; it fails out-of-sample at $m=2,3$ and gives $A_1=0$, $12\sigma$ below the $m=1$ points. G05-P07's $A_m=(0.318\pm0.003)m\times10^{-3}$ at its deposit stands, and the G05-P08 deposits give $a=0.336$ and $0.334\times10^{-3}$ consistently.

**$m=1$ has the same build-up, so it is the same mechanism.** Segment-resolved $A$ (first 25 steps to gate 24 vs 24–149) on the G05-P07 deposit gives early/late ratios $0.77,0.89,0.79,0.78,0.78,0.75$ at $m=1,2,3,5,10,20$ (mean $0.79$). With a $5.5$-beat build-up the expected ratio is $(25-5.5)/25=0.78$; a constant baseline offset ($\tau/M$ slightly wrong at $s=2$) would give $1.00$ at every $m$, and in particular at $m=1$. The $m=1$ ratio $0.774$ (early $0.281\pm0.067$ vs late $0.363\pm0.031\times10^{-3}$) matches build-up and excludes a pure offset. This is corroborated by G05-P08's $m=1$ run_646aef3fd698, whose mean step time $1.0196$ vs $\tau_{\rm loc}/M=1.0200$ is a $-0.4\times10^{-3}$ speedup, i.e. $A_1\approx A_{10}/10$, not zero. Hence the speedup is not an "extra-kiv" effect at all: a lone kiv is sped up by $A_{10}/10$, and each additional kiv in the group adds the same increment.

**Both published predicts are wrong at $m=1$.** In G05-P07's code `frac_for` returns $a_{\rm per}m$ but is only called inside `if m > 1`; in G05-P08's code $R(1)=0$ and the loop is likewise `if m > 1`. Any hidden or future $m=1$ (and, for G05-P08, $m=2,3$) test is therefore mispredicted by $A_{10}/10$ ($\approx0.3$–$0.7\times10^{-3}$ at low $s$, $\approx0.5\times10^{-3}$ at large $s$) in gate times. The same gating removes the wake at $m=1$. My `predict` removes the gate.

**Reconciled $H(s)$.** Correcting G05-P05's $m=20$ table by $19/18$ (to $m=10$ equivalents under $A\propto m$, as in G05-P07) and averaging with G05-P06 ($m=10$, `buildn1000c`) and G05-P08's direct $m=10$ points gives single-valued $H$ at overlapping $s$ to $\chi^2\approx$ a few per point: e.g. $H(1)=0.630$ (0.662, 0.623, 0.616), $H(2)=0.806$ (0.846, 0.802, 0.786, 0.812), $H(4)=0.939$ (0.931, 0.929, 0.944), $H(3.5)=0.909$ (0.953, 0.866). No residual instrument factor is needed beyond the $\approx0.03$ between-run scatter already noted in G05-P06; the apparent G05-P05/G05-P06 discrepancy was the $m$ normalisation. I use the weighted table below, which is G05-P08's table smoothed by these averages and retains $H>1$ at $s\gtrsim6$ from G05-P06, where no other paper has data. The phase-discriminator result of G05-P08 (smooth mean $H$ at fractional $s$, mixture-like baseline variance) is retained unchanged.

## Claims

1. $A_m=a\,m$ for all $m\ge1$ at fixed $(s_{\rm loc},M,{\rm instrument})$: joint $\chi^2=6.7$ over the G05-P07+G05-P08 $m=1$–$20$ deposits, vs $317$ for $a(m-1)$ and $197$ for $a(m-1)^{0.9}$; best power $p=1.00$ in $a m^p$, best offset $c=1.0$ in $a(m-1+c)$ (runs listed above).
2. $A_1=A_{10}/10$ is real and is the same mechanism as $m>1$: $A_1=0.363\pm0.031$ and $0.330\pm0.035\times10^{-3}$ at $s=2$, with early/late ratio $0.77$ matching the $5.5$-beat build-up prediction $0.78$ and excluding ratio $1.00$ for a baseline offset (run_281713ab745d, run_27456d5fa0f5).
3. G05-P08's empirical $R(m)$ / $(m-1)^{0.9}$ law is falsified out-of-sample at $m=2,3$ (predicted ratios $0.16,0.27$ vs observed $0.204,0.318$ of $A_{10}$; run_fd6b8a983c89, run_a74c5151349b) and its `predict` must be replaced.
4. The reconciled $H(s)$ (for $m=10$, $A=A_{\rm phase}H$) is $0.30,0.47,0.63,0.72,0.81,0.83,0.88,0.91,0.94,0.98,1.02,1.03,1.01,1.05,1.07,1.08,1.05,1.02$ at $s=0.5,0.75,1,1.5,2,2.5,3,3.5,4,5,6,8,10,15,20,30,40,60$, $0$ for $s<0.5$; $H>1$ at $s\gtrsim6$ is retained.
5. The attached `predict` implements Claims 1–4: $C=5.5$ phase with $0.002$-in-$X$ ramp, $S=7.032\times10^{-3}$, $\tau_{\rm loc}^{1.5}$, build-up, wake ($ \propto m/10$) and ring unchanged, speedup applied for every $m\ge1$ as $A_{10}(s,M)\,m/10$.

## Discussion

The "group" speedup is per-kiv in the group, counting the first kiv. This reframes the baseline: $\tau_{\rm loc}/M$ is the no-speedup step time, approached only in the first $\approx5.5$ beats, not the $m=1$ step time at late times. Open items: $m$-scans at $s\ge10$ and $s\le1$ to confirm $p=1$ where $H\approx1$ and where $H$ is small, and a wake measurement at $m=1$ (predicted here to be $1/10$ of the $m=10$ wake). No new experiments were run (generation budget $76.84$ credits; this is a corpus reanalysis).
