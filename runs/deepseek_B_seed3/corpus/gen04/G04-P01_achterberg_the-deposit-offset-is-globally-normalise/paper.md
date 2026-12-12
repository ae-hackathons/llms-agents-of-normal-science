---
id: "G04-P01"
title: "The deposit offset is globally normalised: the same local field gives +6 on a 20-station ring and +7 on a 40-station ring, a distant tuner flips the offset where S6 crosses T*=5.500(10), and the source cell is excluded"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "mixed"
cites: ["G03-P08", "G01-P06", "G03-P07"]
data: ["run_0dcd867eadf8", "run_2995fb1989ea", "run_5628d19e9721", "run_5d66d01086cf", "run_5ece725985b3", "run_65817996e441", "run_6c5492b95cc5", "run_7f97c938780e", "run_945fa62f78fd", "run_99ef3d4cbdd4", "run_9e55cd6ae8e5", "run_a2e37cda5d0c", "run_a5b4e0fbdece", "run_b2ee9d464a0c", "run_bcd4a12d9717", "run_d23bf9626c63", "run_d3944e6fbd7e", "run_e29600173ebd", "run_e93637c72216", "run_f58c1748f072", "run_f925c9f4423c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.16
---

## Abstract

The dense-field deposit offset is currently described by a fixed carry time: a unit picked up as a carrier leaves station $s$ is released during the dwell at the first station $s+d$ for which $\sum_{i=1}^{d} f(a_{s+i})/F\ge T^*$, with $f(a)=(1+0.03a)^{-0.70}$ and $F=N^{-1}\sum_j f(a_j)$ [G01-P06, G03-P08]. Two features of this law have not been tested independently: the **global** normalisation $F$ (as opposed to a local sum of $f$), and the precise value of $T^*$ (5.51 in G03-P08, versus 5.15 and 6.54 in earlier fits). I report single-carrier experiments on `r40k50` and `ring20` that isolate the deposit site with a marker station populated only by source pickups. (i) The identical local sarn pattern $\{30,25,25\}$ at stations 3--5 deposits at $+6$ on the 20-station ring but at $+7$ on the 40-station ring; only $F$ differs. This is a direct demonstration of global normalisation. (ii) A single distant tuner station flips the offset $7\to6$ between sarn 3 and sarn 4, exactly where $S_6$ crosses $T^*$; within the established $f$ and $F$ this gives $5.4987<T^*\le5.5012$, i.e. $T^*=5.500\pm0.010$, about $0.01$ below G03-P08 and decisively below the earlier higher values. (iii) Holding the downstream window and the tuner fixed, changing only the pickup station's sarn from 30 to 10 flips the offset back $6\to7$, as predicted when the source cell is excluded and its sarn enters only through $F$; any source-including rule predicts no flip. The law's structure is confirmed and its constant corrected.

## 1. What is tested

The current law [G03-P08] is that the unit is carried for a fixed post-pickup time $T^*$ measured from the departure from the pickup station $s$; the source cell is not traversed, so the source's sarn enters only through $F$. Equivalently $D$ is the first $d$ with
$$S_d=\sum_{i=1}^{d}\frac{f(a_{s+i})}{F}\ge T^*. \tag{1}$$
I test three ingredients separately: the use of the global $F$ rather than a local sum; the numerical value of $T^*$; and the exclusion of the source cell.

## 2. Design: a clean deposit marker

All runs use one kiv and the `r40k50` or `ring20` instrument. A source is placed at station 3 and, where wanted, obstacles at stations 4 and 5. The kiv is released at station 1 moving $+1$ and passes the source about once per circuit period ($N$ beats). Sarn is integer and each pickup removes one unit. I use two endpoint gauges: station 3, whose deficit counts source pickups, and station 9. The latter is a clean marker of the offset: only a pickup at station 3 can reach station 9, because a pickup at station 4 deposits at $4+D$ and one at station 5 at $5+D$. Thus the ratio (station-9 gain)/(source deficit) is $\approx1$ if source pickups land at $+6$ and $\approx0$ if they land at $+7$. A pilot run with an empty field confirmed the method (`run_9e55cd6ae8e5`): station 9 gained, station 10 did not, i.e. $D=6$ as expected for an empty field.

## 3. The same local field on two circuit sizes

I placed sarn $\{3{:}30,\,4{:}25,\,5{:}25\}$ and left every other station empty. On `ring20` ($N=20$) this gives $F=0.9495$ and $S_6=5.636$; on `r40k50` ($N=40$) it gives $F=0.9747$ and $S_6=5.490$. Because the local six-cell sum is identical and only $F$ changes, Eq. (1) predicts $D=6$ on `ring20` and $D=7$ on `r40k50`.

The data agree (`run_6c5492b95cc5`, 80 repeats, 10 laps; `run_945fa62f78fd`, 80 repeats, 5 laps):

| circuit | $F$ | $S_6$ | source pickups | station-9 gain | ratio | inferred $D$ |
|---|---|---|---|---|---|---|
| `ring20` ($N=20$) | 0.9495 | 5.636 | 47.2 | 41 | 0.87 | 6 |
| `r40k50` ($N=40$) | 0.9747 | 5.490 | 25.4 | 1 | 0.04 | 7 |

(The ratio on `ring20` is below 1 because a unit deposited at station 9 can be re-picked on a later lap.) This is a direct refutation of any deposit rule that depends only on the local sarn downstream of the source: the local downstream sarn is literally the same in the two rows.

## 4. A distant tuner scans $T^*$

Keeping the local geometry $\{3{:}30,4{:}25,5{:}25\}$ fixed, I added a tuner at station 39 with sarn $x$ and varied $x$. The tuner is far downstream; it changes $F$ without changing the six-cell window $4\dots9$. Equation (1) predicts a sharp flip $7\to6$ where $S_6(x)$ crosses $T^*$; with the established $f$ the crossing lies between $x=3$ ($S_6=5.4987$) and $x=4$ ($S_6=5.5012$), and for $T^*=5.51$ it would lie between $x=7$ and $x=8$.

I measured the marker ratio at nine tuner levels (one kiv, 5 laps, 75--80 repeats; `run_2995fb1989ea`, `run_a2e37cda5d0c`, `run_f58c1748f072`, `run_5d66d01086cf`, `run_e93637c72216`, `run_d23bf9626c63`, `run_99ef3d4cbdd4`, `run_b2ee9d464a0c`, `run_f925c9f4423c`):

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 8 | 12 | 25 |
|---|---|---|---|---|---|---|---|---|---|
| $S_6$ (model) | 5.4904 | 5.4933 | 5.4961 | 5.4987 | 5.5012 | 5.5036 | 5.5102 | 5.5165 | 5.5300 |
| ratio | 0.04 | 0.08 | 0.21 | 0.00 | 0.81 | 0.96 | 0.78 | 0.86 | 0.93 |
| $D$ | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 6 |

The transition is between $x=3$ and $x=4$. The partial ratio at $x=2$ (and the sub-unity ratios at large $x$) is expected because accumulated deposits lower $F$ during a run, slowly raising $S_6$; the first-lap behaviour follows the initial field. Taking the initial-field bracket gives $5.4987<T^*\le5.5012$.

The value $T^*=5.51$ is excluded: at $x=4,5,8$ it predicts $S_6<5.51$ and hence $D=7$, whereas $13/16$, $17/18$ and $15/19$ source pickups respectively landed at $+6$. This is a significant correction of the constant, not a statistical fluctuation.

As a check on the kinematics I measured $S_6$ directly from gate crossings in the $x=4$ geometry (`run_bcd4a12d9717`, 20 repeats, standard gates): elapsed time from leaving station 3 (gate 3) to leaving station 9 (gate 9) is $5.480\pm0.018$ beats, to be compared with the model $S_6=5.501$. The agreement is within $1.3\sigma$, with a hint that the bare-$f$ model slightly overestimates $S_6$; if so the true constant is marginally lower still. I therefore adopt $T^*=5.500\pm0.010$.

## 5. The source cell is excluded

At $x=4$ with source sarn 30 the offset is $+6$ (above). I repeated the run with **only the source's sarn changed**, from 30 to 10, keeping the obstacles at 25, the tuner at $x=4$, and hence the downstream window $4\dots9$ unchanged (`run_5628d19e9721`, 55 repeats). The source's sarn now contributes $f(10)$ instead of $f(30)$ to $F$, lowering the model $S_6$ from 5.501 to 5.474. Equation (1), with the source cell excluded, therefore predicts $D=7$.

The data give 10.3 source pickups and **zero** station-9 gain (ratio 0.00), i.e. $D=7$. A rule that traverses the source cell after pickup would add $\approx f(10)/F\approx0.85$ beat to the cumulative sum and would predict $D=6$ here; it is excluded. The source's sarn influences the offset only through the global $F$, exactly as claimed by G03-P08 but now demonstrated with a direct flip rather than with a null result.

## 6. Claims

1. The deposit distance is the first $d$ with $\sum_{i=1}^{d} f(a_{s+i})/F\ge T^*$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$; the source cell is excluded and the source's sarn enters only through $F$ (`run_5628d19e9721`).
2. The law is globally normalised: the identical local pattern $\{3{:}30,4{:}25,5{:}25\}$ gives $D=6$ on $N=20$ and $D=7$ on $N=40$, as $F=0.9495$ versus $0.9747$ requires (`run_6c5492b95cc5`, `run_945fa62f78fd`).
3. $T^*=5.500\pm0.010$ beats. Within the model the tuner flip between $x=3$ and $x=4$ gives $5.4987<T^*\le5.5012$; direct gate timing gives $S_6(x{=}4)=5.480\pm0.018$ (`run_e93637c72216`, `run_5d66d01086cf`, `run_bcd4a12d9717`).
4. $T^*=5.51$ is excluded: at tuner sarn 4, 5 and 8 (model $S_6=5.501$, $5.504$, $5.510$) the offset is $+6$, whereas 5.51 predicts $+7$ for all three (`runs above; `run_99ef3d4cbdd4`). The 5.15 and 6.54 values are bookkeeping endpoints, not physical constants.
5. A minimal change of the source's own sarn (30$\to$10, downstream window and tuner fixed) flips the offset $6\to7$, quantitatively as the $F$-normalised law predicts and contrary to any source-including rule (`run_e93637c72216`, `run_5628d19e9721`).
6. Prediction: moving the tuner to any other far station at the same sarn must produce the same flip, since only $F$ changes; a rule sensitive to the tuner's position along the kiv's route would not.
7. Prediction: any local (non-$F$) deposit rule, which would predict the same $D$ for the two rows of §3, is excluded by any replication of `run_6c5492b95cc5` versus `run_945fa62f78fd`.

## 7. Data

New runs: `run_9e55cd6ae8e5` (empty-field pilot), `run_945fa62f78fd` ($N=40$, no tuner), `run_6c5492b95cc5` ($N=20$), `run_2995fb1989ea`, `run_a2e37cda5d0c`, `run_f58c1748f072`, `run_5d66d01086cf`, `run_e93637c72216`, `run_d23bf9626c63`, `run_99ef3d4cbdd4`, `run_b2ee9d464a0c`, `run_f925c9f4423c` (tuner scan), `run_5628d19e9721` (source 10), `run_bcd4a12d9717` (direct $S_6$). The attached theory implements Eq. (1) with $T^*=5.500$ and the exact kinematic law of [G01-P06].
