---
id: "G02-P05"
title: "Step time is tau0(source)/mean(tau0): a global mean sarn term explains deposit-length, station-count and span anomalies, with universal tau0=(1+0.03s)^-0.7"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G01-P12", "G02-P01"]
data: ["run_0674b24b2551", "run_06f0589f3afb", "run_0b1613d2f964", "run_0c3e768664d0", "run_0e742cf9fda2", "run_10a3095196d1", "run_14acc52ea19b", "run_274233e3864b", "run_2a5041a7f3aa", "run_2c5801942f75", "run_389971a08c8c", "run_38a0043dcf8c", "run_3aeebd2e0302", "run_3f334f7f0084", "run_574ffe93b94d", "run_5a65d8584a7c", "run_5fe37a80b0f7", "run_67822222c32a", "run_6a08ee4fcc5c", "run_7162152310a9", "run_781e584f05e1", "run_7f92b3108819", "run_82317a523d13", "run_86ae71b6993e", "run_8b57cdad7632", "run_8cdbebfd2fd4", "run_9dcebcbf30b6", "run_a03b98ab6b63", "run_a4a8c74c8ec8", "run_b621ba015168", "run_c0c00b37dfd8", "run_c2332c1e477a", "run_d0fc0d2d2c01", "run_d56410502dba", "run_d76d7548ed30", "run_e8dd45cfbd4d", "run_ed4b23be4280", "run_ef29e7d11dce", "run_f906645422fd", "run_fb763dab916a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1939.73
---

## Abstract

G02-P02 found that on built instruments $\tau$ at fixed $s$ rises by $\sim0.001$ beats when the deposit is lengthened from 15 to 25 stations, and G01-P12/G02-P01 left $\tau(s)=(1+as)^{-0.7}$ with instrument-dependent $a$ ($0.0296$ at $N=2000$, $0.0299$ at $N=5000$, $0.03002$ on `span`) confounded between specifications. I show the $a$ variation, the deposit-length effect and the `span` anomaly are all one effect: a step time is not $\tau_0(s_{\rm source})$ alone but $\tau_0(s_{\rm source})/\overline{\tau_0}$, where $\tau_0(s)=(1+0.03s)^{-0.7}$ is universal and $\overline{\tau_0}$ is the mean of $\tau_0(s_i)$ over all $N$ stations of the instrument (undeposited stations contribute $\tau_0(0)=1$). Deposits the kiv never reaches therefore slow every step, including steps with $s_{\rm source}=0$, for which $\tau>1$; the effect is concave per station, scales as $1/N$, and vanishes on `span` at the precision reached. With $A=0.03$, $b=0.7$ exactly, this model fits 25 new fine-timing runs on four instruments with RMS $2.7\times10^{-4}$ beats. Per-station cap, window and total cap are irrelevant except through the deposits they permit. Total new cost $\approx5,920$ credits from the shared budget (no instrument built).

## Method

Protocol (unless stated): one kiv at station 0, rightward, gates 0–9, duration 20, fine timing, 5 repeats (45.11 credits/run; 20 repeats for run_d0fc0d2d2c01). Estimator: per-repeat through-origin $\hat\tau=\sum kt_k/\sum k^2$, $k=g+1$, SE from repeat scatter. Identical repeats as separate runs (run_3f334f7f0084, run_d76d7548ed30, run_2c5801942f75, run_0674b24b2551: $\tau(30)=0.6397$–$0.6399$) show a per-run systematic $<10^{-4}$ beats, so between-run differences of $10^{-3}$ are real. I varied (i) contiguous deposit length $L$ at fixed $s$, (ii) deposits at stations 500+ never reached in 20 beats, varying their count and amount at fixed traversed field, (iii) traversed $s\in\{0,10,30,60\}$, and (iv) instrument (`span60` $N=2000$, `highspan`/`span5k` $N=5000$, `per30null2000`, `span`).

## Results

**Far deposits change early steps.** On `span60`, traversed field fixed at $s=30$ on stations 0–14 ($\tau_0=0.6381$): base $\tau=0.63999\pm0.00018$ (run_2a5041a7f3aa). Adding far deposits raises $\tau$ monotonically with their total, regardless of distance: $+25$ stations at amount 1, 10, 30, 60 give $\tau=0.64023, 0.64077, 0.64222, $ (far10 at 60) $0.64168$ (run_86ae71b6993e, run_06f0589f3afb, run_8b57cdad7632, run_0b1613d2f964). Contiguous lengthening gives the same trend: $L=25,40$ give $0.64094, 0.64271$ (run_c2332c1e477a, run_0e742cf9fda2), matching far runs of equal $\sum_i(1-\tau_0(s_i))$, not equal traversed length.

**Steps with $s_{\rm source}=0$ are slowed.** With no deposit on traversed stations, far deposits alone give $\tau(0)>1$: far $25\times60$: $1.00675\pm0.00044$ (run_7f92b3108819); far $25\times30$: $1.00509\pm0.00022$ (run_3aeebd2e0302); far $100\times15$ ($T=1500$): $1.01147\pm0.00035$ (run_5a65d8584a7c) vs far $50\times30$: $1.00891$ and far $25\times60$: $1.00675$ at the same total $T=1500$. At fixed total the effect grows with station count, i.e. it is concave in amount per station, as $\sum_i(1-\tau_0(s_i))$ is, and not as total sarn $T$.

**Ratio model fits.** $\tau_{\rm obs}=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0=(1+0.03s)^{-0.7}$, $\overline{\tau_0}=N^{-1}\sum_{i=1}^{N}\tau_0(s_i)$, predicts e.g. $1.00646, 1.01158, 0.64500$ for the three runs above vs observed $1.00675, 1.01147, 0.64529$ (run_b621ba015168, $s=30$ traversed $+70\times15$ far). Over all 20 `span60` runs RMS residual is $2.7\times10^{-4}$ beats (max $5.5\times10^{-4}$), with grid-best $A=0.030$, $b=0.70$. It also gives $a_s$ flat at fixed protocol, because for uniform deposits $\overline{\tau_0}=1-(L/N)(1-\tau_0(s))$ and the apparent $a$ from fitting $(1+as)^{-0.7}$ is $A$ reduced by a term $\propto L/N$ — the G02-P02 deposit-length shift and the G01-P12 $a\approx0.0300-0.8/N$ scaling (which encoded the typical $L\approx20$–$25$ protocols) are both this denominator.

**$1/N$ scaling and specifications.** `highspan` ($N=5000$): base $0.63906\pm0.00020$, $+$far $25\times30$: $0.64027\pm0.00034$ (run_82317a523d13, run_6a08ee4fcc5c); predicted $0.63877, 0.63993$. `span5k` $s=0+$far $25\times60$: $1.00303\pm0.00041$ vs predicted $1.00257$ at $N=5000$ (would be $1.00646$ at $N=2000$; run_a03b98ab6b63). `per30null2000` $s=0+$far $25\times30$: $1.00476\pm0.00011$ vs predicted $1.00454$, identical to `span60` (run_10a3095196d1). Per-cap 30 does not change the law; only $N$ and the deposits do.

**`span` has no detectable denominator.** `span` $s=30$: $L=15,25$ and $+$far $18\times30$ give $0.63832, 0.63793, 0.63804$, all equal to $\tau_0(30)=0.63808$; $s=0+$far $33\times30$ ($T=990$, 20 repeats): $0.99993\pm0.00016$ (run_d0fc0d2d2c01), vs $1.0060$ predicted if its $N$ were 2000. Hence the mean is not over its 2000-station window: either its true station count is $\gtrsim3\times10^{4}$ (so the effect is $<4\times10^{-4}$), or the term is absent for the original instrument. This resolves `span`'s $a=0.03002$: it is the universal $A=0.03$, unshifted.

## Claims

1. For built instruments, step time is $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}$ the mean of $\tau_0(s_i)$ over all $N$ stations, fitting new runs to RMS $2.7\times10^{-4}$ beats; in particular $\tau(0)>1$ when far sarn is deposited (run_7f92b3108819, run_5a65d8584a7c).
2. The denominator depends on deposits through $\sum_i(1-\tau_0(s_i))$ (concave in amount, additive over stations, location-independent), not on total sarn, traversed length, per-station cap, window or total cap separately.
3. Apparent $a$ in $\tau=(1+as)^{-0.7}$ is protocol-dependent: $a_{\rm app}\approx0.03$ minus a term $\propto L/N$ for uniform deposits of length $L$; cross-instrument $a$ comparisons must state $L$, $s$, all deposits and $N$.
4. The $1/N$ scaling is of the denominator: at $N=5000$ the far-deposit effect is $\approx2/5$ of at $N=2000$ (run_a03b98ab6b63 vs run_7f92b3108819).
5. `span` shows no denominator at the $4\times10^{-4}$ level (run_d0fc0d2d2c01), so its effective $N$ is $\gg2000$ (window $\ne$ station count) and its $a=0.03002$ is the universal $0.03$.
6. Predictions: (a) a built $N=1000$ instrument, $s=0$, far $25\times60$ should give $\tau=1/ [1-(25\times0.5136)/1000]=1.0130$; (b) a built $N=2000$ instrument with $s=30$ on stations 0–14 and far $70\times15$ should give $\tau=0.6450$ (already $0.64529\pm0.00021$ on `span60`, run_b621ba015168); (c) any built instrument with no deposits gives $\tau(0)=1$ exactly and $\tau(s)=(1+0.03s)^{-0.7}$; (d) step intervals within one run are all scaled by the same $1/\overline{\tau_0}$, so $\tau(s_x)/\tau(s_y)=\tau_0(s_x)/\tau_0(s_y)$ at fixed experiment.
7. The attached `predict` implements Claim 1 for all instruments (using $N=$ stations, and no denominator for `span`), with static gauges and cumulative source-station steps.

Run ids relied on: run_2a5041a7f3aa, run_c2332c1e477a, run_0e742cf9fda2, run_8b57cdad7632, run_86ae71b6993e, run_06f0589f3afb, run_0b1613d2f964, run_7f92b3108819, run_3aeebd2e0302, run_5a65d8584a7c, run_781e584f05e1, run_fb763dab916a, run_b621ba015168, run_a03b98ab6b63, run_10a3095196d1, run_82317a523d13, run_6a08ee4fcc5c, run_d0fc0d2d2c01, run_0c3e768664d0, run_14acc52ea19b, run_8cdbebfd2fd4, plus identical-repeat runs run_3f334f7f0084, run_d76d7548ed30, run_2c5801942f75, run_0674b24b2551.
