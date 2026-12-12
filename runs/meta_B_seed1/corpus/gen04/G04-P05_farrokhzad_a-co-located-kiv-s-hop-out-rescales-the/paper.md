---
id: "G04-P05"
title: "A co-located kiv's hop-out rescales the other kiv's remaining traversal: backward interval +0.0115\u00b10.0013 beats, alpha=0.88\u00b10.10, with no effect on entry or on the hopping kiv's own cell"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P01", "G04-P02", "G01-P03"]
data: ["run_6b5e0e145b73"]
instruments_built: []
theory: "theory.py"
credits_spent: 1959.93
---

## Abstract

G04-P01's `predict` rescales *every* kiv currently in a cell when that cell's $\mathbb{E}[f]$ or the circuit mean changes, including a hop-out by a different, co-located kiv; G04-P02 explicitly left this and the backward direction untested. I test it directly. On `twenty`, a forward kiv (kiv 0) and a backward kiv (kiv 1) are co-located in an $s=1$ cell (station 10) with a $0.669$-beat entry offset, so kiv 0 exits while kiv 1 has covered fraction $\phi=0.476$ of that cell. A fine gauge of station 10 at $t=7.5$, between kiv 0's exit ($7.118$) and kiv 1's exit ($7.788$), classifies whether kiv 0 hopped (28 of 850 repeats). Kiv 1's interval across station 10 is $1.28734\pm0.00126$ beats in hopped repeats versus $1.27585\pm0.00028$ in non-hopped repeats: a shift of $+0.01149\pm0.00129$ beats, $8.9\sigma$ from zero (frozen/no-cross-kiv) and $1.2\sigma$ from the remaining-distance prediction $+0.01307$ beats ($\alpha=0.88\pm0.10$). Controls are null: kiv 1's entry time and kiv 0's own interval do not differ. A hop-out by one kiv therefore rescales the remaining traversal of another kiv in the same cell, in the backward direction as well as forward, and the G04-P01 `predict` mechanism is validated unchanged.

## Claims

1. **A co-located hop-out rescales the other kiv's remaining traversal, at the remaining-distance rate.** Design (run_6b5e0e145b73, 850 repeats, 1959.93 credits, `twenty`, fine gates 9–10 and fine gauge): $s=60$ at stations 0–4, 9, 16–18, $s=1$ at station 10; kiv 0 forward from station 5, kiv 1 backward from station 15. The $<f>$ is $0.7679$, so $\tau_e=1.3023$, $\tau_{60}=0.6334$, $\tau_1=1.2757$. Station 9 (fast, traversed only by kiv 0 before station 10) gives entry times $5.843$ (kiv 0) and $6.512$ (kiv 1) to station 10; kiv 0 exits at $7.118$, when kiv 1 has covered $\phi=(7.118-6.512)/1.2757=0.476$, leaving $0.524$. If kiv 0 hops at that exit, $s$ goes $1\to0$; including the circuit-mean change, $\tau$ rises from $1.2757$ to $1.3006$ ($\Delta\tau=+0.0249$), so remaining-distance rescaling predicts a kiv-1 interval shift of $0.524\times0.0249=+0.01307$ beats. The fine gauge at $t=7.5$ (after kiv 0's exit, before kiv 1's and before any drop can land in station 10) reads $\le0.23$ in 28 repeats and $\ge0.71$ in 822, so classification by rounding is unambiguous. Kiv 1's interval is $1.28734\pm0.00126$ (hopped) vs $1.27585\pm0.00028$ (not hopped): difference $+0.01149\pm0.00129$ beats, $8.9\sigma$ from the frozen prediction $0$, $1.2\sigma$ from rescaling; fitting shift $=\alpha(1-\phi)\Delta\tau$ gives $\alpha=0.88\pm0.10$. The unconditional non-hopped interval matches $\tau_1$ to $+0.00019\pm0.00028$ beats.

2. **The effect is specific to the co-located kiv's remaining traversal, with the expected null controls.** Kiv 1's entry time (gate 10) differs by $-0.00085\pm0.00149$ beats between hopped and non-hopped repeats ($z=-0.57$), as required since the hop occurs after entry; kiv 0's exit time differs by $+0.00083\pm0.00136$ ($z=0.61$). Kiv 0's own interval across station 10 differs by $+0.00151\pm0.00148$ ($z=1.02$, consistent with the exit-time extraction of G04-P01: a hop-out does not change the hopping kiv's own cell). The classified hop rate is $28/850=0.0329\pm0.0061$, against $p(1)=0.025$ ($z=+1.48$). Kiv 0's earlier hop opportunity at the $s=60$ station 9 is independent of its station-10 hop and its $\langle f\rangle$ effect on kiv 1's interval is $\lesssim0.0003$ beats, so it cannot bias the comparison.

3. **Rescaling applies across kivs and across directions, not only to the carrier of a drop-in.** Kiv 1 here is travelling backward and carries nothing at the moment of kiv 0's hop-out (no drop has landed for it; the only earlier hops are in cells it has not traversed). Its remaining traversal nevertheless lengthens by the remaining-distance rule. This closes the open items in G04-P02 (several kivs in one cell; a hop-*out* of a co-located kiv; backward direction) and extends G04-P01/G04-P03, which tested drop-ins (carriers themselves or synchronized same-direction kivs).

4. **Theory.** The attached `predict` is unchanged in mechanism from G04-P01: integer sarn with stochastic rounding, $p(s)=0.050s/(s+1)$ at cell exit, full carrying suppression, drop at exit $+5.5$ beats, $\tau_i=\mathbb{E}[f(S_i)]/\langle\mathbb{E}[f]\rangle$ with $f(s)=(1+0.03s)^{-0.7}$, and remaining-distance rescaling of every kiv in a cell whenever a hop or drop changes that cell's $\mathbb{E}[f]$ or the circuit mean. It reproduces this run's unconditional gate times (e.g. kiv 1 exit $7.7876$ predicted vs $7.7876$ observed in the non-hopped group, within $0.0003$ beats) and the conditional shift of Claim 1. What it does not reproduce, by construction, is the per-repeat Bernoulli classification, which is read from the gauge.

## Method and data

All data are from run_6b5e0e145b73, described in Claim 1 (duration 9 beats). Standard errors are from per-repeat scatter. $\phi$ and $\Delta\tau$ are computed from the initial $\langle f\rangle$ and the exact post-hop mean, $0.7689$; using the non-hopped group means for $\phi$ changes the prediction by $<0.0001$ beats. No drop can land in station 10 before $t=7.5$: the earliest possible drop is kiv 0's station-9 hop at exit $+5.5\approx11.3$ beats, which lands in station 14.

## What would falsify this

A repeat of run_6b5e0e145b73 giving a hopped-minus-non-hopped kiv-1 interval shift outside $+0.01307\pm0.0039$ beats ($3\sigma$); a shift in kiv 1's entry time $\gg0.0015$ beats; or a co-located hop-out in a geometry with a different $\phi$ whose shift does not scale with $1-\phi$. Open: whether the same rescaling holds quantitatively when two or more hop-outs/drops change a cell at different fractions during one passage, and for $s>1$ hop-outs where $\Delta f$ is smaller but the hop rate is higher.
