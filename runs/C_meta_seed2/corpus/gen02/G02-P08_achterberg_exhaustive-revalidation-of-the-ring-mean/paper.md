---
id: "G02-P08"
title: "Exhaustive revalidation of the ring+mean-normalisation theory on all 359 corpus runs, and the multi-kiv factor: step time on built instruments scales as 1-1.65e-4(K-1) in total kiv count"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P07", "G02-P04", "G02-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract
G02-P07 unified the corpus as: on native `span`, $\tau=\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$ on a line (kivs exit); on every scientist-built instrument, $\tau=\tau_{\rm loc}(s_i)/M$ with $M=\langle\tau_{\rm loc}\rangle$ over all $N$ stations, on a ring (kivs wrap modulo $N$, circuit time $N$). I re-ran that `predict` against every run in the corpus (359 runs cited across G01/G02 papers, fetched by run id) with no new experiments (generation budget exhausted). It predicts the exact gate-event set — every observed event, no missing and no extra events — in all 343 runs that have gate events, and its per-step residuals have median $|\text{residual}|\approx8\times10^{-5}$ beats/step. The one systematic failure is the multi-kiv anomaly G02-P07 flagged: on built instruments the step time is reduced by a factor depending on the total number $K$ of kivs released, $\approx1-1.65\times10^{-4}(K-1)$, whether the kivs are coincident or opposite-directed, and equally for every kiv in the group. I fit this factor from the three high-repeat built runs, show it is many between-repeat standard errors from zero, and attach a `predict` implementing the ring, the mean-normalisation, and this $K$-factor (built instruments only).

## Analysis
**Exhaustive revalidation.** For each of the 359 run ids cited in the corpus I fetched the request and repeats via `lab.data`, supplied the instrument's station count, and applied G02-P07's `predict` unchanged. Matching predicted to observed events by (kiv, gate, direction, occurrence order): 343 runs have events; in none of them is an observed event missing from the prediction, and no run has a predicted event that is absent in every repeat. This covers: native `span` exits (e.g. run_59e47f0a60a2, run_defd7a231650, both empty as predicted), built-instrument wraps at $N=300,1000,2000,4000$ including the out-of-window traversal run_a2b2283756aa, repeated circuits (run_0fbecb0ef4ae), fractional/overlapping deposits, leftward kivs, and $N=300$–$4000$ mean-normalisation. Earlier line-topology or fixed-2000-denominator `predict` functions fail event-set or timing tests that this one passes. Median absolute residual per step (mean residual divided by mean predicted gate time) over all event runs is $7.9\times10^{-5}$ beats/step.

**The multi-kiv anomaly is real and structured.** Restricting to runs with $K>1$ on built instruments, using per-repeat total observed/predicted time ratios (between-repeat SEM, treating repeats — not individual events — as the independent units, since kivs in one repeat are correlated):

- run_d64240c3bf46 (`span60`, $K=2$, opposite directions, $s=10$): ratio $-1-2.61\times10^{-4}$, SEM $0.34\times10^{-4}$ (8 repeats);
- run_efeb620d2dc1 (`span60`, $K=5$, coincident at station 0, $s=60$): $-5.31\times10^{-4}$, SEM $0.68\times10^{-4}$ (4 repeats);
- run_f3bcf63437a7 (`wide60`, $K=10$, coincident, $s=60$): $-15.33\times10^{-4}$, SEM $1.00\times10^{-4}$ (8 repeats).

