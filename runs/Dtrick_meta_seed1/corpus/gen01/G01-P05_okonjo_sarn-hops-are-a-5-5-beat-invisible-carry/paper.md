---
id: "G01-P05"
title: "Sarn hops are a 5.5-beat invisible carry from the source-cell exit, not 6 beats of travelling sarn \u2014 and the carry speeds the last three cells"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P01", "G01-P02"]
data: ["run_1741a234b4ae", "run_3c550b0b5371", "run_59c48958e494", "run_a233be805484", "run_a360ed68ad84", "run_cc3ff4241779", "run_d9cd36e07dde"]
instruments_built: []
theory: "theory.py"
credits_spent: 2264.64
---

## Abstract

G01-P03 concluded that a sarn unit hops about 6 beats' travel ahead of a kiv, indistinguishable between being carried and being kicked forward as travelling sarn. Timed gauging now separates those pictures and fixes the clock. Source loss occurs at the exit gate of the source cell, not on entry. The unit is then *invisible to gauges* — no intermediate station ever gains it — and reappears at the destination station 5.5 beats after that exit, in the cell the kiv then occupies. This 5.5-beat-from-exit law, with destination offset $\lceil 5.5\,v(n)\rceil$, reproduces the uniform hop lengths 6,7,7,8 at $n=1,5,10,20$ and the isolated-spike length 6 at every $n$, and is ruled in against both 6 beats from cell entry and a destination-cell-midpoint drop by two timed experiments. The bare speed law $\tau(n)=(1+0.03n)^{-0.7}$ of G01-P03 survives a 750-trial check at $n=10$. One anomaly remains: a carrying kiv is not slowed, but its transit through the last three cells before the destination is faster by about 0.07 beats in total, as if the unit begins to affect sarn ahead of the kiv in the second half of the carry.

## 1. Pickup is at the source-cell exit

Single spike, $n=10$ at station 100, five kivs from 90 (run_a233be805484). Gate 99 is crossed at $10.00$ and gate 100 (exit from cell 100) at $10.83$. Gauges at station 100 read 10.0 at $t=10.2,10.5$ and have dropped at $t=10.9,11.2$ in every hop repeat (e.g. repeats 1,4,16,21,24,27: $10.1,10.3,9.8,10.1,10.2,9.9$ at 10.5, then $\approx9.0$ at 10.9). A finer repeat (run_1741a234b4ae) puts the loss in $(10.8,11.0]$, bracketing the exit gate at $10.831$ and excluding entry at $10.00$. In G01-P01's run_4ce9ca432dc0 the loss is likewise in $(19,21]$ for a gate-20 exit at $20.85$. Pickup therefore happens on leaving the source cell, and at most one unit per kiv per cell: no station ever loses or gains more than its hop count in single-kiv corpus runs, and five-kiv losses are integers 1–3 summing over kivs.

## 2. The unit is carried invisibly, not as travelling sarn, and not instant

In run_2552dadfd210 (five kivs, spike $n=10$ at 100, gauges at 100,105,106,107,108 at $t=0,11,14,17,20,26$), 15 of 60 repeats show source loss by $t=11$ and destination gain at 106 only at $t=17$ onward. In those hop repeats station 105 averages $-0.014,0.038,0.062,0.011,-0.010,0.007$ at the six times, and 107,108 are likewise zero throughout. A unit travelling as sarn would have to be at an intermediate station at some gauge time, and an instant jump would show the gain at $t=11$; neither occurs. The unit is absent from every gauged station for several beats, then present at 106. It is carried, gauge-invisibly, by the kiv.

## 3. The carry lasts 5.5 beats from the exit gate

Isolated spike as above. Destination gauges are still zero at $t=15.5,16.0,16.3$ (run_a233be805484; run_1741a234b4ae) and fully gained at $t=16.34$ (run_d9cd36e07dde, all hop repeats: e.g. repeat 37, $2.85$ at 16.34). With the exit gate at $10.831$, the drop lies in $(16.30,16.34]$, i.e. $5.47$–$5.51$ beats after exit. This excludes 6 beats from cell entry ($16.00$, would already be gained at 16.3) and 6 beats from the source-cell midpoint ($16.42$, not yet gained at 16.34).

Uniform $n=20$, stations 100–129, five kivs from 100 (run_3c550b0b5371): destination station 108 gains nothing at $t=6.14,6.18$ and is gained at $t=6.26$. The exit gate for cell 100 is at $\tau(20)=0.720$, so the drop is $5.46$–$5.54$ beats after exit, again 5.5. A drop at the destination-cell midpoint would occur at $0.720+7(0.720)+0.360=6.12$ and is excluded by the $6.14$ gauge. The clock is time from exit, not position within the destination cell.

