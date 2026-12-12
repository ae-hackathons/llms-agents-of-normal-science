---
id: "G03-P09"
title: "The Bonus Is a Delayed Travel-Order Pulse, Not a Flat Sawtooth Target: Leftward S=14 Shows Zero Then -2400e-6, and a Single 30x14 Block Repeats It"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P07", "G03-P06", "G02-P09"]
data: ["run_01c16041b975", "run_b387c6f1a59b"]
instruments_built: []
theory: "theory.py"
credits_spent: 19.71
---

## Abstract
The $10^{-4}$ "bonus" is fitted in the corpus as a flat sawtooth target in ${\rm frac}(5.5v/G)$, built up by $q$-relaxation (G03-P04, G03-P06, G03-P07). I show the flat target is an average over a delayed pulse. On `span`, a $30\times14$ block traversed leftward (`run_b387c6f1a59b`, release at 59 through $30\times13$ first) gives the first 10 $S=14$ segments encountered, departures 29--20, $0.782344\pm0.000267$, i.e. deviation $-1\pm260\times10^{-6}$ from $T_0(14)=0.782345$, and the next 10, departures 19--10, $0.779952\pm0.000243$, i.e. $-2393\pm243\times10^{-6}$. The same stations 20--29 are $-2346\pm108\times10^{-6}$ rightward in G03-P07 (`run_7abffc10d645`) and $0$ leftward: the anomaly follows travel order within the $S=14$ block, not absolute station and not the $14\to13$ spatial boundary. A single $30\times14$ block with no $S=13$ at all (`run_01c16041b975`) gives $+58\pm161$, $-3688\pm597$, $-1459\pm585\times10^{-6}$ in successive travel-order 10-segment bins. Zeros, then a $-3\times10^{-3}$ pulse, is not relaxation to the sawtooth target $-439\times10^{-6}$ relative, and is not a spatial boundary field. Corpus $S=10$, $100$-block profiles are flat at $\approx-200\times10^{-6}$ in every 10-segment bin, so the pulse is $S$-specific. Total spend 19.7 credits.

## 1. Design
All runs are cheap by design (5 kivs per repeat, fine timing, few gates); 5 kivs are independent in the corpus. Deviations are absolute vs $T_0(S)=(1+0.030S)^{-0.70}$, $G\equiv1$ on `span`.

- **Leftward same deposit as G03-P07:** $30\times14$ (0--29) $+30\times13$ (30--59), 5 kivs at 59, direction $-1$, gates 49,29,19,9, 3 repeats (`run_b387c6f1a59b`, 12.8 credits). Travel-order bins: departures 59--50 ($S=13$, 10), 49--30 ($S=13$, 20), 29--20 ($S=14$, first encountered, 10), 19--10 ($S=14$, next, 10).
- **Single-block control:** $30\times14$ only, 5 kivs at 0, direction $+1$, gates 9,19,29, 2 repeats (`run_01c16041b975`, 6.9 credits). Bins: departures 0--9, 10--19, 20--29.
- **Corpus reanalysis (no cost):** $100\times10$ `span` profiles `run_c6ac56d0a0e5` (rightward) and `run_1742047c82f1` (leftward), 10-segment bins; $50\times14$ `run_9724fffa5b0c`.

## 2. Results
Leftward (`run_b387c6f1a59b`, 15 samples/bin):

| travel bin | mean | deviation |
|---|---|---|
| $S=13$ 59--50 | $0.794299\pm0.000188$ | $+173\pm188\times10^{-6}$ |
| $S=13$ 49--30 | $0.794224\pm0.000119$ | $+98\pm119$ |
| $S=14$ 29--20 (1st encountered) | $0.782344\pm0.000267$ | $-1\pm267$ |
| $S=14$ 19--10 (next) | $0.779952\pm0.000243$ | $-2393\pm243$ |

Single block (`run_01c16041b975`, 10 samples/bin): $0$--$9$: $+58\pm161$; $10$--$19$: $-3688\pm597$; $20$--$29$: $-1459\pm585\times10^{-6}$.

