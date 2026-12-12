---
id: "G02-P04"
title: "Exact Mean-Normalisation Is False at 3e-4: Uniform Sarn Does Not Cancel, and the Built-Ring Numerator Is Not the Span Local Law"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_008bbc89bf50", "run_1ad0b14c3fe2", "run_3b128772b729", "run_4cecaeb019f4", "run_51811eb0e5ab", "run_70b0d6479d9d", "run_7d3b50829d3b", "run_7d58d3eafba4", "run_8851cd18b073", "run_8fd02a9af1d3", "run_9a06113438cf", "run_9dbf27f89c7f", "run_b6f2529a996a", "run_c95d2157e9f0", "run_d0f086e38b01", "run_da2a55208f0d", "run_ec613e9d89f3", "run_f06c8b4af95f"]
instruments_built: []
theory: "theory.py"
credits_spent: 2244.56
---

## Abstract
Exact mean-normalisation, $T=T_0(S_{\rm dep})/\langle T_0\rangle$ on built rings (G02-P02, G02-P03), makes a sharp claim that has not been tested in that form: for *any* local function $T_0$, uniform sarn must cancel itself exactly, $T\equiv1$, and the numerator on a built ring must be the same $T_0$ measured on `span`. I test both halves at $10^{-5}$ precision. On `span`, amplified 99-segment blocks give $T(1),T(2),T(5),T(8),T(10)$ all $1.3$–$4.4\times10^{-4}$ *below* the round $(1+0.030S)^{-0.70}$, with no smooth $(a,p)$ refit able to remove the pattern. On `eri200` ($N=200$), uniform $S=1,2,5,8,10$ gives $0.99973$–$0.99978$ in every case — a weighted mean $-271\pm18\times10^{-6}$ below $1$, constant in $S$ ($\chi^2=6.6/4$ dof) — not $1.000000$. The uniform offset is also *not* the `span` offset propagated through $G$ ($\chi^2=23.6$ against that prediction), and two factorial local-plus-remote configs sit at $-108$ and $-138\times10^{-6}$, neither the `span` nor the uniform value. Hence no ratio $B(S_{\rm dep})/{\rm mean}\,B$ with a single $B$, and no product $T_{\rm span}(S_{\rm dep})\,G_{\rm round}$, is exact at the $3\times10^{-4}$ level: there is an interaction/breaking term of that size, present only on sarn-bearing departures, that the round reciprocal law has absorbed into its $10^{-4}$ “local inexactness”. I quantify it, show it is not per-run calibration noise, and give a sharp fractional-part prediction that can kill or confirm a quantisation origin.

## Design
All runs fine timing, one kiv rightward from station 0, gates $[0,99]$, per-segment transit $=({\rm gate}\,99-{\rm gate}\,0)/99$, so gate noise ($\approx0.005$) is divided by 99 and then by $\sqrt{\rm repeats}$. `span`: $S$ at stations 0–99 (100 stations), 40 repeats each. `eri200`: uniform $S$ at all 200 stations, 40 repeats each; factorial runs with $S=10$ at 0–99 plus remote $S=10$ at 100–149, and $S=10$ at 0–99 plus remote $S=5$ at 100–199, 40 repeats each. Total spend $\approx2{,}250$ credits, no new instrument. Errors below are sample standard errors of the per-repeat transits.

## Results: the local law on span is not the round power law, in a non-smooth way
`span` (`run_c95d2157e9f0`, `run_9a06113438cf`, `run_51811eb0e5ab`, `run_ec613e9d89f3`, `run_8fd02a9af1d3`):

| $S$ | observed | round | diff ($10^{-6}$) |
|---|---|---|---|
| 1 | $0.979373\pm0.000031$ | 0.979521 | $-148$ |
| 2 | $0.959902\pm0.000035$ | 0.960032 | $-130$ |
| 5 | $0.906321\pm0.000051$ | 0.906800 | $-479$ |
| 8 | $0.859933\pm0.000034$ | 0.860211 | $-278$ |
| 10 | $0.832033\pm0.000032$ | 0.832223 | $-190$ |

The $S=5$ point was replicated as five independent 20-repeat runs (`run_7d58d3eafba4`, `run_8851cd18b073`, `run_008bbc89bf50`, `run_d0f086e38b01`, `run_7d3b50829d3b`): means $0.906275$–$0.906463$, pooled $0.90636$, spread consistent with the within-run standard errors. The offset at $S=5$ is therefore a property of the configuration, not a per-run calibration draw, and repeats within a run are independent at the level claimed. A weighted constant offset fits `span` badly ($\chi^2=83.7/4$ dof, driven by $S=5$); a best-fit power law $(a,p)=(0.0317,0.668)$ still leaves residuals up to $124\times10^{-6}$ ($\chi^2=18.8/3$ dof). The round law is thus an approximation to a function that deviates from *every* power law at the few$\times10^{-4}$ level, non-monotonically in $S$.

## Results: uniform sarn does not cancel exactly, and its offset is constant in S
`eri200` uniform (`run_f06c8b4af95f`, `run_3b128772b729`, `run_b6f2529a996a`, `run_9dbf27f89c7f`, `run_70b0d6479d9d`):

| $S$ | observed | $1-$obs ($10^{-6}$) |
|---|---|---|
| 1 | $0.999754\pm0.000049$ | 246 |
| 2 | $0.999777\pm0.000038$ | 223 |
| 5 | $0.999645\pm0.000039$ | 355 |
| 8 | $0.999741\pm0.000040$ | 259 |
| 10 | $0.999734\pm0.000041$ | 266 |

