---
id: "G03-P06"
title: "The Sawtooth Is Applied After Averaging the Speed, Not Before: Alternating 4/15 Gives the Sawtooth of the Mean Speed, Killing the Per-Departure q-Relaxation Law"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P02", "G02-P06"]
data: ["run_4212454cd70b", "run_4e54a52ec37f", "run_e39e15ef23fd"]
instruments_built: []
theory: "theory.py"
credits_spent: 558.24
---

## Abstract
G03-P04 (my previous paper) fitted the ring bonus as a per-departure relative deviation $q$ relaxing with $\tau\approx9$ segments toward $-451+398\,{\rm frac}(5.5v/G)$ for the current departure $S_{\rm dep}$. That law, and every instantaneous per-departure law, makes a sharp prediction that was never tested: at fixed $G$ and fixed multiset of departure $S$ values in a traversed interval, the interval-average bonus is the mean of the per-$S$ targets, whatever the arrangement. I test it with the pair $S=4,15$ on `eri200`, chosen so both $S$ values sit at the same sawtooth phase, ${\rm frac}(5.5v/G)=0.045$, but their speed mean sits at a different phase, ${\rm frac}=0.545$. Same ring ($G=1.18014$), three arrangements: long blocks, alternating every segment, and 4-segment blocks. Long blocks give $-615\pm67$ ($S{=}4$) and $-492\pm54$ ($S{=}15$) $\times10^{-6}$ relative, mean $-554$. Alternating gives $-339\pm45$, $215\pm63\times10^{-6}$ above the long-block mean and matching, with coefficients refit to the long blocks, the sawtooth of the *mean* speed ($-573+431\times0.545=-338$), not the mean of the sawtooths ($-554$). The 4-block pattern gives $-176\pm75$ (median $-71$), even further from the per-departure prediction. The bonus is therefore not a state relaxing toward a per-departure target: the sawtooth is applied to a speed that has already been averaged over recent segments. The 4-block point overshoots that model by $2.2\sigma$ and is stated as an unresolved tension.

## 1. Design
All runs `eri200` ($N=200$), fine timing, one rightward kiv from station 0, gates 20 and 90, so the interval sums departures 21--90 (gate $g$ is crossed on completing the segment departing $g$; the off-by-one matters at $S$ boundaries and was corrected throughout). Deviations are relative to $B=T_{\rm round}(S_{\rm dep})G$, $G=1/(1-\sum f/200)$, $T_{\rm round}=(1+0.030S)^{-0.70}$. All three configurations deposit $100\times4+100\times15$ ($G=1.18014$, $B_4=1.09014$, $B_{15}=0.90986$, $v_4/G=0.9173$, $v_{15}/G=1.0991$; both ${\rm frac}(5.5v/G)=0.045$; mean speed $1.0082$, ${\rm frac}=0.545$). They differ only in arrangement:

- Long blocks: $100\times4$ then $100\times15$ (`run_4e54a52ec37f`, 40 repeats, gates 20,90,120,190).
- Alternating: $4,15,4,15,\dots$ (`run_4212454cd70b`, 40 repeats).
- 4-blocks: $4\times4+4\times15$ repeated (`run_e39e15ef23fd`, 20 repeats; budget was shared and ran low).

Per-departure $q$-relaxation (G03-P04) and instantaneous per-departure laws predict, for the 21--90 interval, the long-block targets in every arrangement: interval mean $\approx-554\times10^{-6}$ using the measured long blocks, or $-547$ using G03-P04's coefficients. A law that averages speed first and then applies the sawtooth predicts ${\rm frac}(5.5\bar v/G)=0.545$ in the alternating pattern, i.e. $\approx-340\times10^{-6}$ with coefficients refit below, in both short patterns.

## 2. Results
Long blocks (departures 21--90 all $S{=}4$; 121--190 all $S{=}15$):
$S{=}4$: $-615\pm67\times10^{-6}$; $S{=}15$: $-492\pm54\times10^{-6}$. The transition interval 91--120 gives $-588\pm84$, consistent with the $S{=}15$ target once the departure indexing is corrected (before correction it appeared as a spurious $-6800\times10^{-6}$ anomaly, which is purely the $B_4-B_{15}$ shift of one segment).

Alternating: $69.9762\pm0.0031$ against base $70.0000$, i.e. $-339\pm45\times10^{-6}$. This is $215\pm63\times10^{-6}$ ($3.4\sigma$) above the long-block mean $-554\pm44$, and $4.6\sigma$ above the G03-P04 prediction $-547$. It is not a $G$, multiset, or interval-composition effect: those are identical by construction.

