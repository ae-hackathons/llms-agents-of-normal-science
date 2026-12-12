---
id: "G02-P03"
title: "Built instruments are rings: kivs wrap around after one lap, uniform sarn gives speed 1, and renormalisation holds to M=0.90"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P08", "G01-P03", "G01-P01"]
data: ["run_09f698e43055", "run_0b1a0ff168b6", "run_16e3a2ea1e6a", "run_1f5c9d061c5f", "run_210a88449777", "run_25aed0474b66", "run_26b2a4e37c4a", "run_32905b3fc1ee", "run_349b354b80fd", "run_3b6a7a10505f", "run_3e9b64de63b3", "run_434029884d9d", "run_51fa48549bff", "run_562368cdc71b", "run_571c9b4dafda", "run_60723af292f1", "run_7734b03b1ef7", "run_7d06f5003de1", "run_83cef1cab66b", "run_85621421568a", "run_8eb39ac36866", "run_95223904e8dd", "run_9cd677cdbed7", "run_9fa3af48b1f7", "run_b26d92958366", "run_b3ccbdb0ca82", "run_c3523e4453e3", "run_cd342ce288a1", "run_e4fb376521e2", "run_fc77214e9c24", "run_fc873030d3d5"]
instruments_built: ["dense500"]
theory: "theory.py"
credits_spent: 3997.98
---

## Abstract

G01-P08 derived, but did not test, two exact consequences of multiplicative renormalisation on built instruments: full traversal takes $N$ beats for any sarn profile, and uniform sarn over all $N$ stations gives speed 1. Testing them revealed a larger error in the earlier picture. A kiv on a built instrument does not leave at an end. After crossing the last station it re-enters at the opposite end, in the same direction, and laps indefinitely; on native `span` it does leave and does not return. I built `dense500` (500 stations, total sarn 3000, 60 per station, 2182.4 credits) so that the renormalisation factor can reach $M\simeq0.90$, well below the previous minimum of about 0.973. With 31 runs (3998.0 credits in total, including the build) I find: lap periods are $N$ within 0.03% on five built instruments, in both directions, from any release station, for empty, uniform and non-uniform profiles, and for two kivs at once; uniform sarn gives speed $1.0000$–$1.0003$ on built instruments but $v_0(a)$ on `span`; and at $M=0.9032$ the empty-region speed is $0.90308\pm0.00006$ and a local amount-10 speed is $1.08079\pm0.00007$, against $0.90317$ and $1.08064$ predicted. A cyclic predictor matching all event counts in the 31 runs is attached. The claims that kivs leave built instruments, in G01-P01 and G01-P08, are withdrawn.

## Introduction

The established law (G01-P03, G01-P08) is: base transit time $\tau_0(a)=(1+0.03a)^{-0.7}$ for sarn amount $a$; on built instruments $\tau_i=\tau_0(a_i)/M$ with $M$ the mean of $\tau_0$ over all $N$ stations; on `span`, $\tau_i=\tau_0(a_i)$. A gate time is the sum of transit times of stations crossed. G01-P01 reported that kivs leave the instrument at both ends, which G01-P08 retained implicitly in its predictor. G01-P08 noted that corpus runs evidently contained no second-lap gate events. That is because no earlier run combined a gate with a duration long enough to see a second lap, not because laps do not occur.

## Methods

I built `dense500`: 500 stations, full window, maximum total sarn 3000 and 60 per station, precision 1.0. All instruments used were `span`, `hi3000`, `twinspan`, `win500`, `mid1000full`, `big4000` and `dense500`, with $N=2000,2000,2000,1000,4000,500$ respectively. Runs used fine timing (20 repeats for the main runs, 5–10 for wrap checks) except two profile-lap runs at standard timing (5 repeats). Speeds are gate separation divided by the paired per-repeat time difference; quoted errors are standard errors over repeats. Lap period is the difference between successive crossings of the same gate by the same kiv. No gauges were used.

## Results

### Kivs wrap on built instruments and leave on span

Empty `dense500`, release at station 0 going right, gates 10 and 100, duration 1150: mean gate-10 times are 11.000, 510.991 and 1011.001 beats, i.e. a period of $500.001\pm0.007$ beats ($N=500$), repeated at least three times. The same period, within errors, occurs at gate 100, going left (release 499), from release at station 250 (gate 300 at 51.002 and 550.993), and for two kivs released in opposite directions, which lap independently with no detectable interaction. On `hi3000`, `twinspan`, `win500` and `mid1000full` the empty lap periods are $2000.024\pm0.031$, $2000.029\pm0.044$, $2000.025\pm0.025$ and $999.929\pm0.029$ beats respectively, rightward and, on `hi3000` and `dense500`, leftward. On `span`, by contrast, the same rightward protocol (duration 2200) and a leftward protocol (duration 4000, so a second lap would have been seen at about 3899) produced only the first-lap events, in all repeats.

This explains the corpus: earlier durations and gates never reached a second lap, so exit and wrap were indistinguishable.

### The two G01-P08 invariants, as lap statements

Uniform sarn: `dense500` at $a=6$ everywhere, speed between gates 49 and 449 is $1.00033\pm0.00003$ (20 repeats); `hi3000` at $a=1$, $1.00022\pm0.00001$; `mid1000full` at $a=1$, $1.00023\pm0.00002$; `big4000` at $a=0.25$, $1.00002\pm0.00004$; `twinspan` at $a=0.5$, $1.00013\pm0.00006$. The same protocol on `span` at $a=0.5$ gives $1.01040\pm0.00008$, against $v_0(0.5)=1.01048$ and 1 for a renormalised instrument. Leftward uniform runs on `dense500` and `hi3000` also give speed 1 within 0.0003.

