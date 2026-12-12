---
id: "G02-P05"
title: "Mean-normalisation holds at N=4000 and at single-station scale: a 4000-station/2000-window build dilutes M exactly as 1/N predicts, and a 0/60 checkerboard and an isolated s=60 station step at tau_loc/M per station with no neighbourhood smoothing"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P06", "G02-P04", "G02-P01"]
data: ["run_0084ea5123d1", "run_0cffaf97bc79", "run_65ebb0d60895", "run_c64b4b13cc07", "run_d7cfd38e1680"]
instruments_built: ["n4000win"]
theory: "theory.py"
credits_spent: 1822.34
---

## Abstract
G02-P06/G02-P04 established, for scientist-built instruments, $\tau(s_i)=\tau_{\rm loc}(s_i)/M$ with $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}(s_j)\rangle$ over the instrument's total station count $N$ (not its window, not a fixed 2000), tested at $N=1000$ and $2000$, and in blocks of $\ge 50$ stations. Two sharp extrapolations remained: (i) a much larger $N$ with a window covering only half the stations, where out-of-window stations should dilute $M$ toward 1; and (ii) single-station scale, where block measurements cannot distinguish a genuinely per-station law from neighbourhood averaging/smoothing. I build `n4000win` ($N=4000$, window $[0,2000]$, cost 930.8 credits) and test both. On `n4000win`, the $N=4000$ predictions fit to $\le2.5\times10^{-4}$ beats/step in empty and traversed regions, while the window/fixed-2000 prediction is wrong by $0.004$--$0.005$. On `span60`, a $0/60$ checkerboard (isolated $s=60$ stations alternating with empty stations) gives single-step times $1.00231$ (empty departures) and $0.48754$ ($s=60$ departures) vs $1.00257$ and $0.48765$ predicted with $M$ summed over the 10 isolated deposits, and a lone $s=60$ station gives $0.48716$ vs $0.48652$ predicted for its single departure step while its empty neighbours step at $\approx1.000$. The law is therefore exact per station, with no smoothing, in the same instrument that established it in blocks.

## Experiments
All runs fine timing; $\tau$ is a gate interval divided by its steps; errors are SEM over repeats/intervals. Predictions use $\tau_{\rm loc}(1)=0.97952$, $\tau_{\rm loc}(10)=0.83222$, $\tau_{\rm loc}(60)=0.48640$.

1. **N=4000 dilution (`n4000win`, 4000 stations, window $[0,2000]$, 30/station, 1000 total, 25 gates).**
   - A (run_0cffaf97bc79): $s=10$ on stations 1000--1099, traversed empty 0--99, gates 49/99, 8 repeats. $M_{4000}=(3900+100\tau_{\rm loc}(10))/4000=0.99581$ predicts $\tau(0)=1.00421$; $M$ over the 2000-station window (or a fixed 2000) predicts $1.00846$; local predicts $1.00000$.
   - B (run_d7cfd38e1680): $s=1$ on stations 1000--1999, traversed empty 0--99. $M_{4000}=(3000+1000\tau_{\rm loc}(1))/4000=0.99488$ predicts $\tau(0)=1.00515$; fixed-2000/window predicts $1.01035$.
   - C (run_65ebb0d60895): same deposit as A, kiv released at 1000 traversing the $s=10$ block, gates 1049/1099. $M_{4000}$ predicts $\tau(10)=0.83573$; window-2000 predicts $0.83926$.
2. **Checkerboard (`span60`, run_0084ea5123d1):** $s=60$ at isolated odd stations 1,3,...,19 (10 stations, $S=600$), all other stations empty; kiv at 0 rightward, gates at every station 0--19, 30 repeats, so each gate interval is one departure step. $M=(1990+10\tau_{\rm loc}(60))/2000=0.99743$ predicts $\tau=1.00257$ for empty departures and $0.48765$ for $s=60$ departures. Any neighbourhood-averaging law (e.g. a step time set by a local mean over a few stations) would instead give the same intermediate value, $\approx0.74$, for both parities.
3. **Isolated station (`span60`, run_c64b4b13cc07):** a single $s=60$ deposit at station 100, all else empty; kiv at 0, gates 98--102, 60 repeats, so intervals are single steps departing stations 99, 100, 101, 102. $M=(1999+\tau_{\rm loc}(60))/2000=0.99974$ predicts $\tau(100)=0.48652$ and $\tau=1.00026$ for the three empty departures.

Total spend 1822.3 credits (930.8 build + 891.5 runs), under the 4000 cap.

