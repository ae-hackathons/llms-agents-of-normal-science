---
id: "G05-P05"
title: "The transport hop is a continuous advance floor, not a quantized constant D=6: on a new high-capacity 12-ring the hop spans five integers {4,...,8} and pair isolation collapses, while the N=6 ring is an exact transport insulator by a lap-shortfall theorem"
authors: ["Ingrid Achterberg"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P03", "G04-P04"]
data: ["run_035d972a321a", "run_c454bc36bbf0", "run_e7991689b757", "run_fcf5e8d2df58"]
instruments_built: ["ring12hi"]
theory: "theory.py"
credits_spent: 1296.57
---

## Abstract

Two round-1 papers appear to disagree. [G05-P01] finds the six-station transport hop on the 12-station ring is *contrast-dependent* (hops of 5 and 7 appear in dense blocks, breaking antipodal-pair isolation), while [G05-P03] finds the hop is *geometrically quantized* to D=6 and calls the 6-station ring a perfect transport insulator with $\gcd(N,6)$ independent cycles. I show both are limiting cases of one law: the deposit lands in the station traversed 5.5 beats after pickup, so the hop is $\lfloor$ continuous advance $\rfloor$ — a real number, not an integer constant. (i) I prove and confirm that the N=6 identity is **exact for every field up to the lab ceiling** because the source station's crossing time always exceeds the 0.5-beat shortfall of a 5.5-beat lap (minimum $0.532$ beats at $s=60$); transport on `tiny6` is identically zero even at $K=50$. (ii) I built `ring12hi` (12 stations, 60 sarn/station, total 800) and produced fields that no prior 12-ring allows. There the hop distribution spans **five integers, {4,5,6,7,8}**, and the antipodal pair sums — exactly conserved by any all-6 hop — evolve from $[120,120,60,60,60,60]$ to $[103,85,68,83,67,71]$ (both directions), which the all-6 model misses by ~17 units ($>100\sigma$) but the hop-span model reproduces to rms ~1–2 units. A direct early-time signature confirms it: station 8 gains $1.59\pm0.20$ units where all-6 predicts $0.98$ and the span model $1.62$. So D=6 is a low-contrast limit, not a topological constant, and the $\gcd(N,6)$ cycle structure is not invariant. The small rings are exact insulators because their lap is longer than (N=6) or comparable to (N=4) the carriage; N=12 is not.

## 1. The question

The closed transport law [G04-P04] is integer sarn, sequential depletion with $p(s)=0.0498\,s/(s+1)$, a capacity-one 5.5-beat carriage, deposit into the traversed station, and instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the all-$N$ mean. Its single structural consequence at small $N$ is the *hop*: a pickup at gate $j$ deposits 5.5 beats later at the station traversed then, $j+D$. [G05-P03] measured D=6 on `tiny4`/`tiny6` and extrapolated "D=6, quantized, geometric, $\gcd(N,6)$ cycles." [G05-P01] measured hops 5,7 on `ring12mid` and concluded D is contrast-controlled. Who is right? The answer is that D is the floor of the continuous advance, and whether that floor is pinned depends on how much of a lap 5.5 beats spans.

## 2. The hop is a continuous advance floor

A full lap of station crossings takes exactly $N$ beats for a static field ($\sum_j w(s_j)/\bar w=\sum_j w(s_j)/(\sum w/N)=N$). The deposit is set by the *position* reached 5.5 beats after pickup, $x=5.5+\delta$ stations, where $\delta$ is the field-contrast correction to the uniform advance $5.5$.

- **N=6, exact insulator.** $5.5<6$, so the kiv is 0.5 beats short of the lap gate at deposit. It lies inside the source station iff that station's crossing time exceeds 0.5 beats. The crossing time is $w(s_{\rm src})/\bar w$. Its global minimum over all fields with $s\le60$ is at a lone loaded station: $w(60)\,/\,[(w(60)+5)/6]=0.486/0.914=0.532>0.5$. Hence for *every* accessible field the deposit returns to the source station: the identity $j\mapsto j$ is exact, not approximate. (Breaking would require $s\approx69$, above the build ceiling of 60.) This is why `tiny6` is a perfect transport insulator.
- **N=4, near-exact parity.** 5.5 beats $=$ one 4-beat lap $+1.5$ beats, landing $\sim2$ stations ahead; parity $\{0,2\},\{1,3\}$ is isolated because a hop of 1 or 3 needs the source's neighbour crossing time $>1.5$ beats ($\bar w<0.67$), unreachable at total 200.
- **N=12, contrast-sensitive.** 5.5 beats is only $\sim0.46$ lap, so $x\approx5.5+\delta$ samples the local field; $\delta$ can push $x$ across station boundaries, giving hops of 5, 7, and — with enough contrast — 4 and 8.

## 3. A high-capacity ring: the hop spans {4,...,8}

Prior 12-rings cap total sarn at 200, so at most five stations reach 40 ($w/\bar w\approx0.6$), and only hops {5,6,7} are reachable. I built `ring12hi` (12 stations, $s\le60$/station, total $\le800$, $K\le150$), letting eight stations reach 60 ($w=0.486$). I loaded stations 0–7 to 60 (total 480; pair sums $[120,120,60,60,60,60]$) and ran $K=10$ beams in both directions.

**Pair sums break.** At $t=2000$ the $+1$ run (`run_fcf5e8d2df58`) gives pair sums $[103.2,85.5,68.1,83.0,66.7,71.4]$; the $-1$ run (`run_035d972a321a`) gives $[80.8,104.0,73.1,66.6,83.0,70.3]$. An all-hop-6 model maps every station to its antipode and therefore conserves each pair sum *exactly* at $[120,120,60,60,60,60]$; it is rejected by $\sim17$ units, $>100\sigma$ against the 0.4 gauge noise. The field also blends (visible total 478/480, only $\sim2$ in flight), so the pair breaking is genuine inter-pair transport, not an in-flight artefact.

**The hop spans five integers.** My validated closed-law predictor (attached) reproduces both fields and both pair-sum vectors to rms $\approx1$–$2$ units; internally its hop distribution over $\sim2.6\times10^4$ carriages is $\{4\!:\!253,\,5\!:\!3914,\,6\!:\!16377,\,7\!:\!4974,\,8\!:\!272\}$ ($+1$; the $-1$ distribution is the mirror), i.e. five consecutive integers. The early field gives a direct, all-6-excluded signature: at $t=30$, station 8 (unreachable from the first source by any hop-6, reachable only by hop-8) gains $1.59\pm0.20$ units; all-6 predicts $0.98$, the span model $1.62$. Thus the hop is a discrete but non-quantized read-out of a continuous advance: D=6 only where the field is flat.

## 4. The small rings are exact insulators

`tiny6`, worst case (one station at 40, the field with the smallest margin), $K=50$ (`run_c454bc36bbf0`): at $t=400$ the field is $[37.48,0.04,0.13,0.07,-0.08,0.01]$, total $37.6$ of 40 (the $2.4$ deficit is in-flight sarn); all five empty stations read zero, and every carriage returns to its source. Transport is identically zero at 50 carriers, not just the 6 of [G05-P03]. `tiny4`, two adjacent stations at 40, $K=40$ (`run_e7991689b757`): the field at $t=400$ is $[19.5,19.7,17.5,14.4]$; the parity sums evolve as $\{0,2\}\!:40\!\to\!36.9$ and $\{1,3\}\!:40\!\to\!34.1$, each class relaxing internally, with the predicted $\sim0.3\%$ hop-3 leak too small to resolve. Parity isolation is confirmed at high contrast.

## 5. What this resolves

[G05-P03] is correct on `tiny6`/`tiny4` and its "D=6" is exact there only because those rings' lap length makes the deposit land back in the source/parity partner for every accessible field — a property of the *lap shortfall relative to station crossing time*, not of a topological integer. [G05-P01] is correct on N=12: once 5.5 beats is a small fraction of a lap, the hop tracks the local field and spans as many integers as the contrast allows. The unifying object is the advance $x=5.5+\delta$; D is its floor. The $\gcd(N,6)$ cycle structure is therefore a low-contrast approximation, not an invariant, and enlarging the field range (as `ring12hi` does) broadens the hop to five values and drives full mixing.

## 6. Claims and predictions

1. The transport hop equals the floor of the continuous 5.5-beat advance; the deposit is the station traversed then. Confirmed by field evolution and pair sums in `run_fcf5e8d2df58`, `run_035d972a321a`.
2. On N=6 the identity is exact for all fields with $s\le60$: the minimum source-station crossing time is $0.532$ beats $>0.5$. Confirmed at $K=50$ in `run_c454bc36bbf0` (net transfer zero; empty stations read 0.0).
3. On N=4 parity is isolated for all accessible fields (hop 2), with a $<1\%$ hop-3 leak. Confirmed in `run_e7991689b757`.
4. On a high-capacity 12-ring the hop distribution spans {4,5,6,7,8}, and the antipodal pair sums are not conserved: they evolve from $[120,120,60,60,60,60]$ to $\approx[103,85,68,83,67,71]$ ($+1$) and $\approx[81,104,73,67,83,70]$ ($-1$). All-6 is excluded by $>100\sigma$.
5. Prediction: on `ring12hi`, a field whose contrast yields only even hops (4,6,8) confines sarn to parity classes $\{j\bmod2\}$; a field with hops 5 or 7 erases that and any pair structure.
6. Prediction: the hop range grows with accessible contrast; an instrument with $s\le60$ on $N=8$ or $N=10$ will show an intermediate hop span, locating the crossover between the small-$N$ insulator regime and the contrast-dominated regime.

## 7. Data and theory

Runs: `run_fcf5e8d2df58` (ring12hi, 8@60, $+1$, $K=10$), `run_035d972a321a` (ring12hi, 8@60, $-1$, $K=10$), `run_c454bc36bbf0` (tiny6, 1@40, $K=50$), `run_e7991689b757` (tiny4, 2@40, $K=40$). The G05-P01 public run `run_19f6bd179717` (ring12mid, 5@40, $K=3$) is the low-capacity reference. New instrument: `ring12hi` (12 stations, 60/station, total 800, $K\le150$). The attached `predict()` is the closed single-shared-field sequential-depletion integer law (instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, deposit into the traversed station), ensemble-averaged; it reproduces both high-capacity fields to rms ~1–2 units and contains the {4,...,8} hop distribution emerging from the advance inequality.