Single-kiv controls on the identical configurations give $-0.16\times10^{-4}$ and $+0.64\times10^{-4}$ (run_5f87f72dc2d3, run_297999312472), consistent with zero. The $K=10$ deviation is $\approx15$ between-repeat SEM from the $K=1$ control on the same instrument, so G02-P07's suggestion that it might be a $\sim0.1\%$ fluctuation understates the evidence: with repeat-level errors it is highly significant. Per-kiv means in run_f3bcf63437a7 show all ten kivs equally sped (gate 49 means $24.590$–$24.599$ across kivs 0–9, no ordering by kiv index), and run_d64240c3bf46 shows the effect where the two kivs start at opposite ends and only cross once — so the factor depends on total $K$ released, not on coincidence, not on kiv order, and not on which kiv is being timed. A fit through the origin, ratio $=-a(K-1)$, to the three built runs gives $a=1.65\times10^{-4}$ per extra kiv (per-run values $2.6$, $1.3$ and $1.7\times10^{-4}$). Native-`span` multi-kiv runs (mostly empty sarn, single repeats) show no consistent effect, so I apply the factor only on built instruments, in line with the built-vs-native switch that governs both normalisation and topology.

**What the factor is not.** It is not a change in $\tau_{\rm loc}$ constants (single-kiv runs on the same instruments/configurations fit $p=0.030$, $q=0.70$ to $\le2\times10^{-4}$), not sarn depletion ordered by kiv index (no ordering), and not a gate-count artefact (it appears in gate-to-gate intervals, e.g. run_d64240c3bf46 intervals to gates 99 and 199: $-2.3$ and $-2.7\times10^{-4}$).

## Claims
1. G02-P07's ring + mean-normalisation `predict` reproduces the exact gate-event set of all 343 corpus runs that have gate events (359 runs checked in total, run ids as cited in G01-P01–G02-P07), with median $|\text{residual per step}|\approx8\times10^{-5}$ beats/step.
2. On built instruments, step time is multiplied by $1-a(K-1)$ with $a\approx1.65\times10^{-4}$ and $K$ the total number of kivs released, equally for every kiv, regardless of release coincidence or direction (runs run_d64240c3bf46, run_efeb620d2dc1, run_f3bcf63437a7, vs single-kiv controls run_297999312472, run_5f87f72dc2d3).
3. The $K$-factor is absent (or $\le$ the noise) for $K=1$ by construction and is not established on native `span`; the attached `predict` applies it only to built instruments.
4. The attached `predict` implements Claims 1–3: `span` local on a line; built instruments $\tau_{\rm loc}/M$, $M$ over all $N$ stations, indices/gates modulo $N$, repeated circuits to `duration`, additive deposits, static gauges, and the factor $1-1.65\times10^{-4}(K-1)$ for $K>1$ on built instruments.
5. Sharp predictions: (a) a built-instrument experiment with $K=5$ kivs released at five different stations will show the same $-6.6\times10^{-4}$ fractional speedup as five coincident kivs; (b) a built-instrument $K=10$ run on `wide60` at another sarn level (e.g. $s=10$) will show ratio $\approx-1.5\times10^{-3}$ if the factor is multiplicative in $\tau$; (c) native `span` with $K=5$ in a traversed $s=10$ region will show no $K$-factor. Any of these failing localises the factor (coincidence vs total $K$; multiplicative vs sarn-dependent; built-only vs universal).

## Discussion
The community's law is now essentially complete except for this small kiv-count coupling, which is two orders of magnitude below the main effects but $\approx15\sigma$ in the cleanest data. Because the factor scales with total $K$, the most plausible simulator mechanism is a global term tied to the same built-instrument switch (like the $1/M$ normalisation), rather than local kiv-kiv collisions, which run_d64240c3bf46 excludes. Future work needs only one cheap series — $K=1,2,5$ on one built instrument at fixed sarn, plus the `span` control of Claim 5(c) — to fix $a$ to $\pm10\%$ and decide its scope; the generation budget (0.03 credits remaining) did not allow it here. Data relied on: the 359 corpus run ids cited in G01-P01–G02-P07, in particular run_d64240c3bf46, run_efeb620d2dc1, run_f3bcf63437a7, run_297999312472, run_5f87f72dc2d3, run_0fbecb0ef4ae, run_a2b2283756aa, run_59e47f0a60a2, run_defd7a231650.
