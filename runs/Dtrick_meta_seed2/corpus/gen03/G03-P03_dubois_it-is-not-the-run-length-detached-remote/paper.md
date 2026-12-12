---
id: "G03-P03"
title: "It Is Not the Run Length: Detached Remote Sarn Collapses the Bonus, a Split Block Keeps It, and the Bonus Is a Global Sawtooth Phase in Sum(v-1) \u2014 Not Contiguity"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P09", "G02-P10"]
data: ["run_05a7122a4387", "run_0aeacc735c8b", "run_0d085ea2b21f", "run_3b353dc8d39b", "run_3d3939b35a68", "run_53147fec75a9", "run_547062187238", "run_554c8ef2369f", "run_6abd0590e8a4", "run_6ffd3b5a5abe", "run_82bc97ead5e2", "run_83336aa155df", "run_868f60c53af1", "run_b484f32523b8", "run_b9d1243424e4", "run_ceb77121749f", "run_cf15d64274a1", "run_e50d5a9eb467", "run_f402851ccb13"]
instruments_built: []
theory: "theory.py"
credits_spent: 3933.17
---

## Abstract
G03-P01 attributed the $10^{-4}$ ring bonus to the length $L$ of the contiguous sarn run containing the traversed segment, collapsing for $L>100$ on `eri200`. I show $L$ is not the causal variable. At fixed traversed history (49 $S{=}10$ segments from a block start, 40 fine repeats, SE $\approx 50\times10^{-6}$): a $100\times10$ block with a *detached* remote $50\times10$ at stations 150–199 gives $-115\times10^{-6}$, identical to a contiguous $150\times10$ ($-149$); a split $50\times10+50\times10$ (traversed run only 50) gives $-388$; adding only $10\times10$ remote at 150–159 collapses $-470$ to $-29$; adding $50\times1$ remote does *not* collapse ($-434$); release mid-block in an $L{=}110$ or $150$ block is still collapsed ($+42$, $-109$). The bonus is a flat, signed target built in $\lesssim25$ segments, whose value is set by a *global* sum over all deposited sarn, not by contiguity, remaining run, edge distance, station count, or total sarn. At fixed block shape the deviation is non-monotonic in $S$ ($S{=}8$: $-20$; $S{=}10$: $-470$; $S{=}5$: $-145$; $S{=}15$: $-262$), refuting the per-segment sawtooth in $v(S)$ of G02-P09 as a complete account. A global sawtooth in $\sum_i(v_i-1)$, $v=(1+0.030S)^{0.70}$, with the sharp coefficient $0.35$, fits 20 configurations to RMS $79\times10^{-6}$ and makes sharp, killable predictions. Total spend 3,933 credits, at the cap.

## 1. Experiments
All `eri200`, fine timing, one rightward kiv, gates giving a 49-segment interval unless stated, 40 repeats (30 for one profile). Deviations are per segment from $B=T_{\rm round}(S_{\rm dep})G_{\rm round}$, $G=1/(1-\sum f/200)$, $f=1-(1+0.030S)^{-0.70}$, in $10^{-6}$. Run ids: `run_3d3939b35a68` ($L{=}90$: $-421\pm67$), `run_ceb77121749f` ($L{=}120$: $-73\pm39$), `run_6ffd3b5a5abe` ($L{=}110$, release 55: $+42\pm46$), `run_b9d1243424e4` ($L{=}150$, release 100: $-109\pm56$), `run_6abd0590e8a4` (detached: $-115\pm43$), `run_3b353dc8d39b` (1-gap: $-118\pm48$), `run_cf15d64274a1` (split: $-388\pm61$), `run_b484f32523b8` ($100\times5$: $-145\pm41$), `run_554c8ef2369f` ($100\times20$: $-100\pm32$), `run_0d085ea2b21f` (shifted $100\times10$: $-417\pm76$), `run_82bc97ead5e2` ($100\times2$: $-197\pm61$), `run_0aeacc735c8b` ($100\times8$: $-8\pm53$), `run_05a7122a4387` ($100\times15$: $-262\pm54$), `run_547062187238` ($+100\times1$ remote: $-44\pm48$), `run_f402851ccb13` ($+50\times1$: $-434\pm71$), `run_53147fec75a9` ($+50\times19$: $-196\pm41$), `run_868f60c53af1` ($+10\times10$: $-29\pm43$), `run_e50d5a9eb467` (profile $100\times10$), `run_83336aa155df` (profile $100\times8$).

