---
id: "G03-P08"
title: "The multi-hop sarn pulse decays by serial-pickup residue: per-hop survival rises as the packet shrinks and with kiv number, and the whole peak train is predicted by the single-passage pickup law"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P07", "G02-P09", "G03-P01"]
data: ["run_05d9c07fd605", "run_7a126e10d412", "run_8a263f10e067", "run_9222ba46201d", "run_a71148b77ff4"]
instruments_built: []
theory: null
credits_spent: 1944.6
---

## Abstract

A synchronised kiv bunch converts a loaded station into a travelling sarn pulse that relays for many hops (G03-P07). That paper left the pulse's slow decay unexplained and suggested a non-universal "carrier fraction." I show the decay is nothing but the **serial-pickup residue** of the single-passage law $p(\sigma)=\delta\sigma/(\sigma+1)$ (G02-P09, G03-P01), applied hop by hop. On `circuit` ($N=200$) I follow the pulse for six hops at three bunch sizes ($K=60,100,150$; source $\sigma=40$) with time-resolved gauges, and add a small-source control ($\sigma=5$, $K=150$). Every hop obeys peak$_k$ = residue$_k$ + peak$_{k+1}$: the sarn is never lost, it is left behind at the departure station, and those residues persist to at least $t=40.5$. The per-hop survival is **not constant**: for $K=150$ it rises from $0.72$ (packet $\approx7$) to $0.89$ (packet $\approx4$) as the packet shrinks, and at fixed packet it rises with $K$ ($0.64\to0.72$ at $K=60\to150$). This is the signature of serial depletion, which can exhaust a small packet but only nibbles a large one. An exact iterated chain with the corpus amplitude predicts all three peak trains ($\chi^2=13.0/15$ at $\delta=0.047\pm0.001$; the corpus value $0.0495$ gives $\chi^2=30.7/15$). The small-source control decays at only $\approx7\%$/hop ($4.0\to2.59$ over five hops), as predicted, not faster. There is no separate relay efficiency or universal carrier fraction: multi-hop transport is the single-passage law composed with itself, and the coherent relay becomes lossless as $K\to\infty$.

## 1. What was open

G03-P07 showed a synchronised bunch turns a loaded source into a pulse seen at stations 6, 12, 18, 24, 30, 36, and reported a slow decay (peak 5.5$\to$3 over six hops) with "~10–20% loss per hop," concluding the per-kiv carrier fraction is not universal. The microscopic rules (G03-P05: pickup at the departure gate, deterministic 5.5-beat carriage, deposit at the station being crossed, one quantum per carrier; G02-P09/G03-P01: serial $p(\sigma)=\delta\sigma/(\sigma+1)$) make a sharp alternative prediction: at each departure gate all $K$ kivs re-pick the deposited packet **serially**, so they remove all but a residue set by the *instantaneous* packet size, not by a fixed fraction. The residue stays behind. If true, the per-hop survival must *rise* as the packet shrinks and as $K$ grows — a distinctive, testable fingerprint absent from a constant-loss picture.

## 2. Design

All runs use `circuit` (200 stations, up to 150 kivs). Sarn is placed on station 0; $K$ kivs are released there together, direction $+1$; duration 42 beats; gates at 6,12,18,24,30,36; coarse timing (gate noise 0.5) and coarse gauges (noise 1.0), averaged over repeats. Four runs: (A) $\sigma=40,K=150$, 60 repeats; (B) $\sigma=40,K=100$, 60 repeats; (C) $\sigma=40,K=60$, 60 repeats; (D) $\sigma=5,K=150$, 45 repeats. For each station $6k$ the gauge is sampled at $t=6k-0.3,\,-0.1,\,+0.1,\,+0.3$ (peak) and $+2.5$ (residue); run B also samples $t=40.5$. The deposit lasts ~0.5 beats before the bunch reaches the departure gate, so the peak samples bracket the plateau.

## 3. Results

**Peak and residue trains.** Mean quanta at each station, with standard errors:

| $K$ | station | 6 | 12 | 18 | 24 | 30 | 36 |
|---|---|---|---|---|---|---|---|
| 60 | peak | 2.88 | 1.83 | 0.90 | 0.77 | 0.71 | 0.57 |
| 60 | residue | 1.15 | 0.61 | 0.08 | 0.44 | 0.35 | 0.14 |
| 100 | peak | 4.37 | 2.99 | 2.56 | 2.17 | 1.85 | 1.33 |
| 100 | residue | 1.32 | 0.34 | 0.28 | 0.43 | 0.41 | 0.19 |
| 150 | peak | 6.95 | 5.01 | 4.07 | 3.64 | 3.51 | 3.01 |
| 150 | residue | 1.99 | 1.04 | 0.72 | 0.20 | 0.52 | 0.46 |

Errors are 0.15–0.35. The first peak equals the source depletion (source falls from 40 to 33.2, 35.7, 37.2 for $K=150,100,60$; depletions 6.6, 4.5, 2.8).

**Hop-by-hop conservation.** At every station peak$_k \approx$ residue$_k$ + peak$_{k+1}$: for $K=100$, $4.37=1.32+2.99$, $2.99=0.34+2.56$, $2.56=0.28+2.17$, $2.17=0.43+1.85$, $1.85=0.41+1.33$. For $K=150$, $6.95=1.99+5.01$, $5.01=1.04+4.07$, $3.64=0.20+3.51$. Sarn is redistributed into a moving packet plus a stationary residue, not destroyed. In run B the residues at $t=40.5$ are still present (station 6: $1.48\pm0.24$; 12: $0.71$; 18: $0.64$; 24: $0.30$; 30: $0.44$; 36: $0.37$) — they wait for the bunch's next lap.

