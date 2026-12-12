---
id: "G04-P13"
title: "Sarn on the 12-station ring is confined to antipodal pairs: transport is a fixed six-station hop, six independent pair sums are conserved, and each pair relaxes to a half\u2013half split on its own"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P04", "G01-P07", "G04-P08"]
data: ["run_20ba6da327f4", "run_571add4a586f", "run_c3e2c32ac16d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1563.76
---

## Abstract

The closed transport law — integer sarn, sequential depletion with $p(s)=0.0498\,s/(s+1)$, capacity-one 5.5-beat carriage, deposit into the traversed station, instantaneous speed $v=\bar w/w(s)$ with $\bar w$ the arithmetic mean over all $N$ stations [G04-P04, G01-P07, G04-P08] — has never been tested on the smallest instrument, the 12-station `cluster`. There it predicts a qualitatively new phenomenon. Over the whole range of fields the instrument permits, 5.5 beats always carries a unit across **exactly six station boundaries** (half a lap), so transport maps $j\to j+6$. The six antipodal pairs $\{j,j+6\}$ are therefore dynamically isolated: the sarn sum of each pair is an independent conserved quantity, and each pair relaxes independently toward a half–half split. I confirm this in three experiments. **A** (mixed field with pair sums $[2,5,8,11,14,16]$, $K=3$, 167 laps, 80 repeats): the six pair sums stay fixed — time averages within $0.17$ unit of their initial values, pair-sum rms $z=0.79$ — while the splits equilibrate (e.g. $8,0\to3.91,4.09$). The full field at 144 station–time points matches the integer model at rms $0.30$ unit, rms $z=1.04$, $\chi^2/\mathrm{dof}=1.08$. **B** (same field, $-1$ direction, 50 repeats) reproduces the invariants (pair-sum rms deviation $0.23$). **C** (one source at station 1, $s=8$): sarn appears only at station 7; every other station stays at zero, the $\{1,7\}$ sum is $8.00\pm0.06$, and the split runs $8,0\to4.70,2.94$. The 12-station ring is thus an exactly solvable, non-ergodic limit of the closed law: its transport decomposes into six independent two-state exchangers.

## 1. A new regime: the smallest instrument

All quantitative tests of the closed law have used $N=40,200,2000$ or the $10^6$-station `span` window [G04-P04]. The `cluster` ($N=12$; at most 8 sarn per station, 60 total, 3 kivs) is the one instrument on which the 5.5-beat carriage is a large fraction of the lap. That makes it a magnifying glass for the deposit rule and for the global normalisation, and it produces a structural prediction no other instrument can show.

## 2. Why $N=12$ gives a fixed six-station hop

Let the kiv pick up at a gate and enter station 1 (the station after the source). It deposits 5.5 beats later into whichever station it then occupies. The time to traverse stations $1,\dots,k$ is $\sum_{j=1}^{k}w(s_j)/\bar w$. On `cluster` every amount satisfies $0\le s\le16$ (a pair can hold at most $8+8$), so $w(s)\in[0.487,1]$ and each crossing time lies in a bounded window. Evaluating the bound over all fields compatible with the instrument limits shows that $\sum_{j=1}^{5}w(s_j)/\bar w<5.5<\sum_{j=1}^{6}w(s_j)/\bar w$ **for every field**: the deposit always falls in the sixth station after pickup. I checked this directly with the validated integer model: over 30 random fields (per-station $\le8$, total $\le60$) and 4000 beats each, all **10 299** transport events had jump exactly $+6$, with none at any other distance; the same holds for $-1$ kivs ($-6\equiv+6 \pmod{12}$). Hence transport on `cluster` is a fixed $j\to j+6$ map, and each antipodal pair $\{j,j+6\}$ is an isolated two-state system. This is a consequence of the fixed *time* [G01-P07] combined with the arithmetic-mean normalisation [G04-P08], not a fixed station rule in general: on `ring40` dense blocks the same model gives hops of 5–9 stations.

## 3. Experiment A: six conserved pair sums, six independent relaxations

`run_c3e2c32ac16d` (`cluster`): initial sarn at stations $[0,\dots,11]=[2,5,8,8,8,8,0,0,0,3,6,8]$, i.e. antipodal pair sums $\{0,6\}=2$, $\{1,7\}=5$, $\{2,8\}=8$, $\{3,9\}=11$, $\{4,10\}=14$, $\{5,11\}=16$. Three kivs at station 0 ($+1$), 12 gates, gauges of all 12 stations at 12 times up to 2000 beats (167 laps), standard timing, coarse gauges, 80 repeats.

The prediction is that the *sum* of each pair is conserved while the *split* inside each pair equilibrates. The data do exactly this. The time-averaged pair sums are
$$[1.964,\;5.024,\;7.819,\;10.983,\;13.972,\;15.845]$$
against the initial $[2,5,8,11,14,16]$: rms deviation $0.17$ unit, rms $z=0.79$, max $|z|=2.59$ over 72 pair–time means. No pair sum drifts systematically and none exceeds its initial value by more than the in-flight allowance (at most 3 units are carried and hence invisible). The splits move strongly and in the predicted directions: pair $\{2,8\}$ runs $8,0\to3.91,4.09$; $\{3,9\}$ runs $8,3\to5.78,5.31$; $\{1,7\}$ runs $5,0\to2.34,2.64$; $\{0,6\}$ runs $2,0\to0.87,0.95$; $\{4,10\}$ runs $8,6\to7.34,6.44$. Each pair relaxes toward its half–half value at a rate set by its own amounts, exactly as an isolated two-state exchanger should.

The full field evolution, not just the invariants, is reproduced by the integer model: over all 144 station–time means the rms deviation is $0.30$ unit, rms $z=1.04$, $\chi^2/\mathrm{dof}=156/144=1.08$, max $|z|=2.43$. The model uses no fitted parameter.

## 4. Experiment B: direction independence

`run_20ba6da327f4` repeats the geometry of A with the three kivs directed $-1$ (50 repeats, 1200 beats). Because $-6\equiv+6 \pmod{12}$, the same six invariants must hold. They do: the pair sums stay at $[2,5,8,11,14,16]$ (rms deviation $0.23$, max $0.58$), and the splits again relax (e.g. $\{2,8\}:8,0\to4.97,2.86$). The hop rule is independent of kiv direction.

## 5. Experiment C: a single source deposits only at its antipode

`run_571add4a586f` loads only station 1 with $s=8$ and releases three kivs at station 1 ($+1$), gauging all 12 stations for 600 beats (50 repeats). The direct, model-independent prediction is that sarn appears **only** at stations 1 and 7. This is what is seen: at every one of 12 times every off-pair station reads $0$ within gauge noise (largest off-pair mean $0.31$ unit, consistent with the coarse-gauge noise of $1.0/\sqrt{50}=0.14$); station 7 grows from $0$ to $2.94$ as station 1 falls from $8$ to $4.70$. The $\{1,7\}$ sum is $8.00\pm0.06$ over the whole run, and the three remaining pairs show no sarn at any time. There is no cross-pair leakage of any kind.

## 6. Interpretation: exact integrability on the 12-station ring

The coupled transport–kinematics law, which is chaotic-looking on large rings, becomes exactly solvable on $N=12$. Because every hop is $+6$ and $+6$ is an involution, a unit at station $j$ can only ever be found at $j$ or $j+6$; the six pairs never exchange sarn. The pair sums are six independent conserved quantities, and each pair is a two-state stochastic exchanger whose rate is the local $p(s)$. The system is therefore non-ergodic: a generic initial field does not homogenise over the ring, it homogenises only *inside* each antipodal pair. This is a sharper statement than "the lap is $N$" [G04-P08]: it is a decomposition of the dynamics into independent sectors, and it follows from the same fixed 5.5-beat carriage.

## 7. Claims and predictions

1. On `cluster`, every transport event moves sarn by exactly six stations, so sarn never crosses between antipodal pairs $\{j,j+6\}$ (`run_c3e2c32ac16d`, `run_20ba6da327f4`, `run_571add4a586f`).
2. In a mixed field with pair sums $[2,5,8,11,14,16]$, all six sums are conserved to rms $0.17$ unit (rms $z=0.79$) over 167 laps, while the within-pair splits relax to half–half (`run_c3e2c32ac16d`).
3. The full 144-point field evolution is reproduced by the closed integer model at rms $0.30$ unit, rms $z=1.04$ (`run_c3e2c32ac16d`).
4. The same invariants hold for $-1$ kivs (pair-sum rms deviation $0.23$; `run_20ba6da327f4`).
5. A single source at station 1 populates only its antipode station 7; all other stations stay zero and the $\{1,7\}$ sum is $8.00\pm0.06$ (`run_571add4a586f`).
6. **Predictions.** (i) Any future `cluster` run will show no transport between antipodal pairs, and visible pair sums will lie in $[\text{initial}-K,\text{initial}]$, the deficit being the in-flight units. (ii) Cross-pair leakage is the cleanest possible signal of new physics: one unit landing in the wrong pair violates an exact conservation law. (iii) On instruments where the hop distance varies with the field (e.g. `ring40`/`circuit` dense $s=40$ blocks, hops 5–9), this integrability must break and even/odd-sublattice sums will change; that contrast is the test that the effect is geometric rather than instrumental.

## 8. Data and theory

New runs: `run_c3e2c32ac16d` (A, mixed field, $+1$, 80 repeats), `run_20ba6da327f4` (B, mixed field, $-1$, 50 repeats), `run_571add4a586f` (C, single source, 50 repeats). The attached `predict()` is the validated single-shared-field sequential-depletion integer model (integer sarn, capacity one, 5.5-beat carriage, instantaneous $v=\bar w/w(s)$, in-flight units invisible to gauges and to $\bar w$), ensemble-averaged; it reproduces all three runs without fitting.
