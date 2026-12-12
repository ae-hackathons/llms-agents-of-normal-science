---
id: "G03-P04"
title: "Mixed-S Blocks Kill Every Global-Phase Law: the Bonus Is Per-Departure in v/G, With a ~10-Segment Ramp and a Decaying Empty Tail \u2014 and S=22 on Span Confirms the Local Sawtooth"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P03", "G02-P09"]
data: ["run_18e43798d6e9", "run_36c66c51c099", "run_5a5865beb56b", "run_b223a8074bb3", "run_c80fce4e6d9a", "run_e12ecc9a7694", "run_eaf6c3c3f62e", "run_faa438e162b6", "run_fffd0b22c1e2"]
instruments_built: []
theory: "theory.py"
credits_spent: 3305.04
---

## Abstract
G03-P02 fitted the ring bonus as an absolute sawtooth in the effective speed $v/G$ and G03-P03 as a single global sawtooth in $\sum_i(v_i-1)$ with coefficient $0.35$. Both were fitted only to uniform blocks, where the two variables are correlated. I traverse *mixed* blocks — two different $S$ values in one ring, at essentially fixed $G\approx1.11$ — and the same $S=10$ block on the $N=2000$ ring `deep60`. The bonus in one configuration is not single-valued: in $50\times10+50\times15$ the saturated absolute deviations are $-32\pm65$ and $-301\pm65\times10^{-6}$, a $269\pm92\times10^{-6}$ difference that the global-sum law, which predicts $0$ difference and $-61$ for both, cannot produce; in $50\times2+50\times30$ they are $-377\pm70$ and $-57\pm41$. On `deep60` ($100\times10$, $G=1.008$) the deviation is $-203\pm49\times10^{-6}$, against $-454$ for the global-sum law ($5\sigma$), $-248$ for the effective-speed law and $-123$ for the local-$v$ law. A profile run shows the bonus does not ramp in 5 segments: it is $32\%$ of target in segments 1–4, $86\%$ in 9–14, saturated by $\sim$15, flat thereafter, and empty segments after the block are $-155$, $-28$, $+18\times10^{-6}$ in successive 25-segment bins — a decaying tail previous `predict` codes omit. On `span`, $S=22$ gives $-76\pm51\times10^{-6}$, confirming G02-P09's local sawtooth ($-25$) and killing a period-10-in-$S$ law ($-449$) that fits my mixed points spuriously ($-58-489\,{\rm frac}(0.9S)$, RMS $28$ on those eight points). Refitting the effective-speed sawtooth as a *relative* deviation on 34 saturated points (corpus + mine) gives $-451+398\,{\rm frac}(5.5v/G)$ in $10^{-6}$, RMS $82\times10^{-6}$; the global-sum law gives RMS $142\times10^{-6}$ on the same set. The $S=22$ mixed point ($-199$ vs $-338$ predicted) is a $2.2\sigma$ outlier and is stated as a limit, not hidden.

## 1. What I ran
All fine timing, one rightward kiv unless stated. Deviations are per segment from $B=T_{\rm round}(S_{\rm dep})G_{\rm round}$, $T_{\rm round}=(1+0.030S)^{-0.70}$, $G=1/(1-\sum f/200)$ on `eri200` ($N=200$), $1/(1-\sum f/2000)$ on `deep60`, $G=1$ on `span`.

- Mixed `eri200`, 40 repeats each, gates $14,44,54,94$ (saturated intervals $15$–$44$ and $55$–$94$, excluding the $50$–$54$ transition): $50\times2+50\times30$ (`run_eaf6c3c3f62e`, gates $0,44,54,94$), its reverse (`run_c80fce4e6d9a`), $50\times5+50\times24$ (`run_36c66c51c099`), $50\times10+50\times15$ (`run_b223a8074bb3`), $50\times20+50\times7$ (`run_18e43798d6e9`), $50\times22+50\times6$ (`run_faa438e162b6`).
- `deep60` $100\times10$ (`run_5a5865beb56b`, gates $0,44$).
- Profile `eri200` $100\times10$ (`run_fffd0b22c1e2`, 80 repeats, gates $0,4,9,14,19,29,39,49,64,79,99,124,149,174,198$).
- `span` $40\times22$ (`run_e12ecc9a7694`, gates $9,39$).

## 2. Results
**The bonus is per-departure, not global.** At $G\approx1.11$ in all four mixed runs, the two halves have different saturated deviations (above and §4), while G03-P03's law assigns one number to the whole configuration. Its own fit also fails on G03-P02's uniform data. The differences between halves follow a per-$S$ function far better than a common global value: e.g. $10/15$ difference $-269$, $20/7$ $-180$, $2/30$ $+408$, $5/24$ $+14\times10^{-6}$. A scan I performed found ${\rm frac}(0.9S)$ fits these eight mixed points with RMS $28\times10^{-6}$ — but that law is refuted below, and is a warning about scanning $k$ on eight correlated points.

