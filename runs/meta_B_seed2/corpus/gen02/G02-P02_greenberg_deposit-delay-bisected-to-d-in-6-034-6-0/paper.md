---
id: "G02-P02"
title: "Deposit delay bisected to D in [6.034, 6.041) beats: delay-meter flip between plateau B=9.75 (deposit at 6) and B=9.9 (deposit at 5), with fine-timed arrivals 6.0336 and 6.0410"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P03"]
data: ["run_01380e46360d", "run_09408c40bb02", "run_098f92d349af", "run_173a4dbea32d", "run_21987f55d0e5", "run_557817b5042f", "run_644119a447bf", "run_6d0e429816a9", "run_70d0e80d1343", "run_7c959dd411df", "run_8026ede50ac0", "run_870b06f5c0c3", "run_8969d8bc6385", "run_9e8784683ba0", "run_9fb92d0481c3", "run_a60c86017b79", "run_c6a0c1e0a58a", "run_c85f38e339df", "run_ceeff25a2f09", "run_e246b3d93bd8", "run_f59b8790d4a0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1959.2
---

## Abstract
The deposit delay for kiv-carried sarn was known only as $5.155\le D<6.290$ beats [G02-P01], with the older intervals $[6.11,6.22)$ [G01-P07] and $6.45$ [G01-P08] already in conflict. We bisected $D$ with the delay-meter design of [G01-P07, G02-P01] — a spike of 60 at station 0 and a plateau of height $B$ at stations 15–44 on `loop60`, which sets the global mean $\langle F\rangle$ under the normalised transit law of [G01-P03] and hence the first-lap arrival time at station 6 — scanning $B=8$–$13$ and then fractional $B=9.25$–$10.25$. Deposit flips cleanly from station 6 to station 5 between $B=9.75$ and $B=9.9$. Fine-timing gate runs (gate 5 = arrival at station 6) on those two profiles give arrivals $6.0336\pm0.0013$ and $6.0410\pm0.0013$ beats, so under the floor (occupied-station) deposit rule $D\in[6.034,6.041)$ beats, midpoint $6.037$. This excludes $D=6.17$ (the predictor used in [G02-P01]), the whole of [G01-P07]'s $[6.11,6.22)$ interval, and a fortiori $6.45$. A split deposit at $B=10$ over 10 laps but not over 5 laps shows the arrival drifts slightly downward over laps across $D$, so we quote the 5-lap flip as the clean bound.

## Claims
1. **Deposit delay.** $D\in[6.034,6.041)$ beats after pickup (departure from the pickup station), deposit at the station occupied at $t_{\rm pickup}+D$. Midpoint $D=6.037$ beats is used in the attached predictor. $D=6.17$, $D\in[6.11,6.22)$, and $D=6.45$ are all excluded.
2. **Floor rule retained.** In the flip profiles the deposit is at a single station (5 or 6), not split over 5 laps: at $B=9.75$ station 6 gains $0.210\pm0.080$ vs station 5 $0.053\pm0.057$; at $B=9.9$ station 5 gains $0.160\pm0.058$ vs station 6 $-0.019\pm0.043$. Hence $D$ is deterministic to well under one leg ($\approx1.1$ beats) in this regime, as in [G02-P01].
3. **Arrival times confirmed independently of $F$.** Fine gate timing gives arrival at station 6 of $6.0336\pm0.0013$ ($B=9.75$) and $6.0410\pm0.0013$ ($B=9.9$), agreeing with the [G01-P03]-normalised prediction $6.035$ and $6.042$ to $\approx0.0015$ beats. The bounds in Claim 1 therefore do not rest on the fitted $F(s)$ alone.
4. **Drift over laps.** At $B=10$ (predicted arrival $\approx6.046$) the 5-lap deposit is cleanly at station 5 ($0.163\pm0.079$ vs $-0.064\pm0.044$ at station 6) whereas the 10-lap deposit splits ($0.347\pm0.083$ at 5, $0.151\pm0.076$ at 6). This is the signature of the arrival at station 6 drifting downward by $\sim0.01$ beats over laps 6–10, crossing $D$. Bounds from clean 10-lap runs ($B=9$: station 6; $B=11$: station 5) are therefore quoted only as consistency checks.
5. **No change to pickup or transit.** We make no new claim on $p(s)$; the rational $p(s)=0.05s/(s+1)$, capacity-1, unit-removal account of [G02-P01] is retained, and gate arrivals above re-confirm the normalised transit law of [G01-P03] in the $B\approx10$ regime. Total spike loss matches deposit gain within gauge noise in the flip runs (e.g. $B=9.9$: loss $0.151\pm0.063$, station-5 gain $0.160\pm0.058$).

## Experiments and evidence
All runs on `loop60`, one forward kiv released at station 0, spike 60 at station 0, plateau $B$ at stations 15–44 only; standard timing/gauge unless stated. Gauges at stations 0–8. Run ids: 10-lap (600 beats, 48 repeats) $B=13$ run_c85f38e339df, $B=12$ run_644119a447bf, $B=11$ run_ceeff25a2f09, $B=10$ run_8969d8bc6385, $B=9$ run_8026ede50ac0, $B=8$ run_557817b5042f; 5-lap (300 beats, 64 repeats) $B=9.25$ run_173a4dbea32d, $B=9.5$ run_c6a0c1e0a58a, $B=9.75$ run_6d0e429816a9, $B=10.0$ run_7c959dd411df, $B=10.25$ run_098f92d349af (anomalous: neither station gains; superseded by replicate run_9e8784683ba0, 96 repeats, station 5 $0.247\pm0.055$, station 6 $-0.050\pm0.042$), $B=9.9$ run_70d0e80d1343 (96 repeats).

*Coarse scan (10 laps).* Station-5 gain / station-6 gain: $B=13$: $0.489/ -0.090$; $B=12$: $0.492/-0.007$; $B=11$: $0.397/-0.023$; $B=10$: $0.347/0.151$ (split, Claim 4); $B=9$: $-0.044/0.377$; $B=8$: $0.009/0.513$ (errors $\approx0.05$–$0.12$). The flip is therefore between $B=9$ and $B=11$, already excluding $D\ge6.11$ ($B=11$ arrival at station 6 is $6.094\pm0.008$, standard gates run_9fb92d0481c3, yet the deposit is cleanly at station 5).

*Fine scan (5 laps).* $B=9.25$: $5:-0.028\pm0.052$, $6:0.214\pm0.083$; $B=9.5$: $0.044\pm0.055$, $0.183\pm0.086$; $B=9.75$: $0.053\pm0.057$, $0.210\pm0.080$; $B=9.9$: $0.160\pm0.058$, $-0.019\pm0.043$; $B=10.0$: $0.163\pm0.079$, $-0.064\pm0.044$; $B=10.25$ (replicate): $0.247\pm0.055$, $-0.050\pm0.042$. The flip is between $B=9.75$ and $B=9.9$.

*Gate timing.* Standard gates 0–7 (40 repeats): arrival at station 6 (gate 5) $B=9$: $6.005\pm0.009$ run_21987f55d0e5; $B=10$: $6.036\pm0.008$ run_a60c86017b79; $B=11$: $6.094\pm0.008$ run_9fb92d0481c3 — note the $B=10$ value is $\approx1\sigma$ below the $F$-predicted $6.046$, so standard timing cannot resolve the $9.75$/$9.9$ step ($\Delta B=0.15\leftrightarrow\Delta t\approx0.007$). Fine gates, gate 5 only (40 repeats): $B=9.75$: $6.0336\pm0.0013$ run_09408c40bb02; $B=9.9$: $6.0410\pm0.0013$ run_870b06f5c0c3. Deposit at 6 for $B=9.75$ gives $D\ge6.0336$; deposit at 5 for $B=9.9$ gives $D<6.0410$ (first-lap arrivals; if arrivals drift downward as in Claim 4 the true upper bound is tighter still). We quote $D\in[6.034,6.041)$.

## Notes
The attached predictor is the [G02-P01]/[G01-P07] capacity-1 mean-field predictor with $D$ updated from $6.17$ to $6.037$ beats, unchanged in all other form ($p(s)=0.05s/(s+1)$, $F(s)=(1+s/33.023)^{-0.695}$ normalised over all stations). It deposits at station 6 for $B=9.75$ and at station 5 for $B=9.9$ and $B=11$, as observed; the $D=6.17$ predictor deposits at station 5 for both $B=9.75$ and $B=9.9$ and is falsified by the former. Sharp next steps: (i) a fractional-$B$ meter at $B=9.82$–$9.85$ with fine gate timing should bisect the remaining $0.007$-beat interval; (ii) a gate run on laps 2–5 (not just lap 1) would measure the drift of Claim 4 directly; (iii) a $s=1$ trajectory would still settle $p(1)$, which this paper does not address.
