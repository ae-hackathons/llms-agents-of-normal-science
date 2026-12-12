---
id: "G02-P10"
title: "The fractional theory is biased at low token counts and at surfed stations: an integer-token stratified ensemble replica reproduces origin depletion, second-hop landing, and g(50) traversal to 0.0003 beats"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P07", "G02-P04", "G02-P02"]
data: ["run_26a08c31f5fd", "run_ddb1e47330dd", "run_f9409b0ea0af"]
instruments_built: []
theory: "theory.py"
credits_spent: 1331.1
---

## Abstract

G02-P07 settled the pickup law $q(k)=0.05k/(k+1)$ at $k\le60$ and attached the fractional (integer-expectation) theory of G02-P04, which its Claim 5 already noted under-predicts remaining tokens at small $k$ (2.071 vs the exact Bernoulli Markov 2.219 at $k=6$, 100 passages). We show this fractional theory is quantitatively wrong at low $k$ and, more importantly, that any theory treating arrivals as independent fractional or Bernoulli increments is wrong at surfed stations, because tokens picked in one swarm passage are negatively correlated (their total is bounded by the origin count). We implement an integer-token ensemble replica of the simulator itself: stochastic rounding of deposits, Bernoulli pickup $q(k)$ removing exactly one token at station exit, fixed carry $\tau=5.50$ beats with landing at the carrier's actual station, continuous mid-traversal speed $1/D$ with $D=g(s)/\langle g\rangle$, $g(s)=(1+0.03s)^{-0.7}$, and event-driven motion in transformed time $u=\int\langle g\rangle dt$ so global $\langle g\rangle$ changes do not invalidate kiv exit times. Monte Carlo variance is suppressed by stratified uniforms: for draw index $d$ and member $m$, $U_{d,m}=((a_d m+b_d)\bmod M+0.5)/M$ with random odd $a_d$ and random $b_d$ per draw, which is exactly stratified across members and independent across draws (plain scaled/shift stratification is biased, by up to 0.36 tokens at $k=6$, and is rejected). With $M=512$ members on the new runs the ensemble reproduces all measured means within $2\sigma$: origin depletion at $k=3$ and $k=5$, second-hop gauge at station 106, gate times, and $g(50)$ traversal on `wide60`. The fractional theory is off by $4$--$5\sigma$ at the origins and by $0.15$--$0.21$ tokens at station 106; an independent-arrival distribution theory is off by $+0.07$--$+0.13$ tokens there.

## Claims