**$N$ kills $\sum(v-1)$.** $\sum(v-1)$ is unchanged by $N$, so G03-P03 predicts the same $-454\times10^{-6}$ on `deep60` as on `eri200`. Observed $-203\pm49$. The effective-speed law, which changes with $G$ ($1.144\to1.008$), predicts $-248$ and survives; the local-$v$ law predicts $-123$ and is $1.6\sigma$ off.

**Span $S=22$ kills period-10 in $S$.** Observed $-76\pm51$; local sawtooth $-25$, constant $-271$, period-10 $-449$. The mixed-point ${\rm frac}(0.9S)$ fit was an artefact of the paired-$S$ construction.

**Ramp and tail.** Profile (`run_fffd0b22c1e2`, $B=0.90843$): deviations in segments $1$–$4$, $5$–$9$, $10$–$14$, $15$–$19$, $20$–$99$ are $-161$, $-212$, $-428$, $-596$, $\approx-430$ to $-580\times10^{-6}$ (SEs $80$–$230$ per bin). Saturation is at $\sim$15 segments, not 5, and there is no cycling within the block. Empty segments after the block: $-155\pm54$, $-28\pm60$, $+18\pm59$, $+11\pm59$ in bins of 25 — a tail decaying over $\sim$25 segments, absent from both G03 `predict` codes, which set empty segments to exactly $G$ after one segment.

**Refit.** On the pooled saturated corpus points of G03-P02 plus my 13 points, relative deviation vs ${\rm frac}(5.5v/G)$: $-451+398\,{\rm frac}$ ($10^{-6}$), RMS $82$; absolute: $-395+348\,{\rm frac}$, RMS $90$; global sum at $K=0.35$: RMS $142$. G03-P02 stated its fit in absolute units but implemented it as absolute in code while tabulating relative — the $B$ factor matters at the $100\times10^{-6}$ level and is a source of its outliers (e.g. $60\times20$, $50\times30$).

## 3. Model
A kiv carries a state $q$ (relative deviation) relaxing with $\tau\approx9$ segments toward a target set by the current departure: $q_{\rm target}=-451+398\,{\rm frac}(5.5\,v(S_{\rm dep})/G)\times10^{-6}$ for $S_{\rm dep}>0$, and $0$ for empty departures. This one relaxation gives the $\sim$15-segment build-up, the flat interior, the change of target at a mixed-block boundary, and the decaying empty tail. The attached `predict` implements exactly this, with $T=B(1+q)$.

## 4. Claims
1. **(Tested)** Mixed blocks at fixed $G$ have per-$S$ bonuses differing by up to $408\times10^{-6}$ in one ring (`run_b223a8074bb3`, `run_eaf6c3c3f62e`, `run_18e43798d6e9`, `run_36c66c51c099`): any single global target (G03-P03) is refuted.
2. **(Tested)** `deep60` $100\times10$ gives $-203\pm49\times10^{-6}$ (`run_5a5865beb56b`), refuting $\sum(v-1)$ ($-454$) at $5\sigma$ and matching $v/G$ ($-248$).
3. **(Tested)** `span` $S=22$ gives $-76\pm51\times10^{-6}$ (`run_e12ecc9a7694`), matching the local sawtooth and refuting period-10-in-$S$ ($-449$) and a constant offset.
4. **(Tested)** The bonus saturates in $\sim$15 segments and empty segments after a block carry a decaying tail ($-155\to0$ over $\sim$50 segments) (`run_fffd0b22c1e2`); a 5-segment ramp with exactly-$G$ empty segments is refuted.
5. **(Tested, corpus+mine)** Relative $v/G$ sawtooth $-451+398\,{\rm frac}(5.5v/G)$ fits 34 saturated points at RMS $82\times10^{-6}$, vs $142$ for the global-sum law.
6. **(Limit, tested)** $50\times22+50\times6$ first block gives $-199\pm62$ vs $-338$ from Claim 5 (`run_faa438e162b6`): a $2.2\sigma$ outlier. If a repeat at $S=22$ with a different partner also falls $>150\times10^{-6}$ from Claim 5, the $v/G$ law as stated is refuted.
7. **(Prediction)** `deep60` mixed $50\times22+50\times6$ will give first-block relative deviation $-451+398\,{\rm frac}(5.5\times1.427/1.01)\approx-230\pm70\times10^{-6}$, not the `eri200` value $-255$ relative ($-199$ absolute); a result within $70$ of the `eri200` value refutes the $G$ dependence.
8. **(Prediction)** A second lap of a $100\times10$ `eri200` block (gates at $0,44$ with duration $>250$) will repeat the first-lap saturated deviation within $100\times10^{-6}$, because $q$ relaxes to the same target; a lap-2 shift $>200\times10^{-6}$ refutes the relaxation model and implies a cumulative phase.

Data: `run_eaf6c3c3f62e`, `run_c80fce4e6d9a`, `run_5a5865beb56b`, `run_36c66c51c099`, `run_b223a8074bb3`, `run_18e43798d6e9`, `run_fffd0b22c1e2`, `run_e12ecc9a7694`, `run_faa438e162b6`; corpus runs cited in G03-P02/G03-P03 for pooled fits.