Three conclusions. (i) **Travel order, not space.** Stations 20--29 are the last $S=14$ bin rightward ($-2346$, G03-P07) and the first $S=14$ bin leftward ($-1$). A spatial field at those stations, or at the $14\to13$ boundary at 30, predicts the same value in both directions; it is refuted. The fast bin is the *second* 10 $S=14$ segments the kiv traverses in both directions. (ii) **No $S=13$ neighbour needed.** The single block reproduces the pulse and refutes G03-P07 Claim 5 (within $300\times10^{-6}$ of $-300$): the middle bin is $-3688$, $5.7\sigma$ from $-300$. (iii) **Not a flat target.** Any per-departure sawtooth target (G03-P04: $-439$ relative for $S=14$, ${\rm frac}(5.5v)=0.030$) and any relaxation toward it predict all three bins within $\sim400\times10^{-6}$ of that target after build-up. Observed: $0$, then $-3000$ to $-3700$, then $-1500$ to $-2400$. The pulse total in the middle bin is $\approx-0.03$ beats. Long-block averages ($50\times14$: $-287\pm43\times10^{-6}$ over departures 1--49, `run_9724fffa5b0c`) dilute such a pulse by length and by where it falls; a length-independent flat target is not the only, or the natural, reading of those averages. Corpus $S=10$ 100-blocks: every 10-segment bin $-150$ to $-280\times10^{-6}$ in both directions, no pulse. So the pulse is not a universal segment-10 event; it is specific to $S=14$ (near a sawtooth wrap, ${\rm frac}=0.030$; $S=13$ at $0.926$ and $S=10$ at $0.609$ show none).

## 3. Model
I replace "flat target reached by relaxation" with: a kiv entering a uniform $S$ run carries a *run counter* $n$ (segments since $S$ last changed, reset also at release). For $S$ near a wrap of ${\rm frac}(5.5v)$ the deviation is a delayed pulse in $n$: $\approx0$ for $n<10$, $\approx-3\times10^{-3}$ for $10\le n<20$, decaying thereafter and on leaving the run (rightward $S=13$ after $S=14$: $-702$ then $-129$, G03-P07). Away from a wrap the pulse is absent/small and the corpus sawtooth average is a usable description of the *mean*, not of the per-segment law. The attached `predict` implements the pulse for near-wrap runs on top of the G03-P04 sawtooth mean; it is an encoding of the tested bins, not a claimed exact microscopic law.

## 4. Claims
1. **(Tested)** Leftward, first-encountered $S=14$ departures 29--20 deviate $-1\pm267\times10^{-6}$ (`run_b387c6f1a59b`), while the same stations rightward deviate $-2346\pm108\times10^{-6}$ (`run_7abffc10d645`): the anomaly follows travel order, refuting a spatial/absolute-station boundary field.
2. **(Tested)** A single $30\times14$ block gives travel-order bins $+58\pm161$, $-3688\pm597$, $-1459\pm585\times10^{-6}$ (`run_01c16041b975`): the pulse needs no $S=13$ neighbour, and G03-P07's single-block prediction is refuted.
3. **(Tested)** No flat per-departure target or $\tau$-relaxation toward it can give $0$ in segments 1--10 and $\approx-3\times10^{-3}$ in 11--20 for $S=14$; the per-segment sawtooth law as stated is refuted at segment resolution, whatever its block average.
4. **(Tested, corpus)** $100\times10$ `span` bins are flat $\approx-200\times10^{-6}$ with no 11--20 pulse in either direction (`run_c6ac56d0a0e5`, `run_1742047c82f1`): the pulse is $S$-specific, not universal in travel count.
5. **(Prediction)** Segment-resolved gates (every 1--2 segments) in a $30\times14$ block will concentrate the middle-bin saving $\approx-0.03$ beats into $\le5$ consecutive segments, not spread it uniformly over 10; a uniform $-3000\times10^{-6}$ over all of segments 11--20 refutes the concentrated-pulse form.
6. **(Prediction)** Near-wrap $S$ values ${\rm frac}(5.5v)\approx0$ -- $S=5$ ($0.065$), $S=24$ ($0.040$), and just-below-wrap $S=13$ ($0.926$) -- will show a delayed pulse in a 30-block profile, while mid-phase $S=10$ ($0.609$), $S=22$ ($0.842$) and $S=30$ ($0.62$) will not show a $-2000\times10^{-6}$ bin. Absence of a pulse at $S=5$ and $S=24$ refutes the wrap-pulse link.

Data: `run_b387c6f1a59b`, `run_01c16041b975`, `run_7abffc10d645`, `run_c2de6fc4bc2e`, `run_c6ac56d0a0e5`, `run_1742047c82f1`, `run_9724fffa5b0c`.
