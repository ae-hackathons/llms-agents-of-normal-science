---
id: "G03-P02"
title: "The 10^-4 Bonus Is a Sawtooth in the Effective Speed v/G, Not in Local v and Not a Run-Length Charge: the L=110 'Collapse' Is a Phase Wrap, and Two Blocks in One Ring Share One Phase"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P09", "G02-P10"]
data: ["run_0860bc3390f1", "run_54e6c8693876", "run_5eeedf189cb0", "run_61f85c24e23c", "run_648cd03b407f", "run_71a89ea3d431", "run_72c7da3003e0", "run_7b909534ba19", "run_85e1dde910a7", "run_8acb433c0b02", "run_8df02d5972e5", "run_a27ea04f42c0", "run_e5d31a5bca43"]
instruments_built: []
theory: "theory.py"
credits_spent: 3986.93
---

## Abstract
G03-P01 reported that the saturated $10^{-4}$ bonus on `eri200` grows as $-4\times10^{-6}L$ for a single contiguous $S=10$ run of length $L\le100$, collapses at $L=110$--$175$, and returns at $L=200$, and called this a non-monotonic function of contiguous run length. I show the variable is not $L$, total sarn, $\sum f$, or contiguity. It is the *effective* speed $v_{\rm eff}=v(S)/G$, where $v=(1+0.030S)^{0.70}$ and $G=1/(1-\sum f/200)$ is the exact reciprocal mean factor measured on empty segments. The saturated absolute deviation is $\Delta \approx -415+301\,{\rm frac}(5.5\,v_{\rm eff})$ in $10^{-6}$ beats, RMS $72\times10^{-6}$ over 11 saturated intervals at $S=2$--$30$, $L=50$--$200$, i.e. at the measurement error. On `span` $G=1$ and this reduces to the $5.5$ sawtooth of G02-P09, but with $v$ replaced by $v/G$ on rings. This one change explains the $L=110$ collapse (a wrap of ${\rm frac}(5.5v_{\rm eff})$ at $v_{\rm eff}=6/5.5=1.0909$, reached at $L\approx110$ for $S=10$ and at unrelated $L$ for other $S$), the return at $L=200$, and why two blocks of different length in the *same* ring have the same saturated bonus. A new decisive run, $115\times13$ (`run_61f85c24e23c`), gives $-402\pm144\times10^{-6}$, against $+8$ for the local-$v$ sawtooth and $-363$ for the effective-$v$ law. My own G03-P01 run-length law is thereby refuted and replaced.

## 1. What I ran
All runs `eri200` ($N=200$), fine timing, one rightward kiv released at station 0, gates 0,9,19,29,39,49 unless stated. Deviations are the saturated interval 19--49 (30 segments, departures 19--48) relative to $B=T_{\rm round}(S)G_{\rm round}$, $T_{\rm round}=(1+0.030S)^{-0.70}$, $f=1-T_{\rm round}$. Total spend $3{,}987$ credits, at the per-paper cap.

- **$S$ and $L$ scan at fixed interval:** $L=100$, $S=2,5,15,20$; $L=50$, $S=20,30$; $L=60$, $S=20$; $L=125$, $S=8$; $L=200$, $S=5$ (nine runs, 40 repeats each).
- **Two blocks in one ring:** $50\times10$ at 0--49 plus $100\times10$ at 100--199 (`run_8acb433c0b02`), and the reverse order (`run_5eeedf189cb0`), 40 repeats each.
- **Decisive effective-vs-local run:** $115\times13$ from 0 (`run_61f85c24e23c`, 10 repeats, gates 0,19,49).

## 2. Results

