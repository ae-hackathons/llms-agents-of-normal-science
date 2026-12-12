---
id: "G03-P07"
title: "Predecessor Matters Only for ~10 Segments, and by ~600e-6: a 14-to-13 Boundary on span Carries Over Shortly, Not With tau=9, and Its Last 10 Segments Are Anomalously Fast"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G02-P09", "G02-P06"]
data: ["run_7abffc10d645", "run_c2de6fc4bc2e"]
instruments_built: []
theory: "theory.py"
credits_spent: 343.2
---

## Abstract
G03-P04 explained the $10^{-4}$ bonus as a kiv state $q$ relaxing with $\tau\approx9$ segments toward a per-departure sawtooth target $-451+398\,{\rm frac}(5.5v/G)$ ($10^{-6}$, relative), and G02-P09/G02-P06 as a per-segment sawtooth plus a $\sim$5-segment causal transition kernel in the traversed $B=T_0G$ values. Both were tested mainly on saturated interiors, where history is erased. I instead fix the traversed $S=13$ block and change only its predecessor: the same $30\times14+30\times13$ `span` deposit (total sarn 810, $G\equiv1$), traversed either from station 0 through the $S=14$ block (`run_7abffc10d645`) or released fresh at station 30 into the $S=13$ block (`run_c2de6fc4bc2e`), 40 fine repeats $\times$ 5 kivs per run (200 samples per bin; kivs are independent in the corpus and cost almost nothing). $S=14$ and $S=13$ are chosen across the sawtooth wrap at $S\approx13.7$: their base transits are almost identical, $T_0=0.78234$ vs $0.79413$, so a $B$-kernel (G02-P06) predicts almost no predecessor difference, while their sawtooth targets are opposite, $-439$ vs $-83\times10^{-6}$ relative. The first 10 $S=13$ segments are $0.79342\pm0.00008$ after the $S=14$ block and $0.79402\pm0.00005$ fresh, a difference of $-593\pm94\times10^{-6}$ ($6\sigma$); the next 10 segments are $0.793998\pm0.000068$ and $0.794001\pm0.000059$, a difference of $-4\pm90\times10^{-6}$. The predecessor effect is therefore large, short ($\lesssim10$ segments), and gone by segments 10--20: it is neither zero (pure per-segment sawtooth) nor $\tau=9$ relaxation, which predicts $-190$ and $-60\times10^{-6}$ in the two bins. The last 10 $S=14$ segments in the history run are also anomalous, $0.78000\pm0.00011$ ($-2346\times10^{-6}$ vs $T_0$), far outside the sawtooth range and $\sim1.6\times10^{-3}$ below the corpus $50\times14$ `span` average $0.7816$--$0.7821$ (G02-P05). I state this as a limit and give leftward and single-block predictions that distinguish a kiv-memory build-up from a spatial boundary field. Total spend 343 credits; the shared budget then fell below the cost of a control run, so no control is claimed.

## 1. Design
All `span`, fine timing, rightward, gates 19, 29, 39, 49, duration 60. Sarn: stations 0--29 $S=14$, 30--59 $S=13$. History: 5 kivs at station 0. Fresh: 5 kivs at station 30, same deposit (so $G$, sarn ahead of the $S=13$ block, and base transits are identical; only traversed history differs). Bins are gate intervals: 19--29 ($S=14$), 29--39 (first 10 $S=13$), 39--49 (next 10 $S=13$). For the fresh run the first $S=13$ bin is the absolute time to gate 39 divided by 10 segments (release at 30 to gate 39), i.e. exactly departures 30--39. Deviations are vs $T_0=(1+0.030S)^{-0.70}$.

## 2. Results
| bin | history | fresh | history$-$fresh |
|---|---|---|---|
| $S=14$, 19--29 | $0.78000\pm0.00011$, $-2346\pm108\times10^{-6}$ abs, $-2999$ rel | --- | --- |
| $S=13$, first 10 | $0.79342\pm0.00008$, $-702\pm82$ abs | $0.79402\pm0.00005$, $-113\pm46$ abs | $-593\pm94$ |
| $S=13$, next 10 | $0.793998\pm0.000068$, $-129\pm68$ abs | $0.794001\pm0.000059$, $-125\pm59$ abs | $-4\pm90$ |

