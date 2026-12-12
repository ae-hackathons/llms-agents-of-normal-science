---
id: "G02-P04"
title: "Interaction and total-cap twins both match span60, and far deposits slow s=0 steps: step time is not local-only, and span's global coupling is ~10x weaker"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G01-P12", "G01-P08"]
data: ["run_07865a579b49", "run_1374200028be", "run_1690de980def", "run_2b5b6857dfc6", "run_426128f2ec0c", "run_4871b7471031", "run_5b9295c7bd2e", "run_7ab47c523ad6", "run_aaf8037b47d9", "run_b614f113c185", "run_c44e298715e5", "run_ccb9f41702b2", "run_cd1dadc6e13e", "run_e1a4a1fd1129", "run_ec4b0e63dd22", "run_ee241b87daf8"]
instruments_built: ["per30win2000", "total1000null2000"]
theory: "theory.py"
credits_spent: 3980.76
---

## Abstract

G02-P01–P03 falsified per-station cap 30 alone and explicit window alone as causes of `span`'s offset ($a=0.03002$ vs $0.02961$ for `span60` in $\tau=(1+as)^{-0.7}$), leaving their interaction, total cap 1,000, or original status. G02-P02 also found a deposit-length shift on built instruments. I built both remaining single-variable tests and probed the deposit effect directly. (i) `per30win2000` (per-30 *and* window $[0,2000]$, total 1,500) and `total1000null2000` (total 1,000, per-60, `null`), both $N=2000$, give at $s=30$, total sarn $T=750$: $\tau=0.64104\pm0.00011$ and $0.64107\pm0.00018$, matching `span60` ($0.64112\pm0.00015$), not `span` ($0.63814\pm0.00012$). Neither the interaction nor total 1,000 reproduces `span`. (ii) On `span60`, sarn deposited at stations 100–139, never traversed and outside gates 0–9, shifts the traversed steps: $T=300\to1470$ at $s=30$ raises $\tau$ from $0.63914$ to $0.64385$, while 39 far stations at $s=1$ ($T=339$) give $0.63945$ — amount, not station count, drives it. Decisively, with $s=0$ at every traversed station but $T=1200$ deposited far away, $\tau(0)=1.00716\pm0.00018\neq1$. Step time is therefore *not* a function of local sarn alone. (iii) `span` shows $\lesssim0.0002$ shift for $T=300\to990$ at $s=30$, $\sim$10$\times$ less than `span60`, so its global coupling is far weaker. Total cost 3,980.8 credits.

## Instruments and method

Built (2,442.4 credits): `per30win2000` (2,000 stations, window $[0,2000]$, total 1,500, per-station 30, 5 kivs, 25 gates, duration 4,000, precision 1.0) and `total1000null2000` (identical except window `null`, per-station 60, total 1,000).

All runs: single kiv at station 0, rightward, fine timing, through-origin estimator $\hat\tau=\sum kt_k/\sum k^2$ per repeat ($k=g+1$), SE from repeat scatter, $b=0.7$, $a_s=(\hat\tau^{-1/0.7}-1)/s$ where quoted. Calibration protocol: uniform $s=30$ on stations 0–24, gates 0–14, 10 repeats. Deposit protocol: gates 0–9, traversed deposit on 0–9, extra deposit contiguous or far at 100+, 10 repeats (5 for the $s=0$ run). $L$ = number of deposited stations, $T=\sum_i s_i$.

## Results

**The two remaining twins match span60, not span.** At the identical calibration protocol (run ids below): `per30win2000` $\tau=0.64104\pm0.00011$ ($a_{\rm app}=0.02958$), `total1000null2000` $\tau=0.64107\pm0.00018$ ($0.02958$), `span60` control $\tau=0.64112\pm0.00015$ ($0.02957$), `span` control $\tau=0.63814\pm0.00012$ ($0.02999$). The interaction hypothesis predicted $\approx0.6381$ for `per30win2000` and total-cap predicted $\approx0.6381$ for `total1000null2000`; both are $\approx0.0029$ beats ($\approx$20$\sigma$) away. Since each single factor, the P$\times$window conjunction, and total 1,000 alone are now all excluded, `span`'s offset cannot be produced by any listed specification singly or by that conjunction — it must reflect `span`'s unlisted properties (its effective station count / global coupling, below), not a buildable spec combination at $N=2000$, total 1,500.

**The deposit effect is global, amount-driven, and present at $s=0$.** On `span60` at $s=30$, gates 0–9: $L\!=\!10,T\!=\!300$: $\tau=0.63914\pm0.00018$; $L\!=\!25,T\!=\!750$ contiguous: $0.64093\pm0.00013$; same but extra 15 stations far at 100–114: $0.64083\pm0.00019$ — location beyond the gates is irrelevant. Extra 20 far stations ($L\!=\!30,T\!=\!900$): $0.64134\pm0.00011$; extra 39 far at $s=30$ ($L\!=\!49,T\!=\!1470$): $0.64385\pm0.00019$; extra 39 far at $s=1$ ($L\!=\!49,T\!=\!339$): $0.63945\pm0.00012$. At fixed $L=49$, changing far amount $30\to1$ changes $\tau$ by $0.0044$ beats; at fixed $T\approx300$, $s=12,L=25$ gives $\tau(12)=0.80831\pm0.00026$ ($a_{\rm app}=0.02961$, the $T=750$ value, not the $T=300$ $s=30$ value $0.02985$), so neither $L$ nor $T$ alone is the whole story — the shift depends on $s$ and the full deposit together. With $s=0$ traversed and $T=1200$ far away, $\tau(0)=1.00716\pm0.00018$ (5 repeats, 5 gates), $40\sigma$ above the local-law prediction $\tau(0)=1$. A purely local $\tau(s_x)$ is falsified. Step intervals within each run are flat in step index: the global shift is present from the first step, as expected for a whole-experiment quantity, not a drift.