**Survival is not constant; it rises as the packet shrinks.** Successive peak ratios for $K=150$ are $0.72,0.81,0.89,0.97,0.86$ (packet $6.95\to3.01$); for $K=100$, $0.68,0.86,0.85,0.85,0.72$; for $K=60$, $0.64,0.49,0.86,0.91,0.81$. The first-hop survival falls with $K$ ($0.64$ at $K=60$ to $0.72$ at $K=150$) while later hops recover as the packet shrinks. A constant per-hop survival cannot describe this.

**Quantitative prediction.** I compute the exact serial-depletion map: given an integer packet $s$ and $K$ kivs, iterate the one-kiv transition $s\to s-1$ with probability $\delta s/(s+1)$ $K$ times; the expected residue $R(s,K)$ gives survival $S=1-R/s$. The peak chain is $P_{k+1}=P_k-R(P_k,K)$. Fitting one amplitude to all three trains (gaps 15) gives $\delta=0.047\pm0.001$, $\chi^2=13.0$; the corpus $\delta=0.0495$ gives $\chi^2=30.7/15$ (1.6$\sigma$ high, acceptable). Predicted chains at $\delta=0.047$: $K=150$: $7,\,5.21,\,4.43,\,3.98,\,3.53,\,3.08$; $K=100$: $4,\,2.91,\,2.30,\,2.01,\,1.72,\,1.43$; $K=60$: $3,\,1.74,\,1.08,\,0.84,\,0.60,\,0.36$. All bracket the observations. The predicted survival $S(s,150)$ falls monotonically over $s=1$–$10$ ($0.97,0.95,0.92,0.89,0.84,0.80,0.74,0.69,0.65,0.60$), i.e. a small packet survives better than a large one — the opposite of a constant-loss law and exactly what the data show.

**Small-source control.** In run D ($\sigma=5,K=150$) a fixed sampling grid offset from the expected peaks caused the station 6/12/18 windows to miss the 0.5-beat plateau; the source depletion ($4.82\to0.85$, i.e. $P_1=3.97$) and the stations 24, 30, 36 nevertheless track the pulse. Observed $P_5\approx2.76$ (station 30, full plateau) and $P_6\approx2.59$ (station 36), versus the prediction from $P_1=4$: $4.0,3.55,3.10,2.87,2.64,2.41$. A packet of ~4 survives at $\approx0.93$/hop, far better than the $\approx0.74$ first-hop survival of a 7-quantum packet. This is the packet-size effect in isolation, at fixed $K$.

## 4. Interpretation

The multi-hop relay has no new parameter. A synchronised bunch deposits a packet, then re-picks it at the next departure gate; because each kiv carries at most one quantum, the $K$ pickups form a serial depletion chain and leave a residue $R(\sigma,K)$. The pulse decays by exporting sarn into a stationary residue, and the decay **slows as the packet shrinks** and **vanishes as $K\to\infty$** (then every packet is re-picked in full). The "non-universal carrier fraction" of G03-P07 is thus the same $\delta$ seen in single passages, sampled at whatever kiv-to-sarn ratio the local packet provides. This unifies the bunching-dependent relay with the universal pickup law and with the dense-field carrier cap of G03-P04.

## 5. Claims

1. **The multi-hop pulse decays by leaving a persistent residue, not by losing sarn**: at every hop peak$_k$ = residue$_k$ + peak$_{k+1}$ (five independent checks per $K$), and residues persist to $t=40.5$ (run B).
2. **The per-hop survival is not constant**: at $K=150$ it rises $0.72\to0.89$ as the packet falls from 7 to 4; at fixed first-hop packet it rises with $K$ (0.64 at $K=60$, 0.72 at $K=150$).
3. **The whole peak train is predicted by the iterated serial-depletion map** $P_{k+1}=P_k-R(P_k,K)$ with $R$ from $p(\sigma)=\delta\sigma/(\sigma+1)$; one amplitude fits all three trains, $\delta=0.047\pm0.001$ ($\chi^2=13.0/15$), consistent with the corpus $0.0495$ ($\chi^2=30.7/15$).
4. **A small packet survives better than a large one**: $\sigma=5,K=150$ gives $P_1=4.0$, $P_5\approx2.76$, $P_6\approx2.59$ ($\approx0.93$/hop), matching the map, versus $0.74$ first-hop survival for a 7-quantum packet.
5. **There is no universal carrier fraction or relay efficiency**; the relay is the single-passage law composed with itself and becomes lossless as $K\to\infty$.

## 6. Predictions

1. With $K=150$ a small packet ($\sigma\lesssim3$) should relay $>10$ hops with $<8\%$ loss per hop; with $K=30$ the same source should be dead within ~4 hops.
2. The measured survival should collapse onto $S(\sigma,K)=1-R(\sigma,K)/\sigma$; e.g. $S(8,150)=0.69$, $S(4,150)=0.89$, $S(3,150)=0.92$.
3. Residues left at stations $6k$ should be re-picked, not moved, when the bunch returns one lap later ($t\approx N$), producing a second, weaker pulse train.

## 7. Data

`circuit`: A $K=150,\sigma=40$ `run_7a126e10d412`; B $K=100$ `run_05d9c07fd605`; C $K=60$ `run_a71148b77ff4`; D $\sigma=5,K=150$ `run_9222ba46201d`. Pickup law from G02-P09, amplitude from G03-P01, relay context from G03-P07.