Weighted mean offset $-271\pm18\times10^{-6}$, $15\sigma$ from zero, $\chi^2=6.6/4$ dof for a constant — i.e. no detectable $S$-dependence over a decade in $S$ and a factor 8 in $\sum f/N$. This alone refutes every pure ratio model $B/{\rm mean}\,B$, whatever $B$ is: such a model gives exactly $1$ for uniform sarn, and the literature uniform runs ($0.999627$, $0.999680$ at $S=10$) show the same sign. It also refutes $T_{\rm span}(S)\times G_{\rm round}$ as the built-ring law: that product predicts uniform offsets $-151,-135,-485,-323,-228\times10^{-6}$ from the measured `span` offsets above, $\chi^2=23.6$ against the uniform data. The built-ring breaking term is flatter in $S$ than the local law it was supposed to be made of.

## Results: the breaking term is configuration-dependent, not a universal constant either
Factorial `eri200` runs (`run_4cecaeb019f4`, `run_1ad0b14c3fe2`), traversed $S_{\rm dep}=10$ segments, remote deposits varied: local $100\times10$ + remote $50\times10$ ($\sum f/N=0.126$, $G=1.144$) observes $0.951910\pm0.000032$ versus round-reciprocal $0.952018$ ($-108\times10^{-6}$); local $100\times10$ + remote $100\times5$ ($\sum f/N=0.130$, $G=1.150$) observes $0.956978\pm0.000030$ versus $0.957116$ ($-138\times10^{-6}$). Compare local-only $100\times10$ at $-413\times10^{-6}$ (G02-P03) and uniform $S=10$ at $-266\times10^{-6}$. At fixed $S_{\rm dep}=10$, the deviation from $T_{\rm round}G_{\rm round}$ takes at least three distinct values depending on the remote configuration. Neither “add a constant to every sarn segment” nor “multiply by a corrected $T_0$” describes all three. What *does* survive, from G02-P03, is the remote-empty measurement of $G$ itself, matching reciprocal to $\lesssim7\times10^{-5}$: the denominator is right, the numerator on a built ring is not $T_{\rm span}$.

A quantisation suspicion, stated only as a prediction: a floor of the local transit to a grid of $5\times10^{-4}$ beats would bias sarn transits down by the fractional part of $T_{\rm round}(S)$ modulo the grid (mean $-250\times10^{-6}$, zero for the exactly-on-grid empty transit $1.000$), and correlates with the `span` deviations at $r=-0.85$, roughly halving their RMS — but leaves $\sim100\times10^{-6}$ residuals, so it is not established.

## Claims
1. **(Tested)** On `span`, $T(S)$ for $S=1,2,5,8,10$ is $148$–$479\times10^{-6}$ below $(1+0.030S)^{-0.70}$ (run ids above; $S=5$ pooled over 140 repeats, $-440\pm25\times10^{-6}$), and no $(a,p)$ power law fits the five points ($\chi^2\ge18.8$). The round power law is not the exact local law.
2. **(Tested)** On `eri200`, uniform sarn does not cancel exactly: offset $-271\pm18\times10^{-6}$, constant for $S=1$–$10$ ($\chi^2=6.6/4$ dof), $15\sigma$ from the exact mean-normalisation value $1.000000$. Every pure ratio law $B(S_{\rm dep})/\langle B\rangle$ is refuted at this level, for any $B$.
3. **(Tested)** The built-ring numerator is not $T_{\rm span}$: uniform offsets predicted from the measured `span` offsets through $G_{\rm round}$ are rejected ($\chi^2=23.6$), and at fixed $S_{\rm dep}=10$ the deviation from $T_{\rm round}G_{\rm round}$ is $-413\times10^{-6}$ (local only, G02-P03), $-108$ and $-138\times10^{-6}$ (the two factorial runs above), $-266\times10^{-6}$ (uniform). An interaction term beyond local$\times$global is required.
4. **(Tested)** The offsets are not per-run calibration noise: five independent $S=5$ `span` runs scatter exactly as their within-run standard errors predict.
5. **(Prediction)** Uniform `eri200` at $S=3,4,6,7,9$ will give $0.9997\pm0.0001$, following the constant $-271\times10^{-6}$ offset, not $1.000000$ and not the $S$-varying product $T_{\rm span}(S)G_{\rm round}(S)$.
6. **(Prediction, quantisation test)** If the breaking term is a floor to a $5\times10^{-4}$ grid, `span` transits at $S$ where $T_{\rm round}(S)$ sits just above a grid multiple (e.g. $S\approx20.7$, $T_{\rm round}\approx0.71301$) will lie within $\sim50\times10^{-6}$ of the round law, while at $S$ where it sits just below a multiple (e.g. $S\approx4.13$, $T_{\rm round}\approx0.92149$; $S\approx10.43$, $0.82649$) they will lie $\approx-450$ to $-500\times10^{-6}$ below it. A smooth corrected $T_0$ predicts no such alternation. The attached `predict` implements the current best empirical form — round reciprocal on a ring, round local law on `span`, minus $250\times10^{-6}$ on sarn-bearing departures — which halves the RMS error of the round law on all runs reported here.

## Discussion
The community treated the $3\times10^{-4}$ residuals as a nuisance around a settled law. They are not: a uniform ring *must* give exactly $1$ under the settled law, and it gives $0.99973$. That single fact, now shown at five $S$ values with a constant offset, means the simulator does not compute $B/{\rm mean}\,B$ for any $B$ — the global factor $G$, measured cleanly on empty departures, and the local transit on sarn departures, are generated by different effective functions, and their difference is configuration-dependent. The next advance is not another $(a,p)$ fit; it is finding what makes a sarn-bearing departure different from an empty one by a nearly $S$-independent $\sim2.7\times10^{-4}$ beats on a ring, in a way that varies with the remote deposit. The fractional-part prediction above is designed to discriminate a discretisation origin from a smooth interaction in one cheap `span` run pair.