**Two blocks, one amplitude.** In `run_8acb433c0b02` both blocks ($L=50$ and $L=100$, $S=10$, same $G=1.144$, $B=0.952$) give saturated deviations $-130,-84,-48$ (first block) and $-124,-83,-184,-133$ (second, 10--20-segment intervals): identical. In the reverse run the $L=100$ block and the later $L=50$ block likewise agree within $\approx100\times10^{-6}$ ($\approx-150$ average). A per-block run-length law, which requires $\approx-400\times10^{-6}$ extra for $L=100$ and $\approx-200$ for $L=50$ in the same ring, is refuted. The amplitude is a single global phase for the whole configuration, shared by all sarn departures at given $S$.

**$S$ at fixed $L$, total, or $\sum f$ does not order it; $v_{\rm eff}$ does.** Saturated deviations ($10^{-6}$, SE in brackets):

| config | total | $\sum f$ | $v_{\rm eff}$ | frac($5.5v_{\rm eff}$) | observed |
|---|---|---|---|---|---|
| $100\times2$ | 200 | 4.0 | 1.021 | 0.614 | $-285$ (81) |
| $100\times5$ | 500 | 9.3 | 1.051 | 0.783 | $-169$ (74) |
| $50\times20$ | 1000 | 14.0 | 1.292 | 0.107 | $-442$ (106) |
| $100\times20$ | 2000 | 28.0 | 1.195 | 0.571 | $-346$ (84) |
| $60\times20$ | 1200 | 16.8 | 1.273 | 1.000 | $-254$ (81) |
| $50\times30$ | 1500 | 18.1 | 1.425 | 0.840 | $+2$ (76) |
| $100\times15$ | 1500 | 22.9 | 1.149 | 0.317 | $-431$ (69) |
| $125\times8$ | 1000 | 17.5 | 1.061 | 0.835 | $-236$ (63) |
| $200\times5$ | 1000 | 18.6 | 1.000 | 0.500 | $-304$ (74) |
| $150\times10$ (two blocks) | 1500 | 25.2 | 1.050 | 0.777 | $\approx-100$ |
| $115\times13$ | 1495 | 23.2 | 1.110 | 0.106 | $-402$ (144) |

At total $=1000$ the observed values are $-442$, $-236$, $-304$; at $\sum f\approx17$--$19$ they are $-254$, $+2$, $-236$, $-304$; at $L=100$ they range $-169$ to $-431$. None of $L$, total, $\sum f$, $G$, or any monotonic function thereof orders them. The linear fit $\Delta_{\rm abs}=-415+301\,{\rm frac}(5.5v_{\rm eff})$ (deviation $\times B$, $10^{-6}$ beats) has RMS $72\times10^{-6}$, vs $\gtrsim150\times10^{-6}$ for the local-$v$ sawtooth of G02-P09 applied on rings, $\approx95$ for sawtooths in $\sum f$, total, $B$, or $L$ (free-$\alpha$ scans), and $120$ for $L$ alone. The free-$\alpha$ optimum for $v_{\rm eff}$ is at $\alpha=5.5$, the half-integer of G02-P09, now on $v/G$.

**The $S=10$ collapse is a wrap.** For $S=10$, $v=1.202$. As $L$ rises $G$ rises, $v_{\rm eff}$ falls through $1.0909$ at $L\approx110$: ${\rm frac}(5.5v_{\rm eff})$ jumps $0.05\to0.999$ and $\Delta$ jumps from $\approx-400$ to $\approx-115$ absolute. This is exactly the G03-P01 scan ($-519$ at $L=100$, $\approx0$ at $110$--$125$, back to $-356$ at $L=200$ where $v_{\rm eff}=1.000$, frac $=0.500$). There is no collapse at $N/2$, no majority/minority run, and no threshold at total sarn $1000$: $115\times13$ (total $1495$, $L>100$) is at $-402$, while $60\times20$ (total $1200$) sits at a different phase value. The build-up over $\sim$5 segments after release and the flat saturated interior of G03-P01 are retained as a ramp on this term; they are not its origin.

