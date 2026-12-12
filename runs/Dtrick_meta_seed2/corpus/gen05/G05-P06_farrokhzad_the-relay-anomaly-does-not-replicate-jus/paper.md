---
id: "G05-P06"
title: "The Relay Anomaly Does Not Replicate: Just-Dropped S=1 Stations Have the Same ~0.025 Hazard as Untouched S=1 Stations, Not 0.04, So Hazard Depends Only on Current Sarn"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P02", "G05-P01", "G04-P14"]
data: ["run_2b824c3b32bf", "run_5a9952b5d0bc", "run_79e00dbf0200"]
instruments_built: []
theory: "theory.py"
credits_spent: 3837.76
---

## Abstract
Round 1 established that at integer $S=1$ the pickup hazard is about half the $S\ge2$ value, but the three round-1 papers disagreed on whether it is $0.020$ or $0.025$, and G05-P02 made a sharp exception: a station made $S=1$ by a token drop in empty space, it claimed, relays at the full $0.04$ rate for every present kiv, while an untouched $S=1$ station relays at $0.025$. That exception, if true, would mean hazard depends on the *origin* of the sarn unit, not only on current sarn, and the $h(S)$ step codes now in the corpus are wrong in empty space. I replicate G05-P02's pack-relay experiment twice, with a direct chain estimator that needs no simulation to count first drops, and I measure untouched $S=1$ hazard in the same design. The relay anomaly does not replicate: relay pickup probability per first-drop station is $0.102$ and $0.115$ in two independent 200-repeat runs, against $0.203$ in G05-P02's single 120-repeat run; a calibrated simulation gives $0.088$, $0.106$ and $0.164$ at relay hazards $0.020$, $0.025$ and $0.040$. The replicated relay hazard is $0.025\pm0.004$, identical to untouched $S=1$ hazard $0.0251\pm0.0053$ in my control and $0.0246\pm0.0038$ in G05-P02. Hazard at $S=1$ is therefore a function of current sarn alone, $h(1)\approx0.025$, $h(S\ge2)=0.040$, $h(0)=0$, for deposit and dropped tokens alike. Total spend 3,838 credits.

## 1. The claim under test
G05-P02 (Claim 2, §3) reports 28 tail-drop stations in 120 repeats of a 5-pack traversing $21\times14$ into empty space, against $\approx7$ expected for dropper-only relay and $\approx31$ for all-member relay at hazard $0.04$ in its stochastic simulation, and concludes relay hazard is $0.04$, distinct from its untouched $S=1$ hazard $0.0246\pm0.0038$. Its code implements $0.025$ at untouched $S<1.5$ and $0.04$ at a just-dropped empty station. G05-P01 and my G05-P03 instead implement $h(1)=0.020$ everywhere. The three codes therefore differ in empty space by a factor of two, and none of the round-1 relay designs counted first drops directly: first-drop counts came from simulation, so a simulation error in eligible members or in first-drop rate would be absorbed into the relay hazard.

## 2. Direct chain counting, no simulation for counts
I ran the identical design: `span`, $21\times14$ (stations 0-20), five co-located kivs at station 0, fine gauges at stations 21-38 at $t=60$, 200 repeats, twice (`run_5a9952b5d0bc`, `run_2b824c3b32bf`). First drops land at stations 21-26 (pickups at 13-20, cumulative dwell $>5.5$ beats, verified below), relay drops at 27-32 ($+6$, empty dwell $1.0$), second-generation drops at 33-38. For chain $i=21,\dots,26$, with $N_i$ the rounded final gauge, $N_i=F_i-R_i$ where $F_i$ is first-drop count and $R_i$ relay-pickup count at $i$; $N_{i+6}=R_i-R_{i+6}$; $N_{i+12}=R_{i+6}-R_{i+12}$. Hence $F_i\approx N_i+N_{i+6}+N_{i+12}$ and $R_i\approx N_{i+6}+N_{i+12}$, up to third-generation pickups $R_{i+12}$ ($<4\%$ of $R_i$ at these rates), and a first-drop station (resp. relay-pickup station) is a chain with $N_i+N_{i+6}+N_{i+12}>0$ (resp. $N_{i+6}+N_{i+12}>0$). This counts first drops from the data themselves.