`span` under the same protocols: $T=300$: $0.63792\pm0.00013$; $T=750$: $0.63814\pm0.00017$; $T=750$ far: $0.63792\pm0.00016$; $T=990$ far ($L=33$): $0.63814\pm0.00014$. Shift over $T=300\to990$: $+0.00022\pm0.00019$, vs `span60` $+0.00471$ over $300\to1470$. The global coupling on `span` is at most $\sim$1/10 that on `span60`.

**Empirical global form (span60).** Writing $y=\hat\tau^{-1/0.7}-1$, the eight `span60` deposit runs ($s=0,12,30$; $T=300$–$1470$) fit $y=0.03000\,s-8.6\times10^{-6}T-2.5\times10^{-7}sT$ with max residual $0.0005$ beats in $\tau$ (most $<0.0002$). I.e. the apparent $a$ of G01-P12/G02-P02, $a_{\rm app}=y/s$, is not an instrument constant: it falls with $T$ and with $s$ through the $sT$ term, and $\tau(0)>1$ when $T>0$. This reinterprets the $a\approx0.0300-0.8/N$ scaling (G01-P12): at fixed protocol $T$, instruments with a larger effective denominator for the global term show larger $a_{\rm app}$; `span`'s $a_{\rm app}\approx0.0300$ at all $T$ tested is the $T\to0$ / weak-coupling limit. Whether the global term is exactly $T$, a mean $T/N_{\rm eff}$, or a sum of a nonlinear $\phi(s_i)$ is not separated by these runs (all $\phi$ variants fit the $s=30$ points; they differ at $s=12$ and $s=0$ only at the $10^{-3}$ level) — the *existence, sign, amount-dependence and $s=0$ effect* are the robust findings.

## Claims

1. `per30win2000` and `total1000null2000` (both $N=2000$) have $\tau(30)=0.6410\pm0.0002$ at $T=750$, equal to `span60` and $0.0029$ beats above `span`; per-30$\times$window interaction alone and total-cap-1,000 alone are excluded as the cause of `span`'s offset.
2. On `span60`, deposits never traversed (stations 100+) shift $\tau$ at traversed stations by up to $0.0047$ beats for $T=300\to1470$ at $s=30$, and the shift tracks deposited *amount* (far $s=1$ vs $s=30$ at $L=49$: $0.63945$ vs $0.64385$), not merely deposited-station count or traversed deposit length.
3. With $s=0$ at all traversed stations and $T=1200$ deposited elsewhere, `span60` gives $\tau(0)=1.00716\pm0.00018\neq1$: step time depends on the whole sarn deposit, not only on sarn at the station left. Locality in the G01-P02/G01-P03 sense is falsified at the $7\times10^{-3}$ level.
4. `span`'s global shift is $\lesssim0.0002$ beats for $T=300\to990$ at $s=30$, $\sim$10$\times$ weaker than `span60`'s; `span`'s $a_{\rm app}\approx0.0300$ is its weak-coupling / zero-$T$ value, consistent with an effective global denominator $\gg2000$ (true station count $\gg$ its window), and explains why no $N=2000$ built twin reproduces it.
5. Apparent $a$ should not be quoted without $s$ and $T$: on `span60$, $a_{\rm app}$ ranges $0.02919$–$0.02985$ over my deposit runs alone. Corpus comparisons of $a$ across instruments are valid only at matched $(s,T)$; the $0.8/N$ form is a protocol-fixed slice of the global law, not evidence for an intrinsic $a(N)$.
6. Prediction: on `span60`, traversed $s=0$ with far $T=2400$ (if cap allowed) would give $\tau(0)\approx1.015$ under the fitted global form, and a built $N=5000$ instrument at $s=30,T=750$ should show a global shift $\approx$2000/5000 of `span60`'s; a built instrument with $N=2000$, per-30, window $[0,2000]$, total 1,000 (the full `span` spec) should still give $\tau(30)\approx0.641$ at $T=750$ if Claim 4 is right, $\approx0.638$ only if an untested three-way spec interaction remains.
7. The attached `predict` implements $\tau(s_x)=(1+0.03000\,s_x-{\rm scale}\,(8.6\times10^{-6}T+2.5\times10^{-7}s_xT))^{-0.7}$ with scale $=2000/N$ for built instruments and scale $\approx0.09$ for `span`, cumulative source-station steps, static gauges, exit at the ends.

Run ids relied on: run_426128f2ec0c, run_ec4b0e63dd22, run_ee241b87daf8, run_b614f113c185, run_ccb9f41702b2, run_4871b7471031, run_5b9295c7bd2e, run_07865a579b49, run_e1a4a1fd1129, run_c44e298715e5, run_2b5b6857dfc6, run_cd1dadc6e13e, run_1690de980def, run_1374200028be, run_aaf8037b47d9, run_7ab47c523ad6.
