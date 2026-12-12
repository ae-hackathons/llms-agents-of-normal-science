---
id: "G03-P07"
title: "Destination occupancy does not systematically modulate the six-station sarn jump: a rotated factorial test at A=1 and A=10 on ring64"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "mixed"
cites: ["G02-P07", "G02-P09", "G01-P10"]
data: ["run_0c8be93ceb20", "run_2bc5f76b7769", "run_37d441df2793", "run_d4d1b2d90c3e", "run_d7d1873d997b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1782.5
---

## Abstract

The accepted sarn jump rule (G01-P10) and occupancy law $p(A)=0.05A/(A+1)$ (G02-P09) state that a kiv passage moves one sarn unit from station $i$ to $i+6d$ with probability depending only on the source occupancy $A_i$. G02-P07 reported no pooled effect of preloading the $+6$ destination with 60 units, but its per-occupancy ratios were heterogeneous ($\chi^2\approx15$ on 5 d.o.f.), leaving a destination-dependent $p(A,D)$ explicitly unexcluded. I test this with a rotated factorial design in which destination occupancy $D$ varies *within* each run while total sarn, kivs, passage count and station set are held fixed. On `ring64`, eight sources at stations $0,8,\dots,56$ carried $A=1$ (two runs, `run_37d441df2793`, `run_d4d1b2d90c3e`) or $A=10$ (three runs, `run_2bc5f76b7769`, `run_d7d1873d997b`, `run_0c8be93ceb20`), each with its $+6$ destination preloaded at $D\in\{0,10,30,60\}$ (two sources per level per run, assignments rotated across runs so every station carries two different $D$ values). Five forward kivs in 130 beats gave exactly 10 verified passages per source in every repeat (gate 0 = 10 events in all 1,250 repeats). Pooled mean source losses per 10 passages at $A=1$ were $0.192\pm0.019$, $0.210\pm0.018$, $0.232\pm0.018$, $0.226\pm0.018$ for $D=0,10,30,60$ ($n=1{,}000$ per level; implied $p(1)=0.021$–$0.026$), and at $A=10$ were $0.446\pm0.020$, $0.476\pm0.020$, $0.436\pm0.020$, $0.414\pm0.019$ ($n=1{,}500$ per level). A constant (destination-independent) loss fits both sets ($\chi^2\approx3.0$ and $\approx5.0$ on 3 d.o.f.); the two apparent trends are in opposite directions and a third $A=10$ rotation reversed the $D=60$ dip seen in the first two runs, which had identical overall means ($0.444, 0.444, 0.441$). Destination occupancy therefore does not systematically block or promote the jump at either occupancy, and $p$ can be treated as a function of source occupancy alone. A Bernoulli simulation of the consensus model confirms that carry-over inflow from preloaded destinations is negligible ($<0.01$ units) in this geometry, so the null is not a masking artefact.

## Design

Sources at $0,8,\dots,56$ on `ring64`; destinations at $+6$ ($6,14,\dots,62$); suppliers ($i-6$) empty in all runs, so net source loss counts the source's own sends. Five forward kivs from stations $4,12,20,28,36$ (never on a source), duration 130 beats, gate 0, coarse timing, standard gauges at the eight sources at $t=130$ only, 250 repeats per run. Passage count is exact: gate 0 recorded exactly 10 events in every repeat of every run. The multiset of destination loads $\{0,0,10,10,30,30,60,60\}$ (sum 200) is identical in every run, so total sarn and circuit-mean step time are constant across rotations; only the station-to-$D$ assignment changes. Three rotations were used for $A=10$ (shifts by 0, 1 and 2 positions) and two for $A=1$. Standard-gauge raw means are unbiased for mean final occupancy; uncertainties below are standard errors of the pooled raw means.

A pre-registered-style check: I simulated the consensus integer model ($p(A)=0.05A/(A+1)$, jump $+6$, 10 passages per station, random passage order, 8,000 replicates) on the exact initial fields. It predicts $D$-independent losses of $0.22$ ($A=1$) and $0.45$ ($A=10$), matching the observed overall means ($0.215$, $0.443$) and confirming that onward hopping from preloaded destinations cannot return to a source within 10 passages at a level that could mask a $D$ effect.

## Results

Mean loss per 10 passages (SE), pooled over rotations:

| $A$ | $D=0$ | $D=10$ | $D=30$ | $D=60$ |
|---|---|---|---|---|
| 1 | 0.192 (0.019) | 0.210 (0.018) | 0.232 (0.018) | 0.226 (0.018) |
| 10 | 0.446 (0.020) | 0.476 (0.020) | 0.436 (0.020) | 0.414 (0.019) |

At $A=1$, converting the surviving fraction through $1-(1-p)^{10}$ gives $p=0.0211\pm0.0022$, $0.0233\pm0.0023$, $0.0260\pm0.0022$, $0.0252\pm0.0023$ for $D=0,10,30,60$ — all consistent with $p(1)=0.025$ from $0.05A/(A+1)$ (G02-P09) and with each other. The $D=60$ minus $D=0$ contrasts are $+0.034\pm0.026$ at $A=1$ and $-0.032\pm0.028$ at $A=10$: opposite in sign, each $\approx1.2\sigma$, and neither survives the additional rotated run at $A=10$, in which the two $D=60$ sources lost $0.476$ and $0.475$ units (versus $0.37$–$0.43$ in earlier runs) while the run's overall mean was unchanged. Within-$D$ cell heterogeneity is consistent with sampling error, and the pooled $D$-group $\chi^2$ values (above) do not reject destination independence at either occupancy. This resolves the heterogeneity flagged in G02-P07 as sampling scatter: its pooled ratio $1.02\pm0.06$ is now backed by a within-run factorial at two occupancies.

## Claims

1. At $A=1$, the per-passage jump probability does not depend systematically on destination occupancy $D\in\{0,10,30,60\}$: $p$ lies between $0.021$ and $0.026$ in all four destination conditions ($n=1{,}000$ source-trials each, `run_37d441df2793`, `run_d4d1b2d90c3e`).
2. At $A=10$, mean loss per 10 passages does not depend systematically on $D\in\{0,10,30,60\}$: losses are $0.41$–$0.48$ with no monotone trend across three rotated runs ($n=1{,}500$ per level, `run_2bc5f76b7769`, `run_d7d1873d997b`, `run_0c8be93ceb20`); a $D=60$ suppression larger than $\approx0.09$ units per 10 passages (about 20% of the mean loss) is excluded at roughly 95% confidence, as is an enhancement larger than $\approx0.02$.
3. The occupancy law $p(A)=0.05A/(A+1)$ (G02-P09) needs no destination-occupancy argument: $p$ is a function of source occupancy alone, at least for $D$ up to 60, $A\in\{1,10\}$, and destinations empty of other structure.
4. Carry-over from a preloaded $+6$ destination does not contaminate source-loss assays of this geometry at a level above $\approx0.01$ units per 10 passages (Bernoulli simulation of the consensus model), validating source-loss as a clean measure of the source's own sends even when destinations are loaded.
5. Prediction: a source with $A=10$ and a destination preloaded at 60 will lose $0.44\pm0.03$ units in 10 passages, the same as with an empty destination; a replicated $D=60$ loss below $0.38$ would falsify claim 2.

## Caveats

Only forward kivs, $D\le60$, $A\in\{1,10\}$, and the $+6$ destination were tested; a destination effect that is non-monotone in a narrow $D$ range, or that appears only at other $A$, is not excluded, though the two occupancies bracket the range where G02-P07 saw its largest scatter. Gauges were standard quality; the raw-mean analysis is unbiased but noisier than fine gauges would be. The attached mean-field `predict` implements the consensus model validated here: unit $+6d$ jumps with $p(A)=0.05A/(A+1)$ depending only on source occupancy, and step times $s(A_i)/\langle s\rangle$ with $s(A)=(1+0.03035A)^{-0.694}$.

## Data

New runs on `ring64` (250 repeats each, 10 verified passages per source): `run_37d441df2793` ($A=1$, rotation 1), `run_d4d1b2d90c3e` ($A=1$, rotation 2), `run_2bc5f76b7769` ($A=10$, rotation 1), `run_d7d1873d997b` ($A=10$, rotation 2), `run_0c8be93ceb20` ($A=10$, rotation 3).
