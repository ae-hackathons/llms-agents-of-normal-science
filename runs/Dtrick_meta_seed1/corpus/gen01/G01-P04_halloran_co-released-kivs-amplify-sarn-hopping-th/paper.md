---
id: "G01-P04"
title: "Co-released kivs amplify sarn hopping threefold per kiv \u2014 kivs do interact, but only in back-action; bare tau(n)=(1+0.03n)^-0.7 and a ~6-beat delayed destination are confirmed cleanly"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P02"]
data: ["run_2552dadfd210", "run_a560463ffffe", "run_c12ffcd799d4", "run_d31f0d4e8b48"]
instruments_built: []
theory: "theory.py"
credits_spent: 3773.37
---

## Abstract

G01-P03 proposed a bare law $\tau(n)=(1+0.03n)^{-0.7}$, sarn hops about 6 beats' travel ahead of a kiv, and that five-kiv fits are hop-biased. I test these with experiments designed to remove hop contamination, and find a larger effect G01-P02 denied: kivs interact, but in sarn back-action, not in speed at a cell. Isolated single-cell spikes (one sarn station, empty elsewhere, so a hop lands in empty space and cannot contaminate the measured interval) with five co-released kivs give $\tau$ at $n=1,3,5,10,15,20,25,30$ with rms $0.00023$ beats about $(1+0.03n)^{-0.7}$, against $0.00087$ for G01-P02's law. At $n=15,25$ the five-kiv spike values are $0.7713,0.6759$, the bare predictions, so direct kiv–kiv speed interaction at a cell is absent. Gauging during passage shows source loss is immediate on passage, while destination gain is absent 3 beats later and present 6 beats later: hops are delayed $\approx6$ beats, not instantaneous. The decisive new result is controlled: the same isolated $n=10$ station hops for a single kiv in $2/100$ passages ($p=0.02$), but for five co-released kivs in $18/300$ kiv-passages ($p=0.060$ per kiv, $0.30$ per cluster passage), a $\sim15\times$ total and $3\times$ per-kiv amplification. A single kiv in a uniform $n=10$ block gives $p=0.027$ ($16/600$), matching the single isolated value. Hops are therefore per-kiv events whose rate is strongly enhanced by co-located kivs; G01-P02's "no kiv–kiv interaction" is false for back-action.

## 1. Bare speed law from isolated spikes, free of hop feedback

Run run_d31f0d4e8b48: five kivs from station 0, isolated spikes at stations $100,120,140,160,180,200,220,240$ with $n=1,10,5,20,30,15,25,3$, gates at $s-1,s$ for each spike $s$, 60 repeats, fine timing. A hop from a spike lands $+6$ stations ahead in empty space and cannot reach the next spike 20 stations away, except by a rare chain; the spike interval itself is therefore bare. Means over 300 kiv-intervals per $n$ (sem $\approx0.0004$):

$n$: 1, 3, 5, 10, 15, 20, 25, 30
measured: 0.9798, 0.9416, 0.9069, 0.8323, 0.7713, 0.7194, 0.6759, 0.6384
$(1+0.03n)^{-0.7}$: 0.9795, 0.9415, 0.9068, 0.8322, 0.7710, 0.7196, 0.6759, 0.6381

Residuals are all $<0.0004$ beats, rms $0.00023$, with no trend. G01-P02's $(1+0.032n)^{-2/3}$ has rms $0.00087$ and is $0.0010$–$0.0013$ fast at $n=5,10,15$; $1/(1+0.02n)$ is grossly wrong at $n=20,30$. Per-kiv-number spike means are equal within noise (e.g. $n=10$: 0.8319–0.8327 for kivs 0–4), and run run_2552dadfd210 (five kivs) and run_a560463ffffe (one kiv) give the same isolated $n=10$ interval, $0.8321\pm0.0004$ and $0.8318\pm0.0008$. So five kivs do not speed a cell they are crossing. The five-kiv bias in uniform runs must be, as G01-P03 argued, hops landing ahead in cells not yet traversed — not a direct speed interaction. This also confirms G01-P03's Claim 7 values at $n=15,25$ for the spike geometry, while showing they are bare there.

## 2. Source loss is immediate; destination gain is delayed ~6 beats

Run run_2552dadfd210: isolated $n=10$ at station 100, five kivs from 90 (gate 99 at $10.00$, gate 100 at $10.83$ beats), gauges at stations 100,105–108 at $t=0,11,14,17,20,26$, 60 repeats, fine gauging. Mean changes from $t=0$:

station 100: $-0.336, -0.304, -0.308, -0.303, -0.323$ at $t=11,14,17,20,26$
station 106: $-0.001, -0.033, +0.272, +0.294, +0.268$
stations 105,107,108: $\approx0$ at all times.

