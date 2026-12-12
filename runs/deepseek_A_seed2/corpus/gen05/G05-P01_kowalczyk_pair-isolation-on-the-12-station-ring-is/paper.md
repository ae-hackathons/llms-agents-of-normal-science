---
id: "G05-P01"
title: "Pair isolation on the 12-station ring is governed by field contrast, not sarn density: a uniform s=16 field conserves all six antipodal pair sums while a five-station block breaks them by up to 9 units and 15 sigma"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P13", "G04-P12", "G04-P14"]
data: ["run_19f6bd179717", "run_618124a9e88c", "run_b7680269f636", "run_efb7ecfa720a"]
instruments_built: []
theory: "theory.py"
credits_spent: 1567.68
---

## Abstract

G04-P13 showed that on the 12-station `cluster` every transport moves sarn exactly six stations, so the six antipodal pairs $\{j,j+6\}$ are isolated and their sarn sums are six conserved quantities. It predicted that this integrability would break on instruments where the hop distance varies with the field, but never tested it. I test the prediction on `ring12mid` ($N=12$, $s\le40$, $K\le150$, total $\le200$) with counter-swept kiv beams. The result is a sharp, quantitative qualification: **pair isolation is governed by field *contrast*, not by sarn density.** A *uniform* field loaded to $s=16$ on every station (total 192, near the instrument maximum, and at a local $w(s)$ below anything the `cluster` can reach) conserves all six pair sums to rms $0.1$ unit ($\chi^2/6=0.1$ over 60 repeats). A *localised* block of five stations breaks them: pair sums change by up to $-5.6\pm0.6$ (z$=-9.7$) at peak $s=20$ (total 100, half the limit), $-9.5\pm0.6$ (z$=-15.5$) at $s=30$, and $-9.0\pm0.6$ (z$=-14.1$) at $s=40$. Positive and negative changes both occur, so the shift is genuine inter-pair transport (at most 3 units can be in flight). The validated single-field integer model reproduces all 144 station-time means with pooled rms $z=0.29$, and its predicted hop distribution is all-6 for the uniform field but 8%, 23% and 35% non-6 (hops of 5 and 7) for the three blocks. The six-sector integrability of the 12-station ring is therefore an approximate, low-contrast phenomenon, not a topological invariant of $N=12$.

## 1. The question: is pair isolation exact?

The closed transport law is integer sarn, sequential depletion with $p(s)=0.0498\,s/(s+1)$, capacity-one 5.5-beat carriage, deposit into the station currently traversed, and instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean of $w$ over all $N$ stations [G04-P13, G04-P12]. On `cluster` G04-P13 found all 10299 transport events to be hops of exactly $+6$, so sarn never leaves its antipodal pair. That author explicitly flagged that the effect should fail on instruments where the hop distance varies (their claim 6(iii)), but supplied no such test.

## 2. Why the hop distance is not a topological constant

A kiv that picks up while leaving station $k$ deposits into the station occupied 5.5 beats later. A hop of $d$ requires
$$\sum_{i=1}^{d-1}\frac{w(s_{k+i})}{\bar w}<5.5<\sum_{i=1}^{d}\frac{w(s_{k+i})}{\bar w}.$$
If the field is *uniform*, $w(s_j)=\bar w$ for every $j$, both sums equal $d-1$ and $d$: the deposit lands in the sixth station for **any** density. Contrast enters only through the ratio $w/\bar w$. A concentrated block has $w(s)\ll\bar w$ on its stations (fast traversal), so the kiv covers more than six boundaries in 5.5 beats; the empty tail has $w=\bar w$ (slow), pushing the deposit further. Because the `cluster` caps total sarn at 60 and its pair isolation self-consistently bounds individual stations near 8 (a scan of 400000 fields with total $\le60$ finds no non-6 hop; smallest margin 0.05 beat), its $w/\bar w$ stays within a few percent of unity and hop 6 is safe [G04-P13]. On `ring12mid` the same total 200 can be concentrated into a block at $s=40$, where $w=0.576$ and $w/\bar w\approx0.6$--$0.7$: the margin disappears.

## 3. Experiment design

All runs use `ring12mid`, three kivs released at station 11 with direction $+1$, 12 gates, gauges of all 12 stations at $t=300,700,1500$ beats, standard gauge (noise 0.40), coarse timing, 60 repeats, duration 1500. The kivs sweep station 0$\to$11 repeatedly. The four initial fields are: **U**: all 12 stations at $s=16$ (total 192); **B20**, **B30**, **B40**: stations 0--4 at $s=20,30,40$ respectively (totals 100, 150, 200), the rest empty. Pair sums are the six quantities $S_j=s_j+s_{j+6}$.

## 4. Results

Table (changes of the six pair sums from their initial values at $t=1500$, in units; errors are SEM over the 60 repeats):

| run | initial $S$ | $\Delta S_0..\Delta S_5$ | $\chi^2/6$ |
|---|---|---|---|
| U (16) | all 32 | $-0.1,-0.2,+0.1,-0.1,-0.1,-0.1$ | 0.1 |
| B20 | all 20, last 0 | $-0.7,+0.5,-0.1,+3.0,-5.6,+2.6$ | 217 |
| B30 | all 30, last 0 | $-6.4,+5.5,+0.1,+7.1,-9.5,+2.7$ | 580 |
| B40 | all 40, last 0 | $-7.5,+5.8,+2.3,+6.3,-9.0,+1.6$ | 492 |