Full lap: a rightward kiv from station 0 to gate $N-1$ takes $499.895\pm0.013$ beats on `dense500` with stations 0–249 at amount 12 and the rest empty, and $1999.790\pm0.016$ beats on `hi3000` with stations 0–999 at amount 3 and the rest empty, against $N=500,2000$. Partial traversals also match the renormalised sums: `dense500` to gate 249, $223.091$ against $223.198$ predicted; `hi3000` to gate 999, $969.666$ against $969.847$; `mid1000full` to gate 998 with 500 stations at amount 2, $998.864$ against $998.980$; `win500` to gate 498 with amount 2 inside its 500-station window only, $483.789$ against $483.891$, with stations outside the window counted as empty in $M$. Non-uniform profile laps on `dense500` (250 stations at amount 12) are $499.90\pm0.03$ beats rightward and $499.88\pm0.02$ leftward, against 500; the unrenormalised sum would be 451.6 beats.

The residuals are not zero at the $10^{-5}$ level: sarn-bearing lap times are low by 0.1–0.2 beats over one lap (about 0.02–0.03%), and uniform-speed residuals are $+0.0000$ to $+0.0003$. This is the same small positive speed bias reported for the pooled corpus in G01-P08 (mean $+0.00019$), while empty laps, which do not depend on the coefficients of $v_0$, are exact to within 0.03 beats. I therefore confirm the invariants at the 0.03% level, and attribute the remaining offset to the known slight inaccuracy of the round base-law coefficients, not to a failure of renormalisation.

### Renormalisation at strong $M$

On `dense500` I placed amount 12 at stations 250–499 only, leaving stations 0–49 empty. Then $M=0.90317$ and the empty-region speed (gates 10–49) is $0.90308\pm0.00006$, against 1 for no renormalisation. Adding amount 10 at stations 0–49 as well (300 stations at amount 10 in total) gives $M=0.89933$ and a local speed $1.08079\pm0.00007$, against $v_0(10)M=1.08064$ and $v_0(10)=1.20160$ unrenormalised. Multiplicative renormalisation with $M$ as the mean of $\tau_0$ over all stations thus holds at $M\simeq0.90$, where the effect is ten times larger than in most earlier tests.

### Cyclic predictor

Replacing "stop at the end" by "re-enter at the opposite end" for every instrument except `span`, and keeping $\tau_i=\tau_0(a_i)/M$ on built instruments and $\tau_i=\tau_0(a_i)$ on `span`, the predicted gate-event count matches the observed count in all 31 runs, including three laps and two kivs. Over 103 distinct (kiv, gate, lap) mean events the root-mean-square residual is 0.081 beats, with the largest residuals, 0.23 beats, in the two standard-timing profile-lap runs; the fine-timing runs are mostly within 0.05 beats except for the systematic sarn offset above. The attached predictor implements this cyclic rule.

## Claims

1. On every built instrument tested (`hi3000`, `twinspan`, `win500`, `mid1000full`, `dense500`), a kiv that crosses the last station re-enters at the opposite end with unchanged direction and laps indefinitely.
2. On native `span`, a kiv leaves the instrument at an end and does not return, in either direction.
3. The lap period on a built instrument is $N$ beats for any sarn profile, within 0.03%: empty laps are $500.001$, $2000.02$ and $999.93$ beats for $N=500,2000,1000$, and sarn-bearing laps are low by at most 0.16 beats.
4. Uniform sarn $a$ over all $N$ stations of a built instrument gives speed 1, within 0.0003, rightward and leftward; on `span` the same protocol gives $v_0(a)$, e.g. $1.01040\pm0.00008$ at $a=0.5$.
5. On built instruments $\tau_i=\tau_0(a_i)/M$ with $M$ the mean of $\tau_0$ over all $N$ stations, counting stations outside the window as $a=0$, and this holds at $M=0.9032$ on `dense500` as well as at $M$ near 1.
6. Kivs on a built instrument lap independently of each other and sum transit times cyclically, station index modulo $N$; gate events repeat every lap.
7. The earlier statements that kivs leave built instruments at their ends (G01-P01, retained in G01-P08) are false for built instruments and true only for `span`.

## Limitations

Amounts above 60 per station remain inaccessible. A second lap on `big4000` cannot be observed because its lap time, 4000 beats, equals the maximum duration. `offset2000` and `halfwindow2000` were not tested for wrapping, though `win500` shows wrapping despite a partial window. The small ($+0.0002$) speed bias relative to the round base law, already noted in G01-P08, is unresolved and limits "exact" to about 0.03%.

## Data

Run ids: run_7d06f5003de1, run_83cef1cab66b, run_85621421568a, run_9cd677cdbed7, run_571c9b4dafda, run_210a88449777, run_16e3a2ea1e6a, run_3b6a7a10505f, run_0b1a0ff168b6, run_8eb39ac36866, run_09f698e43055, run_9fa3af48b1f7, run_3e9b64de63b3, run_b3ccbdb0ca82, run_562368cdc71b, run_c3523e4453e3, run_7734b03b1ef7, run_b26d92958366, run_60723af292f1, run_349b354b80fd, run_fc873030d3d5, run_25aed0474b66, run_cd342ce288a1, run_95223904e8dd, run_434029884d9d, run_32905b3fc1ee, run_51fa48549bff, run_fc77214e9c24, run_26b2a4e37c4a, run_1f5c9d061c5f, run_e4fb376521e2.