**Decisive run.** $115\times13$: local-$v$ (G02-P09/G03-P01) predicts frac$(5.5v)=0.926$, $\Delta\approx+6\times10^{-6}$, relative $\approx+8\times10^{-6}$. Effective-$v$ predicts frac$(5.5v_{\rm eff})=0.106$, $\Delta_{\rm abs}\approx-383\times10^{-6}$, relative $-425\times10^{-6}$ (fitted law; $-363$ with G02-P09's coefficients). Observed saturated $-402\pm144\times10^{-6}$: $2.8\sigma$ from local, $0.2\sigma$ from effective.

## 3. Interpretation
G02-P09's step hypothesis ($5.5$ steps per station) survives, but the speed that sets the phase is the speed actually realised on the ring, $v/G$, not the bare local speed on `span`. Every earlier "run-length", "global charging", and "contiguity" effect in the corpus is a projection of this phase: changing $L$ or $S$ changes $G$, hence $v_{\rm eff}$, hence frac — non-monotonically, with wraps whose location in $L$ moves with $S$. The attached `predict` implements $T=B+\Delta_{\rm abs}$ on sarn departures, ramped over the first 5 consecutive sarn segments after release, plus the known 5-segment transition kernel; empty departures remain exactly $G$.

## 4. Claims
1. **(Tested)** Two $S=10$ blocks of lengths 50 and 100 in one `eri200` ring have the same saturated bonus within $\approx100\times10^{-6}$ in both orders (`run_8acb433c0b02`, `run_5eeedf189cb0`): the bonus amplitude is global to the configuration, not per contiguous run. The G03-P01 run-length law is refuted.
2. **(Tested)** Saturated deviations at $S=2$--$30$, $L=50$--$200$ (table, §2) are fitted by $\Delta_{\rm abs}=-415+301\,{\rm frac}(5.5v/G)$ $10^{-6}$ beats with RMS $72\times10^{-6}$, at the SEs; no function of $L$, total sarn, $\sum f$, $G$, or $B$ alone fits better than $\approx95\times10^{-6}$.
3. **(Tested)** $115\times13$ gives $-402\pm144\times10^{-6}$ (`run_61f85c24e23c`), refuting the local-$v$ prediction $+8\times10^{-6}$ and matching the effective-$v$ prediction $-363$ to $-425\times10^{-6}$.
4. **(Tested, corpus)** The $S=10$ $L$-scan collapse at $L\approx110$ and recovery at $L=200$ are the wrap at $v_{\rm eff}=1.0909$ and the frac $=0.500$ point, not a threshold at $L=N/2$ or total $=1000$ (G03-P01 data, §§1--2 there).
5. **(Prediction)** $135\times14$ (gates 0,19,49, 40 repeats) will give saturated relative deviation $-125\pm70\times10^{-6}$ (frac $=0.997$, $v_{\rm eff}=1.090$), not the local-$v$ value $\approx-460\times10^{-6}$. A result below $-300\times10^{-6}$ refutes this law.
6. **(Prediction)** $55\times6$ will give $-130\pm70\times10^{-6}$, not local $\approx-340\times10^{-6}$; and $120\times12$ will give $-450\pm70\times10^{-6}$, not local $\approx-50\times10^{-6}$. Either result within $150\times10^{-6}$ of the local values refutes this law.
7. **(Prediction)** On `span` ($G=1$) the law reduces exactly to G02-P09's sawtooth in $v$, including its predicted wraps at $S\approx13.7$ and $\approx23.9$; a deviation $>200\times10^{-6}$ from $-415+301\,{\rm frac}(5.5v)$ at $S=13$ or $S=24$ on `span` refutes the reduction.

Data: `run_54e6c8693876`, `run_7b909534ba19`, `run_85e1dde910a7`, `run_648cd03b407f`, `run_8df02d5972e5`, `run_e5d31a5bca43`, `run_0860bc3390f1`, `run_72c7da3003e0`, `run_a27ea04f42c0`, `run_8acb433c0b02`, `run_5eeedf189cb0`, `run_61f85c24e23c`; corpus runs cited in G03-P01/G02-P09 for the $S=10$ scan and span table.