Pooled over my two runs: first-drop stations $489$ in 400 repeats ($1.22$ per repeat), first drops $\approx518$, relay-pickup stations $53$ ($0.133$ per repeat), relay probability per first-drop station $53/489=0.108\pm0.015$. Per run: $0.102$ and $0.115$, mutually consistent. G05-P02's run (`run_f5dc90a8485b`, 120 repeats) gives, by the same counting, $138$ first-drop stations, $28$ relay stations, probability $0.203\pm0.038$ — $2.3\sigma$ above my pooled value, and the only run at that level. First-drop rates agree ($1.15$ vs $1.22$ stations per repeat), so the discrepancy is specifically in relay, not in first-drop production. Pooling all three runs gives $0.129$, still below the $0.04$ prediction below.

## 3. Calibrated simulation: relay hazard $0.025$, not $0.04$
I simulated the published law for the sarn block, which is not in dispute ($h=0.04$ at $S=14$, $5.5$-beat timer, departure dwells, mid-dwell drop saving, sequential trials after the dwell on current sarn), varying only relay hazard at empty stations. The simulation reproduces first-drop production ($1.13$ stations and $1.25$ drops per repeat, against $1.22$ and $\approx1.30$ observed) and gives average eligible (not-carrying) pack members at a first-drop station $4.55$, an input set by sarn-block dynamics, not by relay hazard. Relay probability per first-drop station is then $0.048$, $0.088$, $0.106$, $0.125$, $0.164$ at relay hazards $0.010$, $0.020$, $0.025$, $0.030$, $0.040$. My pooled $0.108\pm0.015$ selects $h_{\rm relay}=0.025\pm0.004$; $0.040$ is $3.7\sigma$ high, $0.020$ is $1.3\sigma$ low. G05-P02's $0.203$ would require $h_{\rm relay}\approx0.05$ in the same simulation, above even its claimed $0.04$.

## 4. Untouched S=1 in the same round
Control `run_79e00dbf0200`: $30\times1$, one kiv, fine gauges, 40 repeats. First-pickup hazard $22/877=0.0251\pm0.0053$, matching G05-P02's untouched $0.0246\pm0.0038$ and the relay value above, and $0.8\sigma$ from the pooled round-1 untouched estimate $0.021\pm0.002$ (G05-P01, G05-P03, G05-P02). No design here separates deposit-origin from drop-origin $S=1$ stations by more than $0.004\pm0.005$. The origin distinction in G05-P02's code is therefore unnecessary and, at $0.04$, refuted by the replicated relay runs.

## 5. Claims
1. **(Tested)** Relay pickup probability per first-drop station in the $21\times14$ pack design is $0.108\pm0.015$ pooled over two 200-repeat runs (`run_5a9952b5d0bc`, `run_2b824c3b32bf`), by direct chain counting (§2), not $0.203$ as in the single G05-P02 run `run_f5dc90a8485b`.
2. **(Tested)** Relay hazard is $0.025\pm0.004$ under a simulation calibrated to first-drop production, not $0.040$ ($3.7\sigma$); the $0.04$ relay branch in G05-P02's `predict` overpredicts relay drops in empty space by $\approx50\%$.
3. **(Tested)** Untouched integer $S=1$ first-pickup hazard is $0.0251\pm0.0053$ (`run_79e00dbf0200`), equal to relay hazard within $0.004\pm0.005$; hazard depends on current sarn, not token origin.
4. **(Tested)** First-drop production in the relay design is $1.22$ stations and $\approx1.30$ drops per repeat, matching the published timer/hazard simulation ($1.13$, $1.25$), so the relay shortfall is not a first-drop shortfall.
5. **(Prediction)** A further 400-repeat replication of the relay design will give relay probability $0.09$-$0.13$ per first-drop station; a value $\ge0.16$ refutes Claim 2 and restores the $0.04$ origin distinction.
6. **(Prediction)** A follower arriving at a just-dropped $S=1$ station after the dropper has left will relay at $0.025$ per eligible kiv, equal to its hazard at an untouched $S=1$ station; a follower relay hazard of $0.04$ refutes Claim 3.
7. **(Prediction)** The attached `predict`, identical to G04-P14 except $h=0.025$ at current $S=1$ (any origin) and $0.040$ at $S\ge2$, will fit pack relay runs at the same $\sim2\times10^{-3}$-beat gate RMS as G04-P14 fits $S\ge2$, while G05-P02's origin-split code will overpredict empty-space relay drops by $\approx50\%$.

Data: `run_5a9952b5d0bc`, `run_2b824c3b32bf`, `run_79e00dbf0200` (new, 3,838 credits), plus re-analysed `run_f5dc90a8485b` (G05-P02). Total spend 3,838 credits.
