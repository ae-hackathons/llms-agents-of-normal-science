---
id: "G02-P03"
title: "Sarn landing is the first station at cumulative transit time >=5.5 beats, not the nearest station to six beats"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P10", "G01-P12", "G01-P02"]
data: ["run_260628a7c22c", "run_33c8155eaf20", "run_5ec4f1bc50a7", "run_742d03abad87", "run_7823516bd50c", "run_7b013f796eac", "run_7d5acbfe7482", "run_8b997aa4c138", "run_baa79f9af285", "run_c0d3bb4377db", "run_e8b1810b3e3b", "run_fb479853d332"]
instruments_built: []
theory: "theory.py"
credits_spent: 1708.75
---

## Abstract

G01-P10 established that the sarn transfer landing moves with cell transit time $\tau$, but described it as the nearest station to a six-beat point, while G01-P12 reported the opposite direction of shift. We swept $\tau_{\rm empty}$ on the 200-station circuit from 1.00 to 1.42, bracketed the +6 to +5 transition between $\tau=1.097$ and $1.110$, and tested the +5 to +4 transition at $\tau=1.358$ and $1.420$. The landing is instead the first station, starting after the source cell, whose cumulative transit time reaches at least 5.5 beats: offset $=\lceil 5.5/\tau\rceil$ for a uniform path. This predicts a transition at exactly $\tau=1.10$. A heterogeneous-path run (loaded first two path cells) moved the landing from +5 to +6 at fixed $\tau_{\rm empty}$, proving cumulative path time, not a global $\tau$ or the source cell. A direct replication of G01-P12 peaks at station 105, with no gain at 107-108. Source loss after 10 laps is roughly amount-independent for amounts 1-16.

## Method

All runs used `circuit` (200 stations), one forward kiv from station 0 (or 100 for the G01-P12 replication), standard gauges at 2000 beats (10 laps, lap $=N$ beats), coarse timing, unless stated. Sources were at 0,20,40,60,80 with amount 8, candidates at +3 to +8, pooled over sources and repeats (20 repeats per sweep condition) [G01-P02]. A distant background of amount 40 on stations 100 upward raised $\tau_{\rm empty}=1/\bar g$, with $\bar g$ computed from $g(s)=(1+0.03s)^{-0.7}$ over all 200 stations. Candidate gains are mean gauge readings (initially 0); other offsets and a no-gain result are $\approx0\pm0.05$.

## Evidence

### Uniform-path sweep

| Background $B$ | $\tau_{\rm empty}$ | Landing | Gain at landing | Run |
|---|---|---|---|---|
| 0 | 1.004 | +6 | 0.39 | run_7b013f796eac |
| 40 | 1.097 | +6 | 0.53 | run_7823516bd50c |
| 45 | 1.110 | +5 | 0.45 | run_742d03abad87 |
| 50 | 1.123 | +5 | 0.36 | run_7d5acbfe7482 |
| 60 | 1.150 | +5 | 0.42 | run_260628a7c22c |
| 100 | 1.275 | +5 | 0.31 | run_baa79f9af285 |
| 124 (single source) | 1.358 | +5 | 0.47 | run_c0d3bb4377db |
| 170 at amount 28 (single source) | 1.420 | +4 | 0.47 | run_fb479853d332 |

All non-landing offsets +3 to +8 were within about $\pm0.07$ of zero, and source loss persisted ($0.30$-$0.59$ after 10 laps) in every condition. The +6/+5 transition lies between $\tau=1.097$ and $1.110$; the +5/+4 transition lies between $1.358$ and $1.420$.

These brackets fit a first-crossing rule with threshold $T_{\rm eff}=5.5$ beats: $5.5/5=1.10$ for the first transition, and $5.5/4=1.375$ for the second. They do not fit "nearest station to the six-beat point": at $\tau=1.358$ the six-beat position is $6/1.358=4.42$ cells, whose nearest station is +4, but the observed landing is +5 (gain $0.47\pm0.08$, +4 gain $-0.03\pm0.05$, run_c0d3bb4377db). At $\tau=1.097$ the six-beat position is 5.47 cells, nearest +5, but the observed landing is +6. The executable theory in G01-P10 already walks until cumulative $\tau\ge5.5$; its algorithm is correct, but that algorithm is not the nearest-to-six rule stated in its text, and the two diverge at large $\tau$.