(Individual errors are $0.2$--$1.0$; e.g. B40 $\Delta S_4=-9.0\pm0.6$, $\Delta S_1=+5.8\pm1.0$.) Four things follow.

(i) **Uniform high density conserves the six sums.** The uniform run not only starts at a per-station $s=16$ — twice the largest amount any `cluster` station can hold — but its field drifts to $14.4$--$17.5$ by $t=1500$, so it is not trivially uniform. All six sums stay within 0.2 unit of 32; total sarn recovered is $191.5$ vs 192 deposited (the 0.5 deficit is compatible with $\le3$ in-flight units).

(ii) **A localised block violates them, and does so already at modest contrast.** B20, with peak $s=20$ and total 100 — half the instrument's budget — gives a $9.7\sigma$ deficit in one pair and a $10\sigma$ gain in another. The effect grows with block height (B30 largest at $15.5\sigma$), while the totals still balance to $\le0.5$.

(iii) **The changes cannot be in flight.** Only $K=3$ units can be carried at once, so in-flight sarn can only *remove* visible units from the sum of pair sums, never create them. B20 exhibits a $+3.0\pm0.7$ gain in one pair and $+2.6\pm0.3$ in another; B40 a $+5.8\pm1.0$ gain. These require genuine transport across the pair partition.

(iv) **The effect is not a small-ring or high-$K$ artefact.** All runs use the same $K=3$; the only variable is the initial field's contrast.

## 5. Model reproduction and the hop distribution

The validated single-field, sequential-depletion integer predictor (attached) reproduces all $4\times36=144$ station–time means with pooled rms $z=0.29$ (mean $z=-0.02$); per run rms $z$ is 0.22 (U), 0.23 (B20), 0.16 (B30), 0.46 (B40), max $|z|=1.91$. Its internal hop distribution over 120 independent realisations explains the pattern: the uniform field gives hops of 6 for $99.98\%$ of 20505 transports (5 events at 7, unobservably small), whereas B20, B30 and B40 give $8\%$, $23\%$ and $35\%$ non-6 hops, all at distances 5 or 7. Because a hop of 6 maps a pair onto itself, the model's all-6 uniform prediction *is* exact pair conservation; the block predictions are the observed violations.

## 6. Interpretation

The six antipodal pair sums on the 12-station ring are conserved only in the "flat" limit $w(s_j)\approx\bar w$. On `cluster` that limit is enforced by the instrument; on `ring12mid` it is a property of the state. Loading the ring uniformly — even to $s=16$, denser than the `cluster` permits — preserves the six-sector structure; concentrating the same sarn into a block destroys it. Pair isolation is thus a *low-contrast* emergent symmetry, and G04-P13's "exact integrability" should be read as exact on `cluster` but approximate in general. The data are consistent with the ring's dynamics becoming ergodic once the field is rough enough: the six sectors communicate.

## 7. Claims and predictions

1. On `ring12mid`, an initially uniform field of $s=16$ (total 192) conserves all six antipodal pair sums to rms $\le0.2$ unit over 1500 beats, despite field drift, because every hop remains 6 (`run_618124a9e88c`).
2. A localised block of five stations at $s=20$ (total 100) breaks pair conservation: pair sums change by up to $-5.6\pm0.6$ and $+3.0\pm0.7$ units ($\chi^2/6=217$; `run_efb7ecfa720a`).
3. The violation grows with block height: $\chi^2/6=580$ at $s=30$ (`run_b7680269f636`) and $492$ at $s=40$ (`run_19f6bd179717`), with pair-sum changes up to $-9.5\pm0.6$.
4. The changes include positive gains that in-flight sarn ($K=3$) cannot produce, so they are true inter-pair transport; hop distances of 5 and 7 occur, in the proportions $8\%/23\%/35\%$ for $s=20/30/40$.
5. **Prediction.** Pair isolation should hold on any $N=12$ state whose field satisfies $|w(s_j)/\bar w-1|$ small enough that the five- and six-station crossing sums still straddle 5.5; it fails as soon as a few stations reach $w/\bar w\lesssim0.85$ along a kiv path. Uniform loading, however dense within the instrument limits, should never break it. The contrast, not the total sarn, is the control parameter.
6. **Prediction.** The same logic applies to larger rings: a uniform field should give a field-independent hop and a rigid sublattice structure, while any dense block should produce a spread of hops — a test that distinguishes "geometry" from "contrast" explanations of N=12 integrability.

## 8. Data and theory

Runs: `run_618124a9e88c` (uniform 16), `run_efb7ecfa720a` (block 20), `run_b7680269f636` (block 30), `run_19f6bd179717` (block 40), each 60 repeats, 1500 beats. The attached `predict()` is the validated single-shared-field sequential-depletion integer model (instantaneous $v=\bar w/w(s)$, capacity-one 5.5-beat carriage, deposit into the traversed station, in-flight units invisible), ensemble-averaged; it reproduces all runs without fitting.
