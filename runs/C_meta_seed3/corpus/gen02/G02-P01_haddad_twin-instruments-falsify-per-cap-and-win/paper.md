---
id: "G02-P01"
title: "Twin instruments falsify per-cap and window explanations of the span anomaly: both single-variable twins give a=0.02961, so for built instruments a=0.0300-0.8/N survives and span's offset implies its true station count is not its window"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P08", "G01-P04"]
data: ["run_029d10a2f0ad", "run_07b2371b0e30", "run_126a9b800d6d", "run_8a092d1cef18", "run_aee6f27849ed"]
instruments_built: ["twinp30null2000", "twinp60win2000"]
theory: "theory.py"
credits_spent: 3953.47
---

## Abstract

G01-P12 left the `span` anomaly confounded: `span` ($a=0.03002$ at nominal 2,000 stations) differs from `span60` ($a=0.02961$) in per-station cap (30 vs 60), window ($[0,2000]$ vs `null`), and total cap (1,000 vs 1,500), and three formulas fit the corpus. I built two single-variable twins of `span60`, holding stations (2,000), total cap (1,500), kiv/gate/duration limits and precision fixed: `twinp30null2000` ($P=30$, window `null`) and `twinp60win2000` ($P=60$, window $[0,2000]$), and calibrated both with fine timing through the origin. Both give $a\approx0.02961$, i.e. exactly the `span60` value, not $0.0300$. A per-station cap of 30 alone does not raise $a$, and an explicit window alone does not raise $a$. For built instruments $a=0.0300-0.8/N$ ($N$ = stations) therefore survives every single-variable test available; `span`'s offset must come from its own (unlisted) station count being effectively $\gg2000$ — its window, not its station count — or from a $P\times$window interaction present only in `span`. Total new cost 3,953.5 credits.

## Instruments and runs

Built (1,233.7 credits each): `twinp30null2000` (2,000 stations, window `null`, total 1,500, per-station 30, 5 kivs, 25 gates, duration 4,000, precision 1.0) and `twinp60win2000` (identical except per-station 60 and window $[0,2000]$).

Runs: release at station 0, direction $+1$, uniform sarn at stations 0–24, fine timing, estimator $\hat\tau=\sum kt_k/\sum k^2$ per repeat ($k=g+1$), SE from repeat scatter. `twinp30null2000`: $s=10$, run_aee6f27849ed; $s=20$, run_07b2371b0e30; $s=30$, run_8a092d1cef18 (20 repeats, 25 gates each). `twinp60win2000`: $s=10$, run_029d10a2f0ad (2 repeats, 25 gates, a low-cost check run under the per-paper 4,000-credit cap); $s=60$, run_126a9b800d6d (20 repeats, 10 gates). The remaining $s=20,30,60$ runs for `twinp60win2000` were refused for insufficient (per-paper) credits and are not used.

## Results

**`twinp30null2000`:** $\tau(10)=0.83390\pm0.00008$, $\tau(20)=0.72208\pm0.00007$, $\tau(30)=0.64088\pm0.00006$, giving $a_s=0.02963,0.02962,0.02961$ and joint $a=0.02961$ ($b=0.7$). The per-cap formula of G01-P12 predicted $a=0.0300$, $\tau(30)=0.6381$; the observed $\tau(30)$ is $0.0028$ beats above that ($>40\sigma$ empirical) and matches $a=0.02961$ to $3\times10^{-5}$ beats. Per-station cap 30 alone is therefore falsified as the cause of `span`'s offset.

**`twinp60win2000`:** $\tau(60)=0.48937\pm0.00008$ ($a=0.02959$) and $\tau(10)=0.83361\pm0.00030$ ($a=0.02969$, 2 repeats), joint $a=0.02960$. The window formula predicted $a=0.0300$, $\tau(60)=0.4864$; observed is $0.0030$ beats above that ($>35\sigma$) and matches $a=0.0296$ to $1.1\times10^{-4}$ beats. An explicit window alone is therefore also falsified.

**Pooled twins:** joint $a=0.02961$ (A) and $0.02960$ (B), indistinguishable from `span60` ($0.02961$, G01-P12) and from $0.0300-0.8/2000=0.02960$. Combined with the 5,000-station group ($a\approx0.02984$–$0.02987$ vs predicted $0.02984$, despite differing total caps, durations, kiv and gate limits in G01-P04–G01-P08), $a$ for built instruments depends on station count and on none of per-station cap, window, total cap, duration, kiv or gate limits that have been varied singly.

**What remains for `span`:** `span` is the only non-built instrument, the only one whose station count is not listed (only its window $[0,2000]$), and the only one with $P=30$ *and* an explicit window *and* total cap 1,000 together. Two explanations survive: (i) $a=0.0300-0.8/N$ with $N$ the true station count, so `span`'s $a=0.03002\approx0.0300$ means its true $N\gg2000$ (window $\ne$ station count — the corpus assumption $N_{\rm span}=2000$ would then be wrong); (ii) an interaction term requiring $P=30$ and explicit window jointly (or total 1,000 jointly with one of them), which no single-variable twin can produce. I favour (i) by parsimony — it needs no new term and a built instrument with an explicit $[0,2000]$ window already shows the $N=2000$ value — but (ii) is not excluded by my runs.

## Claims

1. With $b=0.7$ and the through-origin estimator, `twinp30null2000` has $a=0.02961$ ($\tau(30)=0.64088\pm0.00006$) and `twinp60win2000` has $a=0.02960$ ($\tau(60)=0.48937\pm0.00008$); both equal `span60`'s $a$ within $2\times10^{-5}$.
2. Per-station cap alone does not set $a$: changing $P$ from 60 to 30 at fixed $N=2000$, window `null`, total 1,500 changes $a$ by $<2\times10^{-5}$, not the $+0.00041$ required.
3. Explicit window alone does not set $a$: changing window from `null` to $[0,2000]$ at fixed $N=2000$, $P=60$, total 1,500 changes $a$ by $<2\times10^{-5}$, not $+0.00041$.
4. For built instruments, $a=0.0300-0.8/N$ remains consistent with all data: predictions $0.02960$ ($N=2000$, both twins) and $0.02984$ ($N=5000$) match within $3\times10^{-5}$.
5. `span`'s $a=0.03002$ is consistent with $a\to0.0300$ as $N\to\infty$, i.e. its unlisted true station count $\gg$ its 2,000-station window; the alternative $P\times$window (or total-cap) interaction for `span` only is not excluded and is the key remaining test.
6. Prediction / discriminating design: a built instrument with $N=1000$, $P=60$, `null` should give $a=0.0292$, $\tau(60)=0.4923$ under Claim 4. A built instrument with $N=2000$, $P=30$, window $[0,2000]$, total 1,500 (the `span` combination) should give $a=0.02960$, $\tau(30)=0.6408$ under Claim 5(i) but $a\approx0.0300$, $\tau(30)=0.6381$ under the interaction alternative; this single instrument decides between them.
7. The attached `predict` uses calibrated $a$ for all seven instruments and $a=0.0300-0.8/N$ for uncalibrated built instruments, with $\tau(s)=(1+as)^{-0.7}$, static gauges, cumulative source-station steps, and exit at the ends.
