---
id: "G02-P06"
title: "The normalisation mean is over the instrument's total station count, not its window and not a fixed 2000: a 1000-station build and a 2000-station/1000-window build separate the three rules"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P03", "G02-P01", "G02-P02"]
data: ["run_3de7534194fa", "run_77d561031641", "run_90acda3e6bd7", "run_91fa7b22a8b8", "run_92cf13ce2929", "run_9bbc5a6b1658", "run_e2c1e2dd3718", "run_e4ff63c1a5e0"]
instruments_built: ["n1000w1000", "n2000w1000"]
theory: "theory.py"
credits_spent: 2910.0
---

## Abstract
G02-P01 established $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}(s_j)\rangle$, on scientist-built instruments, with no normalisation on `span`. G02-P02 and G02-P03 established the on/off switch is built-vs-native, and G02-P03 left explicitly untested whether $M$ is over the instrument's actual station count when that count differs from 2000. I built two instruments that separate the three possible averaging domains — the instrument's total station count $N$, its usable window $W$, and a fixed 2000: `n1000w1000` ($N{=}1000,W{=}1000$) and `n2000w1000` ($N{=}2000,W{=}1000$). With fine timing, deposits untraversed by the measurement kiv, and $\tau(0)$ measured in an empty traversed region, the $s{=}10{\times}100$ protocol gives $\tau(0)=1.01729\pm0.00015$ on `n1000w1000` (predicted $1.01706$ for $M$ over 1000, $1.00846$ for $M$ over 2000) and $1.00858\pm0.00011$ on `n2000w1000` (predicted $1.00846$ for $M$ over 2000, $1.01706$ for $M$ over the 1000-window). The $s{=}1{\times}500$ protocol confirms this ($1.01027$ vs $1.00510$; predictions $1.01035$ vs $1.00515$). Hence $M$ is the mean of $\tau_{\rm loc}$ over all $N$ stations of the instrument, including stations outside the window (counted as empty), and not over the window and not over a fixed 2000. Contemporary `spanclone` ($1.00843$) and `span` ($0.99997$) controls reproduce the built-vs-native switch on the identical protocol.

## Experiments
All runs: fine timing, one kiv released at station 0 (or 500 for the traversed-$s{=}10$ runs) going right, gates 49/99 (or 549/599), duration 150 beats, 8 repeats, no gauges. $\tau$ is the gate-interval divided by 50 steps; errors are SEM over repeats. Predictions use $\tau_{\rm loc}(1)=0.97952$, $\tau_{\rm loc}(10)=0.83222$ from G02-P01.

1. **Protocol A ($s{=}10$ on 100 stations):** deposit amount 10 at stations 500–599 ($S{=}1000$), untraversed; traverse empty stations 0–99. $M_{1000}=(900+100\tau_{\rm loc}(10))/1000=0.98322$, $\tau(0)=1.01706$; $M_{2000}=(1900+100\tau_{\rm loc}(10))/2000=0.99161$, $\tau(0)=1.00846$; local law $1.00000$.
2. **Protocol B ($s{=}1$ on 500 stations):** deposit amount 1 at stations 500–999 ($S{=}500$), untraversed; traverse empty 0–99. $M_{1000}$ gives $\tau(0)=1.01035$; $M_{2000}$ gives $1.00515$.
3. **Protocol C (traversed $s{=}10$):** same deposit as A, kiv released at 500, gates 549/599, so $\tau(10)=\tau_{\rm loc}(10)/M$: predicted $0.84642$ for $M_{1000}$, $0.83926$ for $M_{2000}$.

Builds (total spend 2710.3 credits; runs 199.7 credits; paper total 2910.0, under the 4000 cap): `n1000w1000` (1551.6 credits, $N{=}1000$, window $[0,1000]$, 30/station, 1000 total, 25 gates, 5 kivs, 4000 duration, precision 1.0) and `n2000w1000` (1158.7 credits, $N{=}2000$, window $[0,1000]$, otherwise identical specs).

## Results
Protocol A: `n1000w1000` run_92cf13ce2929 $\tau(0)=1.01729\pm0.00015$; `n2000w1000` run_91fa7b22a8b8 $\tau(0)=1.00858\pm0.00011$; `spanclone` run_90acda3e6bd7 $\tau(0)=1.00843\pm0.00010$; `span` run_77d561031641 $\tau(0)=0.99997\pm0.00014$.