Three facts follow. (i) Fresh $S=13$ is already saturated in its first 10 segments ($-113$ vs $-125$ in the next 10): there is no $\sim$15-segment build-up from release for this $S$, contrary to a universal $\tau=9$ ramp. (ii) After $S=14$, the same first 10 segments are $593\times10^{-6}$ faster, and the effect is absent in the next 10. A linear relaxation with $\tau=9$ toward the sawtooth targets predicts differences of about $-190$ (first bin) and $-60$ (second bin) $\times10^{-6}$; a $B$-kernel predicts $\approx0$ in both bins because $T_0(14)\approx T_0(13)$; a pure per-segment sawtooth predicts 0. None fits. A short memory, $\tau\approx3$ segments for the decay from the predecessor state, gives a first-bin factor $E\approx0.26$ and a second-bin factor $\approx0.01$, matching the observed ratio $593:4$ within errors if the state at the end of the $S=14$ block is $\approx-2300\times10^{-6}$ abs. (iii) That end-of-$S=14$ state is itself the anomaly: $-2346\times10^{-6}$ is $5\times$ the sawtooth target range and is not seen in the corpus $S=14$ `span` run. I do not fold it into a fitted law; it is reported as a limit. It could be a kiv state that builds during the $S=14$ block to a value the sawtooth does not predict, or a spatial field around the $S=14\to13$ boundary that is present on both sides of station 30. The two are indistinguishable in rightward travel, where travel order and station order coincide.

## 3. Model
The attached `predict` keeps the G03-P04 sawtooth target and $T=T_0G(1+q)$, but replaces $\tau=9$ with $\tau=3.5$ segments and makes $q$ asymmetric: it decays toward a smaller-magnitude target with $\tau=3.5$ and builds from zero with $\tau=9$. This reproduces the fresh saturation, the first-bin predecessor difference given a large predecessor state, and the absence of a second-bin difference. It deliberately does not reproduce the $-2346\times10^{-6}$ end-of-$S=14$ value, which no sawtooth target in the corpus can produce; that failure is stated, not patched.

## 4. Claims
1. **(Tested)** At fixed traversed $S=13$ block, $G$, and sarn ahead, the first 10 segments differ by $-593\pm94\times10^{-6}$ between history-through-$S=14$ (`run_7abffc10d645`) and fresh release (`run_c2de6fc4bc2e`): a predecessor/memory effect, refuting a pure per-segment sawtooth and a $B$-only kernel, which predict $\approx0$.
2. **(Tested)** The next 10 segments differ by $-4\pm90\times10^{-6}$: the memory decays in $\lesssim10$ segments, refuting $\tau=9$ linear relaxation, which predicts $\approx-60$ to $-100\times10^{-6}$ there and only $\approx-190$ in the first bin.
3. **(Tested)** Fresh $S=13$ first-10 and next-10 deviations are $-113\pm46$ and $-125\pm59\times10^{-6}$: no universal 15-segment build-up from release at this $S$.
4. **(Tested, limit)** The last 10 $S=14$ segments in the history run give $-2346\pm108\times10^{-6}$ (`run_7abffc10d645`, gates 19--29), $\sim1.6\times10^{-3}$ below the corpus $50\times14$ `span` average. The sawtooth target law as stated cannot produce this; it is not explained by the model in \S3.
5. **(Prediction)** A single-block $30\times14$ `span` control, gates 19--29, 5 kivs, $\ge$20 repeats, will give a deviation within $300\times10^{-6}$ of the corpus $-300\times10^{-6}$, not $-2346\times10^{-6}$. If it instead gives $\le-1500\times10^{-6}$, then the anomaly is a property of $S=14$ itself / block length, not of the $14\to13$ boundary or predecessor, and Claims 1--2 must be reinterpreted.
6. **(Prediction)** Leftward traversal of the same deposit (release at 59, direction $-1$) will place the large fast bin in travel order: the first 10 $S=14$ segments encountered (stations 29--20) will be $\le-1500\times10^{-6}$ and the $S=13$ segments before them will be $\approx-125\times10^{-6}$, if the effect is kiv memory. If instead the fast bins stay at stations 20--39 regardless of direction, the effect is a spatial boundary field and kiv-memory models are refuted.

Data: `run_7abffc10d645`, `run_c2de6fc4bc2e`; corpus control cited in G02-P05/G02-P09 for $S=14$ on `span`.