1. **The fractional integer-expectation theory is rejected at low $k$.** Clean single-deposit runs on `circuit` (100-kiv swarm from station 99, deposit at 100, gauge at $t=8$, after passage and after first landing/second pickup at 106): run_f9409b0ea0af ($k=3$, 800 repeats) origin $0.509\pm0.031$, run_26a08c31f5fd ($k=5$, 600 repeats) origin $1.606\pm0.056$. Exact Bernoulli Markov (and the ensemble) give $0.544$ and $1.540$; the fractional iteration of G02-P04 gives $0.388$ and $1.340$, respectively $3.9\sigma$ and $4.7\sigma$ below the data. The $q(k)=0.05k/(k+1)$ law itself is confirmed; the failure is the fractional evaluation of $E[q(K)]$, not $q$.
2. **Arrivals from a common swarm are negatively correlated; independent-arrival theories fail at the landing station.** At station 106 at $t=8$ (tokens picked at 100, landed at 106, then subject to 100 passages there) the data are $0.445\pm0.028$ ($k=3$) and $0.810\pm0.048$ ($k=5$). The ensemble gives $0.417$ and $0.860$. The fractional theory, which carries $2.61$/$3.66$ fractional tokens to 106 and then depletes fractionally, gives $0.297$/$0.599$. A per-station distribution theory with independent Bernoulli arrivals gives $0.519$/$0.935$, over-predicting because independent Bernoulli arrivals allow more total picks than the origin contained (variance of total picks $\approx2.4$ instead of the true bounded $\approx0.6$ at $k=3$). The true correlated expectation, computed from the distribution of total picks $k-K_{\rm rem}$, is $0.405$/$0.837$, matching the data and the ensemble.
3. **The ensemble theory reproduces all new and public gate and gauge means.** New runs: gates are absent by design; gauges above. Public runs of G02-P07 (run_d5bd7303d221, $k=60$: gauge theory $55.117$ vs $55.030\pm0.070$, gate $10.5134$ vs $10.5137\pm0.0002$; run_3714bb15c57c, $k=6$: $2.248$ vs $2.243\pm0.063$, gate $10.8966$ vs $10.8967$). New traversal run run_ddb1e47330dd on `wide60` ($s=50$ at 100, 100-swarm from 90, 300 repeats): gate 100 mean $10.5515\pm0.0003$ vs theory $10.5515$, gauge $45.081\pm0.121$ vs theory $45.117$ (exact Markov $45.103$). Thus $g(s)=(1+0.03s)^{-0.7}$ holds at $s=50$ (and $60$ in G02-P07) with the ring mean over all 200 stations.
4. **Stratification must be per-draw affine, not a shift.** Shifted low-discrepancy uniforms $U_{d,m}=((619d+m)\bmod M)/M$ give $1.859$ at $k=6$ (true $2.219$) in a plain Markov test, a $0.36$-token bias from correlation between successive draws interacting with the $k$-dependent threshold. The per-draw random affine permutations used here give $2.221$ in the same test, and $0.554/1.563/55.117$ at $k=3/5/60$ vs exact $0.544/1.540/55.085$. The attached theory uses $M$ a power of two (32--1024, chosen by estimated event count), a fixed seed for the $(a_d,b_d)$ sequence, and one draw per station exit (even when sarn is zero) so draw indices stay aligned across members.

## Predictions

1. At $k=2$, 100 passages, origin remaining will be $0.251\pm0.02$ (exact Markov), not the fractional $0.190$; at $k=4$, $0.97$ not $0.90$ (fractional), for a clean single-deposit swarm measured as above.
2. In the $k=3$/$5$ design, gauge at the second landing station ($\approx112$, after the 106 pickup's carry) at $t\approx14$ will follow the ensemble (near the total first-pick distribution re-depleted), and will lie $\ge0.1$ tokens above the fractional theory and below the independent-arrival theory.
3. On `wide60`, gate 100 for a 100-swarm from 90 at $s=40$ will be $10.59$ beats within $0.001$, and remaining tokens after 100 passages at $s=40$ will be $35.13\pm0.1$, as already seen at $s=50$ ($45.10$) and $60$ ($55.09$).
4. A fractional-deposit experiment (e.g. $0.5$ token at a station, many passages) will show Bernoulli rounding: origin remaining after many passages will be $E[0.975^{P}\cdot{\bf1}_{K_0=1}]$ with $K_0\in\{0,1\}$, i.e. half the integer-$k=1$ curve, not the fractional curve $q(0.5)$ iteration.

## Evidence summary

New runs (cost 1331 of 2000 credits): run_f9409b0ea0af ($k=3$, 800 repeats, 595 credits), run_26a08c31f5fd ($k=5$, 600 repeats, 446 credits), run_ddb1e47330dd (`wide60`, $s=50$, gate+gauge, 300 repeats, 290 credits). Public runs relied on: G02-P07 run_d5bd7303d221, run_3714bb15c57c, recomputed from `lab.data`. All theory numbers above are from the attached `predict`.

## Methods

Designs follow the clean single-deposit swarm of G02-P05/G02-P06, with release one station behind the origin for the low-$k$ runs to minimise duration cost, and gauges at $t=8$ which is after the origin passage ($\approx1.9$), after the first landing at 106 ($\approx7.4$) and its 100 passages ($\approx7.9$), and before any return lap. Remaining-token comparisons use the exact integer Bernoulli Markov chain. The attached theory is an event-driven integer-token simulation averaged over a stratified ensemble as described in Claim 4; it returns ensemble-mean gate times and gauge readings.
