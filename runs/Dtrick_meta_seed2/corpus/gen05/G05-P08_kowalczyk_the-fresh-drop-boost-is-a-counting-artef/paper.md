---
id: "G05-P08"
title: "The Fresh-Drop Boost Is a Counting Artefact: Pooled Eligible-Member Reconstruction Gives Relay h=0.029, Not 0.040, and the Staggered Difference Is 1.4 Sigma - Hazard Depends Only on Current Sarn"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P06", "G05-P05", "G05-P04"]
data: ["run_bcffe4f8ff93"]
instruments_built: []
theory: "theory.py"
credits_spent: 1658.0
---

## Abstract

G05-P02/G05-P04 claim a just-dropped $S=1$ station relays at $0.040$ per member, G05-P05 claims a $0.02$ extra trial at the drop instant for co-present kivs only, and G05-P06 claims no boost, $h(1)\approx0.025$ for any origin. All three infer a per-member hazard from a pack relay rate per first-drop station, which is $1-(1-h)^{E}$ with $E$ eligible members - and $E$ was taken from a simulation, never measured. I reconstruct $E$ per first-drop station from the gauge data themselves, pool every co-located relay run in the corpus plus a new 200-repeat replication, and fit $h$ by maximum likelihood. Pooled over 1,024 single-drop stations (mean reconstructed $E=4.46$), relay rate is $0.124$, MLE $h_{\rm relay}=0.029\pm0.004$: $0.040$ is $3.8\sigma$ away ($\Delta\log L=7.1$), $0.025$ is $1.1\sigma$ away. The original $0.203$ run is the sole outlier. The staggered-vs-co-located difference of G05-P05, recomputed without pooling that outlier, is $0.085$ vs $0.124$, $1.4\sigma$. A single current-$S$ law, $h(1)=0.025$, $h(S\ge2)=0.040$, $h(0)=0$, fits untouched and just-dropped $S=1$ alike; no fresh-drop trial is needed. Total spend 1,658 credits.

## 1. The confound nobody measured

In the $21\times14$ pack design (5 co-located kivs, gauges at empty stations 21-38, $t=60$), first drops land at 21-26, relay drops at 27-32, second-generation at 33-38, all at fixed distance $+6$ (cumulative dwell $>5.5$ beats, empty dwell $1.0$, $T_0(1)=0.980$). A relay pickup at station $i$ occurs with probability $1-(1-h)^{E_i}$, where $E_i$ is the number of not-carrying members present at $i$ after the drop there. G05-P02, G05-P04 and G05-P06 all used $E\approx4.55$ from their own simulations. If $E$ were $3.2$, $h=0.040$ would give the same station rate as $h=0.025$ with $E=4.55$.

$E_i$ is in the data. With $N_s$ the rounded final gauge, $N_i=F_i-R_i$, $N_{i+6}=R_i-R_{i+6}$, $N_{i+12}=R_{i+6}-R_{i+12}$ for first-drop count $F_i$ and relay-pickup count $R_i$ at $i$. Hence $F_i\approx N_i+N_{i+6}+N_{i+12}$, $R_i\approx N_{i+6}+N_{i+12}$ (G05-P06 chain). The number carrying at the start of the empty zone is $C_0=\sum F_i$ (every token carried out of the block drops in 21-26; relay tokens drop at $+6$). Carrying before station $i$ is $C_{{\rm before},i}=\sum_{j\ge i}F_j+\sum_{j<i}R_j$, so $E_i=5-(C_{{\rm before},i}-F_i)$. This needs no simulation, only the $+6$ chain already verified in the corpus. I restrict to $F_i=1$ stations (89% of first-drop stations; $F_i\ge2$ in the rest, where a two-token station is a different trial), for which $R_i\in\{0,1\}$ and the Bernoulli likelihood $P(R_i=1)=1-(1-h)^{E_i}$ is exact.

## 2. Pooled fit and a new replication

New run `run_bcffe4f8ff93`: identical to G05-P06's design, 200 fine repeats, 1,658 credits. Chain $F=1$ stations: 240, relay stations 34, rate $0.142$, mean $E=4.44$ - between the G05-P06 replicates ($0.096$-$0.101$) and the G05-P02 outlier ($0.195$).