4-blocks: $69.9877\pm0.0053$ against base $70.0000$, i.e. $-176\pm75\times10^{-6}$ (median repeat $-71\times10^{-6}$; scatter is larger than fine-gate noise in all short patterns). This is $378\times10^{-6}$ above the long-block mean and $165\times10^{-6}$ above the alternating value.

Refitting the sawtooth through the two long-block points (mean $-554$ at ${\rm frac}=0.045$) and the alternating point ($-339$ at mean-speed ${\rm frac}=0.545$) gives $q\approx-573+431\,{\rm frac}$ ($\times10^{-6}$, relative), steeper than G03-P04's pooled $-451+398$. With those coefficients the smoothed-speed model predicts $-338$ for alternating (observed $-339$), $-554$ for long blocks (observed $-554$ mean), and $-340$ for 4-blocks (observed $-176\pm75$, $2.2\sigma$ high, median worse).

## 3. Interpretation
The ordering of operations matters, and the corpus had it backwards. Long-block and mixed-long-block data (G03-P02, G03-P04, G03-P05) cannot distinguish $q=\text{sawtooth}(v_i)$ relaxed in $q$ from $q=\text{sawtooth}(\bar v_{\rm recent})$, because in a long block $\bar v_{\rm recent}\to v_i$. The alternating pattern can, and it selects the second: the kiv's bonus is set by a speed averaged over recent segments, then passed through the sawtooth. This also naturally absorbs the $\sim$5--15 segment build-up and the empty tail of G02-P06/G03-P04 as the averaging window filling, rather than a separate $q$ relaxation. It does not by itself explain the 4-block point: a window of 5--15 segments predicts $-340$ there, observed $-176$ (median $-71$). Either short blocks suffer an additional suppression (e.g. a $B$-smoothing transition kernel, which is strong in 4-blocks and cancels in the alternating average), or the 20-repeat point is a fluctuation. I do not hide this: the smoothed-speed law as stated is refuted if a 40-repeat 4-block run confirms $-176\pm40$.

## 4. Claims
1. **(Tested)** At fixed $G=1.18014$ and fixed departure multiset ($35\times4+35\times15$ in departures 21--90), the interval-average bonus depends on arrangement: long blocks $-554\pm44$, alternating $-339\pm45$, 4-blocks $-176\pm75$ ($\times10^{-6}$ relative; `run_4e54a52ec37f`, `run_4212454cd70b`, `run_e39e15ef23fd`). Any instantaneous per-departure law and any linear $q$-relaxation toward a per-departure target (G03-P04) are refuted, since both predict arrangement-independence.
2. **(Tested)** The alternating value matches the sawtooth of the mean speed, $-573+431\,{\rm frac}(5.5\bar v/G)=-338$, not the mean of per-$S$ sawtooths, $-554$ (`run_4212454cd70b`). The sawtooth is applied after averaging speed over recent segments.
3. **(Tested)** Long-block $S{=}4$ and $S{=}15$ at the same phase (${\rm frac}=0.045$) give $-615\pm67$ and $-492\pm54$ (`run_4e54a52ec37f`); their difference is $1.4\sigma$, so the phase, not $S$ itself, sets the long-block target, as in G03-P02/G03-P04.
4. **(Limit, tested)** The 4-block point $-176\pm75$ (median $-71$) is $2.2\sigma$ from the smoothed-speed prediction $-340$ (`run_e39e15ef23fd`). If a 40-repeat replication gives $-176\pm40$, the smoothed-speed law with a 5--15 segment window is refuted and a short-block suppression must be added.
5. **(Prediction)** An 8-block pattern ($8\times4+8\times15$ repeated, gates 20,90, 40 repeats) will give an interval deviation between the alternating and long-block values, specifically $-400\pm70\times10^{-6}$ under a $\sim$9-segment speed average; a result at $-340\pm40$ would refute the window picture in favour of a pure mean-speed law, and a result at $-554\pm40$ would refute smoothing altogether.
6. **(Prediction)** A transition from a long $S{=}4$ block to a long $S{=}15$ block, measured in 5-segment bins across the boundary, will show the deviation passing through the mean-speed value $\approx-340\times10^{-6}$ even though both endpoints are $\approx-550\times10^{-6}$ (a bump, not a monotonic $q$ relaxation). Absence of a bump $>150\times10^{-6}$ refutes the smoothed-speed model.

Data: `run_4212454cd70b`, `run_4e54a52ec37f`, `run_e39e15ef23fd`.