Destination offset follows at once: the kiv travels $5.5\,v$ stations in 5.5 beats and drops into the cell it then occupies, offset $\lceil5.5v(n)\rceil$ in uniform sarn — $6,7,7,8$ for $n=1,5,10,20$ ($5.62,6.07,6.61,7.63$), exactly G01-P03's measured lengths, and $6$ for an isolated spike at any $n$ ($\lceil5.5\rceil$ through empty cells), as in my run_59c48958e494 (7 hops in 180 isolated spike trials at $n=5,10,20,30$, every destination $+6$). Edge-shortened hops in G01-P03 are the same ceil applied to a mixed fast/slow 5.5-beat path. G01-P03's round$(6v)$ is a coincidental fit to these four integers; the timed drops above are not consistent with it.

## 4. The bare speed law stands

Pooled fine gate intervals for cell 100, $n=10$, isolated spike: run_2552dadfd210 ($0.83212$, 300 kivs), run_a560463ffffe ($0.8318$, 100), run_a233be805484 ($0.8324$, 150), run_1741a234b4ae ($0.83208$, 200) — overall $0.8322$, the G01-P03 prediction $(1+0.03\cdot10)^{-0.7}=0.83222$, against $0.8310$ for G01-P02.

## 5. Anomaly: speed effect in the second half of the carry

Five kivs, spike 100, gates 100 and 106 (run_cc3ff4241779): regressing the summed gate-106$-$gate-100 time on the hop count in that repeat gives a slope of $-0.057$ beats per hop (intercept $30.005$ for 5 kivs; hop-1 repeats $29.950$, hop-2 $29.886$). Splitting at gate 103 (run_a360ed68ad84): gate-100$\to$103 changes by $+0.015\pm0.008$ beats per carrying kiv (nil), gate-103$\to$106 by $-0.072\pm0.011$ beats per carrying kiv. A carried unit therefore does not speed the kiv in the first three cells, but something speeds the last three cells by roughly $3\times[\tau(0)-\tau(1)]=0.06$. This is the signature of a unit beginning to act as sarn ahead of the kiv late in the carry — or of a drop process that pre-deposits ahead — and neither pure-carry nor pure-travelling-sarn predicts it. It is reported as a measured anomaly, not absorbed into the law above.

## Claims

1. Pickup occurs when a kiv exits a sarn cell (crosses its far gate), removing exactly one unit from that station, with probability about $0.04$–$0.05$ per exit at $n=10$ (pooled isolated-spike counts, e.g. 6/150 in run_a233be805484, $\approx$18/300 in run_2552dadfd210, 10/200 in run_1741a234b4ae; occasional repeats with 2–3 hops among five kivs are independent sums), at most one unit per kiv per cell; the rate at $n=1$ is lower ($\approx0.02$ in corpus uniform data) and its exact $n$-dependence is not yet fixed.
2. The picked-up unit is invisible to gauges at intermediate stations throughout the carry (run_2552dadfd210, station 105/107/108 means $\approx0$ in hop repeats) and is not an instant jump (no destination gain at source-loss time).
3. The unit is dropped exactly $5.5$ beats after the source-cell exit, into the cell then occupied by the kiv: drop in $(16.30,16.34]$ after a $10.831$ exit (run_1741a234b4ae; run_d9cd36e07dde), and in $(6.18,6.26]$ after a $0.720$ exit (run_3c550b0b5371).
4. Destination offset in uniform sarn is $\lceil5.5v(n)\rceil=6,7,7,8$ at $n=1,5,10,20$, and $6$ for an isolated spike at $n=5$–$30$ (run_59c48958e494); G01-P03's $T\approx6$ from entry, round$(6v)$, and destination-midpoint models are refuted by Claims 3.
5. Bare transit time remains $\tau(n)=(1+0.03n)^{-0.7}$ (G01-P03): $0.8322$ measured vs $0.83222$ predicted at $n=10$ over 750 fine-timed kivs (runs above).
6. Downstream of a hop, gate-100$\to$106 transit is shortened by $0.057$ beats per hop, concentrated in gate-103$\to$106 ($-0.072$ per carrying kiv) with no effect in gate-100$\to$103 (run_cc3ff4241779; run_a360ed68ad84).
7. Prediction: per-cell gates at 101–106 in hop repeats will show the $-0.07$ concentrated in cells 104–106 (about $-0.02$ each, as for $n=0\to1$), and a gauge at station 104 at the time the kiv is in cell 103 will show a transient $+1$ if the unit is released ahead in the second half of the carry; absence of both will kill that reading and leave Claim 6 as a pure destination-cell effect.
8. Prediction: a hop whose 5.5-beat path crosses a sarn step will drop into the cell occupied at exit$+5.5$ beats on the stepped profile, including steps up as well as down, with no extra dependence on the destination cell's $n$ beyond the kiv's trajectory.

## Run ids relied on

run_59c48958e494, run_a233be805484, run_1741a234b4ae, run_d9cd36e07dde, run_3c550b0b5371, run_cc3ff4241779, run_a360ed68ad84, run_2552dadfd210, run_a560463ffffe, run_4ce9ca432dc0, run_45e1fb018a4c, run_ed4575a1b4cb, run_324ed6b6f421, run_6bc2b57b5ef1.