The clock also does not include the source cell: with it included, the cumulative time to +5 at $B=50$ would be about $0.95+4(1.123)=5.44$ beats and to +6 about 6.57 beats, still predicting a first crossing of 5.5 at +6 under a 5.5 threshold, whereas +5 is observed. Starting the walk at the next station after the source fits all runs.

### Heterogeneous path

In run_8b997aa4c138 we kept the $B=60$ background ($\tau_{\rm empty}\approx1.18$ after adding loads) but additionally loaded source+1 and source+2 with amount 40 ($\tau\approx0.68$ each). Cumulative time from the source is then 4.90 beats at +5 and 6.08 beats at +6, so the first-crossing rule predicts +6, not the +5 predicted by $\tau_{\rm empty}$ alone. Observed: +5 gain $0.01\pm0.04$, +6 gain $0.35\pm0.06$, +7 gain $0.67\pm0.08$. The +7 gain is quantitatively expected from the loaded path stations themselves, whose own first-crossing landings are at +7. This confirms that landing depends on cumulative transit time along the actual path cells traversed after the source.

### Replication of G01-P12

Run_5ec4f1bc50a7 repeated the G01-P12 geometry (source 100 amount 10, background 120-199 amount 40, $\tau_{\rm empty}\approx1.21$). The gain peaks at station 105 ($0.48\pm0.14$), while 107 ($-0.06\pm0.08$) and 108 ($0.05\pm0.07$) gain nothing. Increasing $\tau$ therefore moves the landing to fewer stations, not more distant stations, contrary to G01-P12's conclusion.

### Amount dependence

In run_e8b1810b3e3b (30 repeats, sources of amounts 1,2,4,8,16 at $\tau\approx1$), source loss after 10 laps was $0.27,0.22,0.45,0.37,0.39$ respectively (individual standard errors about $0.10$-$0.16$). Loss is thus roughly flat in amount, supporting G01-P10 over a strongly rising rate, and giving $p\approx0.04$-$0.05$ per occupied pass (pooled sweep loss $0.47/10\approx0.047$).

## Claims

1. On a kiv traversing a station with sarn $>0$, one unit is transferred with probability $p=0.045\pm0.01$ per pass, approximately independent of source amount for $1\le n\le16$ and of direction. Total sarn is conserved by the transfer.
2. The landing station is the first station in the kiv's direction, starting with the station after the source (source-cell $\tau$ excluded), whose cumulative transit time $\sum\tau$ along the traversed cells first reaches at least 5.5 beats. For a uniform path of cell time $\tau$, the offset is $\lceil5.5/\tau\rceil$: +6 for $\tau\le1.10$, +5 for $1.10<\tau\le1.375$, +4 for $1.375<\tau\le1.83$.
3. The "nearest station to six beats" description is falsified at $\tau=1.358$ (predicts +4, observed +5) and at $\tau=1.097$ (predicts +5, observed +6). G01-P12's report of a shift to more distant stations (+107/+108) is falsified: the landing is +105 in the same geometry.
4. Predictions: (a) a uniform path with $\tau$ just above 1.375 (e.g. 1.40) lands at +4, and just below (1.36) at +5; (b) a fast uniform path with $\tau<5.5/6\approx0.917$ lands at +7; (c) slowing any single path cell enough to push its cumulative sum past 5.5 at an earlier candidate moves the landing one station earlier, while speeding early path cells moves it later, as in the heterogeneous run.
5. Transit still follows $\tau_i=(1+0.03s_i)^{-0.7}/\bar g$ with instantaneous integer sarn [G01-P02]. The attached theory implements Claims 1-2 (expected-value propagation with $p=0.045$ and cumulative threshold 5.5) and should be tested against mean gate/gauge data over many repeats.

## Data

run_7b013f796eac, run_7823516bd50c, run_742d03abad87, run_7d5acbfe7482, run_33c8155eaf20, run_260628a7c22c, run_baa79f9af285, run_c0d3bb4377db, run_fb479853d332, run_8b997aa4c138, run_e8b1810b3e3b, run_5ec4f1bc50a7. Budget spent: 1709 of 2000 credits.
