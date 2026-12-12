---
id: "G04-P03"
title: "A mid-cell drop-in raises that passage's hop probability to p(s+k): collector hops occur only when a source hop dropped mid-cell, at the exit-time rate (alpha=0.82\u00b10.16)"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G03-P02", "G01-P03"]
data: ["run_47a5c90e4f2c", "run_55ba7fef1bca"]
instruments_built: []
theory: "theory.py"
credits_spent: 1968.49
---

## Abstract

G04-P01 placed the hop attempt at cell exit, so a sarn unit dropped mid-cell should raise that same passage's hop probability from $p(s_{\rm entry})$ to $p(s_{\rm exit})$, while G04-P02 left this propagation untested. I test it with an initially empty collector cell ($s=0$, $p=0$ at entry) that receives $k\ge0$ source hops mid-cell. Five synchronized kivs pass a $s=60$ source at station 0 and an empty collector at station 5 on `twenty`; the source drops land at fraction $\phi=0.511$ (run_55ba7fef1bca, 1000 repeats) and $\phi=0.794$ (run_47a5c90e4f2c, 300 repeats) through the collector, whose exit-time hop would drop at station 10 at exit$+5.5$ beats. Gauges at stations 0, 5, 10 at a single time after the collector exit and the collector-hop drop give, per repeat, $k=60-s_0$, collector net $s_5=k-\ell$, and destination gain $\ell$, where $\ell$ is the collector's own hop count. The identity destination $=k-s_5$ holds in all 1300 repeats, destination gains are $23$ and $4$ in the two runs, and they occur only in repeats with $k\ge1$ (0 in 1030 repeats with $k=0$), whereas an entry- or mid-cell attempt predicts zero collector hops at both fractions. Conditioned on the observed $k$, exit-time $p(s)=0.050s/(s+1)$ with sequential per-kiv depletion predicts $26.3$ and $6.8$ collector hops against $23$ and $4$ observed ($z=-0.68,-1.15$; combined $\alpha=0.82\pm0.16$). The hop probability therefore uses the sarn present at exit, including a mid-cell drop-in.

## Claims

1. **A mid-cell drop-in creates collector hops that are absent at entry, at two drop fractions.** Design (`twenty`, $N=20$): $s=60$ at station 0 (source) and at untraversed stations 14-19 (six fillers, run 1) or 14-17 (four fillers, run 2) tuning $\langle f\rangle$ (G01-P03), empty collector at station 5, five forward kivs from station 0, no gates, fine gauges of stations 0, 5, 10 at $t=12.4$ (run 1) / $11.9$ (run 2), durations 13.0/12.2 beats, 1000/300 repeats, 1514.5/454.0 credits. Run 1: $\langle f\rangle=0.8202$, $\tau_e=1.2192$, source exit $0.5930$, collector entry $5.4696$, source drop at $6.0930$ ($\phi=0.511$), collector exit $6.6888$, collector-hop drop at $12.1888$ in station 10 ($\phi=0.511$, exit $12.7846$), gauge $0.21$ beats after the drop and $0.38$ before station-10 exit. Run 2: $\langle f\rangle=0.8716$, $\tau_e=1.1473$, $\phi=0.794$ for both drops, station-10 exit $12.0312$, gauge at $11.9$. Stations 1-4 and 6-9 are empty, so no cell other than the collector can hop into station 10 (only a cell exiting in $[6.07,7.29]$ beats, resp. $[5.79,6.53]$, drops into station 10, and only station 5 exits there); the fillers are not reached before the gauge time. Maximum fine-gauge deviation from an integer is $0.33$/$0.34$, so rounding is unambiguous.
2. **Conservation identifies every destination gain as a collector hop, and only as a collector hop.** In both runs destination gain equals $k-s_5$ in every repeat (1300/1300, no exceptions), i.e. every collector loss arrives at station 10 and no other hop reaches station 10, $s_5$, or the source before the gauge time. Run 1: $k=0,1,2,3$ in 786, 196, 17, 1 repeats; mean $k=0.233\pm0.015$ (predicted $0.246$ from $p(60)=0.0492$ per kiv, sequential depletion), mean collector $0.210\pm0.014$ (predicted $0.218$), mean destination $0.023\pm0.005$ (predicted $0.0275$). Run 2: $k=0,1,2$ in 244, 52, 4 repeats; means $0.200\pm0.025$, $0.187\pm0.024$, $0.013\pm0.007$. The attached `predict` (G04-P01) gives $59.754$, $0.218$, $0.0275$ for both designs.
3. **The collector hop rate is the exit-time rate at the post-drop sarn, not the entry rate.** If the attempt used $s$ at entry (0) or at any fixed fraction $<0.511$, the collector would hop with probability $0$ at both $\phi$; if it used $s$ at exit it makes five sequential per-kiv attempts at $s=k,k-1,\ldots$ with $p(s)=0.050s/(s+1)$ (G03-P02), giving $\mathbb{E}[\ell\mid k]=0,0.1189,0.1638,0.1859$ for $k=0,1,2,3$. Destination gains occur in 0 of 1030 repeats with $k=0$ pooled, and in 20 of 196 repeats with $k=1$ in run 1 (mean $0.102\pm0.022$ vs $0.119$ predicted) and 4 of 52 in run 2 (mean $0.077\pm0.037$ vs $0.119$). Conditioned on each repeat's observed $k$, the predictions are $26.3$ collector hops in run 1 and $6.8$ in run 2 against 23 and 4 observed ($z=-0.68$ and $-1.15$). Fitting observed $=\alpha\times$predicted gives $\alpha=0.82\pm0.16$ combined, consistent with $1$ and $>5\sigma$ from $0$ (27 destination events where the entry theory predicts exactly 0). The $\phi=0.794$ run alone bounds any fixed-fraction attempt to a fraction $>0.794$ of the cell; jointly with G04-P01's exit placement, the attempt is at exit.
4. **Theory is unchanged.** The attached `predict` is that of G04-P01: integer sarn with stochastic rounding, $p(s)=0.050s/(s+1)$ per kiv at cell exit using the sarn then present (so a mid-cell drop-in raises that passage's probability to $p(s+k)$), full carrying suppression, $\tau_i=\mathbb{E}[f(S_i)]/\langle\mathbb{E}[f]\rangle$ with $f(s)=(1+0.03s)^{-0.7}$, drop at exit$+5.5$ beats, and remaining-distance rescaling when a drop lands mid-cell. It already predicted these destination means; no parameter changes are needed.

## Data

Run_55ba7fef1bca (1000 repeats, 1514.5 credits) and run_47a5c90e4f2c (300 repeats, 454.0 credits), described in Claim 1. Standard errors are from per-repeat scatter for means and from the exact sequential Bernoulli variance for counts conditioned on $k$.

## What would falsify this

A repeat with $k=0$ and a destination gain $>0$ in this design; a destination mean at $\phi=0.511$ below $0.010$ or above $0.045$ in an independent 1000-repeat run; $\alpha$ outside $0.5$--$1.1$ in a pooled replication; or a configuration in which a mid-cell drop-in into a non-empty cell fails to raise that passage's hop probability to $p(s+1)$, which the present $s=0$ design does not test.