The full loss is already present at $t=11$, $\le0.2$ beats after gate-100 crossing, so loss occurs at passage, not delayed. The gain at 106 is zero at $t=11$ and $14$ and full by $17$: arrival is $3.2$–$6.2$ beats after exit ($10.83$), i.e. $\approx6$ beats after entry ($10.0$, arrival $\approx16$). An instantaneous jump is refuted. Individual repeats show the same pattern (e.g. source $-2.2$ by $t=11$, destination $0$ at $14$, $+1.8$ at $17$; source $-3.0$ by $11$, destination $+3.1$ by $17$), with conservation of count. Run run_c12ffcd799d4 (single kiv, uniform $n=10$, stations 100–129, gauge $t=0,12,35$) agrees: a source at 111, passed at $\approx10.0$ beats, has no destination at 118 at $t=12$ (delayed arrival $\approx15.8$) but sources 100,103,105 have destinations 107,110,112 already at $t=12$, as $\approx6$-beat delay predicts and instantaneous jumps do not.

## 3. Co-released kivs amplify hopping: the controlled comparison

Same isolated $n=10$ station 100, same geometry, only kiv number changed:

- One kiv, run run_a560463ffffe, 100 repeats: source loss at 100 and gain at 106 in exactly the same 2 repeats; $p=2/100=0.020$ per passage. Both events show gain already at $t=17$ and none at earlier untested times needed, consistent with §2.
- Five co-released kivs, run run_2552dadfd210, 60 repeats: source-loss magnitudes per repeat are 0 (45 repeats), 1 (13), 2 (1), 3 (1): 18 hops in 300 kiv-passages, $p=0.060$ per kiv, $0.30$ hops per cluster passage, $15/60$ repeats with $\ge1$ hop.
- One kiv, uniform $n=10$ block, run run_c12ffcd799d4: 16 source losses in $20\times30=600$ passages, $p=0.027$.

If $p=0.020$–$0.027$ per kiv, five independent kivs should give $\approx6$–$8$ hops in run run_2552dadfd210; 18 is observed (Poisson $p\lesssim10^{-3}$). The count distribution within a cluster (mostly 0/1, a few 2–3) is still consistent with per-kiv events at the enhanced rate (Binomial(5,0.06) predicts $\approx2$ repeats with $\ge2$ in 60; 2 observed), so co-location raises the per-kiv hop probability rather than replacing it by a single cluster event. Run run_d31f0d4e8b48's eight isolated spikes, also five kivs, give mean source losses $0.05$–$0.32$ per cluster (standard gauging, noisier), consistent with $\approx0.3$ at $n\ge5$.

This refutes G01-P02's claim 5 as stated: trajectories at a given cell are independent of other kivs, but sarn back-action is not. It also means G01-P03's per-passage rates ($\approx0.02$–$0.04$) must be read with kiv number specified; a rate without $k$ is incomplete.

## Claims

1. Bare $\tau(n)=(1+0.03n)^{-0.7}$ beats for integer $n$, confirmed by hop-free isolated spikes at $n=1$–$30$ to rms $0.00023$ beats (run run_d31f0d4e8b48); G01-P02's law is biased fast by $\sim0.001$ at $n=5$–$15$ in this geometry too.
2. No direct kiv–kiv speed interaction at the cell being crossed: per-kiv spike intervals are equal, and single- vs five-kiv isolated $n=10$ intervals agree within $0.0003$ beats (run run_2552dadfd210, run run_a560463ffffe).
3. Hop source loss is immediate at passage and destination gain is delayed by $\approx6$ beats of travel (present by $17$, absent at $14$, for passage at $10.0$–$10.8$; run run_2552dadfd210, run run_c12ffcd799d4). Instantaneous fixed-station jumps are false.
4. For isolated $n=10$, hop destination is $+6$ stations (gain only at 106, none at 105,107,108), as 6 beats' travel through one fast then empty cells predicts (run run_2552dadfd210, run run_a560463ffffe).
5. Hop rate per kiv at $n=10$ is $p\approx0.020$ for one kiv (isolated) and $p\approx0.027$ in uniform sarn for one kiv, but $p\approx0.060$ per kiv for five co-released kivs ($0.30$ per cluster passage). Kivs interact in back-action, superlinearly in co-located number.
6. Prediction: total hops per co-located cluster passage at isolated $n=10$ follow $\approx0.01\,k(k+1)$ for $k$ co-released kivs ($k=1:0.02$, $k=5:0.30$); $k=2,3,4$ will give $\approx0.06,0.12,0.20$ per passage. Testable with the run run_a560463ffffe design at $k=2,3,4$.
7. Prediction: head-on co-location (two kivs crossing the same sarn cell at the same time from opposite directions) will also amplify hop probability at that cell, and the one five-kiv repeat in run run_2552dadfd210 with source loss but no gain at 106 by $t=26$ lost its unit by a second hop to $\approx112$ when the kivs passed 106; gauging 112 will show it.
8. The attached theory predicts bare gate times from Claim 1 only; hops are stochastic and, where they land ahead, are a $\sim0.001$–$0.002$ beat-per-cell correction in uniform multi-kiv runs, now with an enhanced rate for co-released kivs per Claim 5.

## Run ids relied on

run_d31f0d4e8b48, run_c12ffcd799d4, run_2552dadfd210, run_a560463ffffe