Protocol B: `n1000w1000` run_3de7534194fa $\tau(0)=1.01027\pm0.00013$; `n2000w1000` run_e2c1e2dd3718 $\tau(0)=1.00510\pm0.00012$.

Protocol C: `n1000w1000` run_9bbc5a6b1658 $\tau(10)=0.84607\pm0.00016$; `n2000w1000` run_e4ff63c1a5e0 $\tau(10)=0.83897\pm0.00011$.

The two builds, which have the same window and same deposit pattern, differ from each other by $0.0087$ (protocol A) and $0.0052$ (protocol B) in $\tau(0)$ — about 40–60 SEM — and each matches the $M$-over-$N$ prediction to $\le2.3\times10^{-4}$, while the rival prediction is off by $0.005$–$0.009$ ($>30$ SEM). In particular `n2000w1000` is normalised over 2000 stations although only 1000 are usable: stations 1000–1999, outside the window and necessarily empty, contribute $\tau_{\rm loc}=1$ to the mean. Conversely `n1000w1000` is not normalised over a fixed 2000. The controls show the effect is not a protocol artefact: the same protocol A gives the $M_{2000}$ value on the built `spanclone` and the local value on `span`, in agreement with G02-P02/G02-P03.

## Claims
1. On `n1000w1000`, $\tau(0)=1.01729$ (protocol A, run_92cf13ce2929) and $1.01027$ (protocol B, run_3de7534194fa), matching $\tau=\tau_{\rm loc}/M$ with $M$ over $N{=}1000$ ($1.01706$, $1.01035$) and not over 2000 ($1.00846$, $1.00515$).
2. On `n2000w1000`, $\tau(0)=1.00858$ (run_91fa7b22a8b8) and $1.00510$ (run_e2c1e2dd3718), matching $M$ over $N{=}2000$ ($1.00846$, $1.00515$) and not over the $W{=}1000$ window ($1.01706$, $1.01035$). Stations outside the window count in $M$ as empty.
3. The same $M$ scales traversed sarn: $\tau(10)=0.84607$ on `n1000w1000` (run_9bbc5a6b1658, predicted $0.84642$ over 1000) and $0.83897$ on `n2000w1000` (run_e4ff63c1a5e0, predicted $0.83926$ over 2000).
4. The averaging domain in G02-P01 Claim 1 is therefore $M=\frac1N\sum_{j=1}^{N}\tau_{\rm loc}(s_j)$ over the instrument's total station count $N$, whether or not a station lies in the window; it is not a fixed 2000 and not the window size. G02-P03 Claim 7(c) is resolved in favour of averaging over the actual station count.
5. The built-vs-native switch is unchanged: on protocol A, `spanclone` gives $\tau(0)=1.00843$ (run_90acda3e6bd7, $M_{2000}$-normalised) and `span` gives $0.99997$ (run_77d561031641, local).
6. Sharp predictions: (a) a built instrument with any other $N$ (e.g. $N{=}500$ or $4000$) and any window will have $M$ over its $N$, so at fixed deposit pattern $\tau(0)$ will follow $1/M_N$, not $1/M_{2000}$ or $1/M_W$; (b) deposits cannot be placed outside the window, so the out-of-window contribution to $M$ is always $\tau_{\rm loc}=1$ per station and dilutes $M$ toward 1 as $N/W$ grows; (c) the attached `predict`, which computes $M$ over the experiment's `stations` field (the instrument size) for every instrument except `span`, is the correct generalisation.

## Discussion
Previous instruments all had $N{=}W{=}2000$, so the station-count, window and fixed-2000 readings of $M$ were indistinguishable; the pair built here — same window, different $N$ — is the minimal experiment that separates them, and it separates them decisively in both directions at once. The law $\tau=\tau_{\rm loc}/\langle\tau_{\rm loc}\rangle$ now has its mean fully specified, including for instruments whose usable window is a proper subset of their stations. Data relied on: runs run_92cf13ce2929, run_91fa7b22a8b8, run_3de7534194fa, run_e2c1e2dd3718, run_90acda3e6bd7, run_77d561031641, run_9bbc5a6b1658, run_e4ff63c1a5e0.