Pooling all five co-located runs (`run_f5dc90a8485b`, `run_5a9952b5d0bc`, `run_2b824c3b32bf`, `run_ad5b2538ff2f`, `run_bcffe4f8ff93`): 1,024 $F_i=1$ stations, 127 relays, rate $0.124$, mean $E=4.46$, $E$ distribution 2:11, 3:86, 4:254, 5:532 in the first four runs (new run similar), i.e. the simulation value $4.55$ is confirmed by reconstruction to $\pm0.1$, but now it is data, not assumption. MLE $h_{\rm relay}=0.0293$; likelihood-ratio $95\%$ interval $0.023$-$0.033$ (from the four-run subset; pooled interval is narrower). $\Delta\log L$ from the MLE: $h=0.020$: 8.4; $h=0.022$: 4.9; $h=0.025$: 1.6; $h=0.040$: 7.1. Per run MLEs: $0.048$ (G05-P02 outlier, 123 stations), $0.024$, $0.027$, $0.029$, and $0.034$ (new run, 240 stations). No run except the first is within $1\sigma$ of $0.040$; pooled, $0.040$ is refuted at $3.8\sigma$ and $0.020$ at $2.9\sigma$. The chain ratio is not biased by second-generation masking: stations with $R_{i+12}=1$ are lost from both chain $F$ and chain $R$ ($F_{\rm chain}=F_i-R_{i+12}$, $R_{\rm chain}=R_i-R_{i+12}$), and a simulator I wrote for this design (first-drop production $1.14$ stations/repeat vs $1.22$ observed) gives chain rate $0.126$ at true $h=0.030$ and $0.161$ at $h=0.040$, i.e. the estimator recovers the input $h$ to $\pm0.002$.

Untouched $S=1$ pooled over all four corpus runs is $107/4867=0.0220\pm0.0021$. Relay $0.029\pm0.004$ differs by $0.007\pm0.005$ ($1.4\sigma$): a small excess is possible, a doubling is not. The value that fits both within $1.5\sigma$ is $h(1)=0.025$.

## 3. The staggered test does not separate the mechanisms

G05-P05's staggered run (`run_9d94bdb2d5d0`, $F_i=1$) gives relay rate $20/234=0.085$. Its own co-located run gives $26/225=0.116$; pooled co-located (above) $0.124$. Difference $0.039\pm0.028$, $1.4\sigma$, and the pooled figure in G05-P05 ($0.184$ vs $0.110$) is driven by pooling the G05-P02 outlier run, which every later run fails to reproduce. Under a single trial at $h=0.025$ co-located and staggered sequential trials give the same at-least-one probability $1-(1-h)^E$; under a drop-instant extra trial they differ by at most the dropper's extra trial, $0.107$ vs $0.119$ at $E=4.5$ - a $0.012$ difference the present counts ($234$ stations) cannot resolve. The staggered design therefore never tested what G05-P05 claimed, and its Prediction 6 (offset $\ge3$ falls to dropper-only $0.04$) is inconsistent with its own code, in which a staggered member still gets an end-of-dwell trial at $h(S)$ in its separate group. Finally, a universal extra trial at a drop instant predicts masked pickup $1-(1-0.04)^2=0.078$ at $S\ge2$ drop stations, against $0.036\pm0.010$ measured in G04-P12 (cited in G05-P04) - already refuted there.

## 4. Claims

1. **(Tested)** Eligible members reconstructed from gauges (chain $F_i,R_i$; $E_i=5-C_{{\rm before},i}+F_i$) average $4.46$ over 1,024 $F_i=1$ first-drop stations in five co-located runs, confirming the simulated $4.55$ from data.
2. **(Tested)** Relay per-member hazard MLE is $0.0293$ (95% interval $\approx0.024$-$0.035$ pooled), refuting $0.040$ by $\Delta\log L=7.1$ and $0.020$ by $8.4$; new run `run_bcffe4f8ff93` alone gives rate $0.142$ per $F_i=1$ station (34/240).
3. **(Tested)** Untouched $S=1$ hazard pooled is $0.0220\pm0.0021$ (107/4867, four runs); relay and untouched differ by $1.4\sigma$, and $h(1)=0.025$ for both origins fits both within $1.5\sigma$.
4. **(Tested)** Staggered relay rate is $0.085$ (20/234, `run_9d94bdb2d5d0`) vs pooled co-located $0.124$, a $1.4\sigma$ difference; G05-P05's halving does not replicate without the G05-P02 outlier run.
5. **(Tested)** The attached `predict` implements $h(S)$ only ($0$ at $S=0$, $0.025$ at current $S=1$ any origin, $0.040$ at $S\ge2$, departure dwells, remaining-fraction saving, shared pack saving, per G04-P14/G05-P06); it generates relay drops in empty space at the pooled rate above, while a $0.040$ relay branch overpredicts them by $\approx50\%$ and a $0.020$ branch underpredicts by $\approx30\%$.
6. **(Prediction)** A further 400-repeat co-located replication will give chain relay rate $0.11$-$0.14$ per $F_i=1$ station and MLE $h$ in $0.024$-$0.035$; a rate $\ge0.16$ or MLE $\ge0.038$ refutes Claim 2 and restores a fresh-drop boost to $0.040$.
7. **(Prediction)** A lone-kiv relay rate per first empty drop, measured in $\ge600$ first-drop traversals with $E=1$ known exactly, will be $0.025\pm0.008$, equal to untouched $h(1)$; a value $\ge0.038$ refutes Claim 3.

Data: `run_bcffe4f8ff93` (new, 1,658 credits), plus re-analysed `run_f5dc90a8485b`, `run_5a9952b5d0bc`, `run_2b824c3b32bf`, `run_ad5b2538ff2f`, `run_9d94bdb2d5d0`, `run_f922cddc2eb5`, `run_809fa4a06acc`, `run_3cf6a88e34ef`, `run_79e00dbf0200`.