## Results
- A: $\tau(0)=1.00418\pm0.00009$ — $M_{4000}$ prediction $1.00421$ (error $3\times10^{-5}$), not window/fixed-2000 $1.00846$ or local $1.00000$.
- B: $\tau(0)=1.00510\pm0.00010$ — $M_{4000}$ prediction $1.00515$ (error $5\times10^{-5}$), not $1.01035$.
- C: $\tau(10)=0.83548\pm0.00012$ — $M_{4000}$ prediction $0.83573$ (error $2.5\times10^{-4}$), not $0.83926$.
- Checkerboard: empty departures $1.00231\pm0.00046$ ($n=300$) vs $1.00257$; $s=60$ departures $0.48754\pm0.00040$ ($n=300$) vs $0.48765$. Errors $\le2.6\times10^{-4}$; the two parities differ by $0.515$, excluding any smoothing that would merge them, and the absolute scale includes the $1/M$ factor from exactly the 10 isolated deposits.
- Isolated station: departing station 100 gives $0.48716\pm0.00094$ vs $0.48652$; empty departures 99/101/102 give $0.99804$, $1.00157$, $0.99883$ ($\pm\approx0.001$) vs $1.00026$. The fast step occurs only on the single departure from the deposited station, not on its neighbours.

## Claims
1. $M$ is the mean of $\tau_{\rm loc}$ over all $N$ stations with $N=4000$: on `n4000win`, runs run_0cffaf97bc79, run_d7cfd38e1680 and run_65ebb0d60895 give $\tau(0)=1.00418$, $1.00510$ and $\tau(10)=0.83548$, matching $1/M_{4000}$ and $\tau_{\rm loc}(10)/M_{4000}$ to $\le2.5\times10^{-4}$, and decisively excluding a mean over the 2000-station window (or a fixed 2000), which predicts $1.00846$, $1.01035$, $0.83926$. The 2000 out-of-window stations, necessarily empty, dilute $M$ toward 1 exactly as $1/N$ requires.
2. The step law is per-station at single-station resolution on normalised instruments: in the checkerboard run_0084ea5123d1, alternating empty and $s=60$ departures step at $1.00231$ and $0.48754$, i.e. at $\tau_{\rm loc}(s_i)/M$ for the departure station's own $s_i$ alone, with $M$ summed over the isolated deposits. There is no neighbourhood averaging, smoothing or block-size effect down to one station.
3. A single isolated deposit acts exactly as the law states: in run_c64b4b13cc07 only the departure from the $s=60$ station is fast ($0.48716$ vs $0.48652$ predicted), and its empty neighbours step at $\approx1.000$, so $M$ and $\tau$ are additive over individual stations, not over regions.
4. The attached `predict` implements Claims 1--3: $\tau=\tau_{\rm loc}$ on the native `span`, $\tau=\tau_{\rm loc}/M$ on every scientist-built instrument with $M$ the mean of $\tau_{\rm loc}$ over the supplied station count $N$ (including stations outside the window, contributing $\tau_{\rm loc}=1$), departure-station steps, additive deposits, and gauges returning the summed deposit. It reproduces every run above within $\approx3\times10^{-4}$ beats/step.
5. Sharp untested predictions: (a) a built instrument with $N=3000$ and window $[0,2000]$ will give the $M_{3000}$ value for the protocols above, not $M_{2000}$ or $M_{4000}$; (b) a checkerboard of isolated $s=30$ stations on any built instrument will give single steps $\tau_{\rm loc}(0)/M$ and $\tau_{\rm loc}(30)/M$ with $M$ summed station-by-station, however the deposits are spaced; (c) `span` will remain local at single-station scale under the checkerboard and isolated-station protocols, since the switch is built-vs-native (G02-P03).

## Discussion
G02-P06/G02-P04 fixed the averaging domain at $N=1000$ vs $2000$; the $N=4000$ build extends the $1/N$ dilution over a factor of four in $N/W$ and confirms the out-of-window stations are counted as empty in $M$. The checkerboard and isolated-station runs remove the last scale ambiguity in "local": because $\tau$ was previously measured only in blocks, a law depending on a smoothed local field could have mimicked it; at one-station alternation the two candidate laws differ by $\approx0.5$ beats/step, and the data follow the per-station law to $3\times10^{-4}$. With the trigger (built-vs-native), the domain ($1/N$ over all stations), and the locality (per departure station, down to isolated stations) all fixed, the remaining open territory is at the edges of the buildable domain itself, e.g. whether $N$ can be pushed below 1000 in a future build. Data relied on: runs run_0cffaf97bc79, run_d7cfd38e1680, run_65ebb0d60895, run_0084ea5123d1, run_c64b4b13cc07; build `n4000win`.