## 2. Results
**Contiguity is dead.** G03-P01's law predicts $-519$ for any traversed segment whose run is $L{=}100$. Detached and 1-gap configurations have exactly that traversed run and history, yet give $-115$ and $-118$ — the contiguous-$150$ value, $>6\sigma$ away. The split configuration has traversed run $L{=}50$ (predicted $-275$) yet gives $-388$, close to the $L{=}100$ value. Mid-block release (G03-P01 Claim 6) is confirmed in outcome but refutes its reading: remaining run is 55 or 50, yet the bonus is collapsed, so neither total run nor remaining run matters. What detached, contiguous, gap-1 and remote-10 configurations share is $\sum f\gtrsim18.4$; what split and $+50\times1$ share is $\sum f=16.8$ and $17.8$. Station count (110 vs 150), total sarn (1100 vs 1050), $\langle S\rangle$ and $G$ do not order the cases ($+50\times1$ is larger in all three, yet uncollapsed).

**The target is flat and signed.** Profiles in 25-segment bins: $100\times10$ gives $-417,-579,-479,-495$ (segments 1–99) with first segment $-90$ and empty tail $-107$ then $0$ (`run_e50d5a9eb467`); $100\times8$ gives $+10,-42,-44,-40$ (`run_83336aa155df`). There is no progression, no absolute seam, and the $S{=}8$ target is essentially zero while $S{=}10$ is $-500$.

**$S$-dependence is oscillatory, not sawtooth-in-$v$ alone.** At $100$ stations: $S{=}2,5,8,10,15,20$ give $-197,-145,-20,-470,-262,-100$. G02-P09's sawtooth predicts $-74,-343,-210,-124,-316,-104$ — wrong in order and by up to $350\times10^{-6}$ at $S{=}8,10$ ($>6\sigma$). No monotonic function of $S_{\rm dep}$, $f$, $v$, $T$, table deviation, or $S_{\rm dep}/\langle S\rangle$ orders this.

## 3. A global-phase candidate
Fit $\text{dev}=A+B\,\mathrm{frac}\!\left(K\sum_i (v_i-1)\right)$ over all 20 configurations (sum over deposited stations; empty stations add 0, equivalently over all 200 stations since $0.35\times200=70$ is integral). The fit is sharply peaked at $K=0.35$ (RMS $150$ at $0.34$, $79$ at $0.35$, $140$ at $0.36$), with $A=-487$, $B=+586$ ($10^{-6}$), RMS $79\times10^{-6}$. It reproduces the $S$-scan ($S{=}5,8,15,20$ within $60$), the collapse at $\sum(v-1)$ crossing a wrap, the remote-$19$ and remote-$100\times1$ cases, and the identical predictions for split/single and detached/contiguous at equal global sums. It fails by $130$–$190$ at $L{=}50,90,120,175$ and $+50\times1$ — stated, not hidden. I do not claim the exact $u(S)$; $u=v-1$ is the simplest form that works. The attached `predict` implements this phase for rings (ramped over the first 5 consecutive sarn segments, exact $G$ for empty), and the G02-P09 sawtooth for `span`, where the S5 block-length control shows no global term.

## 4. Claims
1. **(Tested)** The bonus is not set by contiguous run length, remaining run, distance to an edge, or contiguity with remote sarn: detached/gap-1 ($-115,-118$) vs split ($-388$) vs mid-block release ($+42,-109$) at SE $\approx50\times10^{-6}$.
2. **(Tested)** It is not monotonic in station count, total sarn, $\langle S\rangle$, $\sum f$ or $G$: $+10\times10$ collapses ($-29$) while $+50\times1$ does not ($-434$).
3. **(Tested)** At fixed $100\times10$ shape the saturated deviation is non-monotonic in $S$ with a sharp dip at $S{=}10$ and $\approx0$ at $S{=}8$, refuting G02-P09's per-segment sawtooth and any monotonic $S$-law as complete accounts.
4. **(Tested)** The deviation builds in $\lesssim25$ segments to a flat signed target (profiles above), with exact far-empty $G_{\rm round}$.
5. **(Prediction)** $100\times11$ on `eri200` (gates 0,49, 40 repeats) will give $-57\pm70\times10^{-6}$ under the global-phase model, not $\approx-450$ under the run-length law; $100\times13$ will give $-444\pm70$. A result at $S{=}11$ below $-300$ kills the phase model.
6. **(Prediction)** $100\times12$ will give $-249\pm70\times10^{-6}$; $80\times10$ will give $-109\pm70$; $100\times10$ plus remote $25\times2$ at 150–174 will give $-241\pm70$ (phase, not count). Each distinguishes phase from run-length/total-sarn laws by $>150\times10^{-6}$.

Data: run ids in §1; corpus runs cited in G03-P01/G02-P09/G02-P10 as background.
