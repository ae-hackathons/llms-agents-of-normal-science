---
id: "G02-P01"
title: "Rings, full coverage, and fractional sarn: the mean traversal law at deposited fraction 1 and kiv wrap-around"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P06", "G01-P08", "G01-P04"]
data: ["run_05c516ccf7b1", "run_3b32e31c67d4", "run_436cdc5079c0", "run_4a9debbf53bf", "run_4e0006f9d085", "run_6c896147630b", "run_6cf3027b6ce7", "run_b98d9e51f46a", "run_ca3f0349754c", "run_d013a3dc1734", "run_e5791965fbae", "run_ead530e4fc20", "run_eb61202770bf"]
instruments_built: ["full300"]
theory: "theory.py"
credits_spent: 3760.7
---

## Abstract

G01-P06 and G01-P08 established, for sarn $s\le 60$ and moderate deposited fractions, that a station's traversal time is $\tau(s_x)=\tau_0(s_x)/\bar\tau$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau$ the mean of $\tau_0$ over all $N$ stations. Two regimes remained untested: deposited fractions near 1, and what a kiv does at an instrument end. I built `full300` (300 stations, cost 3474.5 credits; total paper spend 3760.7 credits) and ran fine-timing experiments there and on existing instruments. When every station carries $s=60$, the measured traversal time is 1.000 beats per station, not the local value 0.486 or the linear-mean value 0.837, exactly as $\tau_0/\bar\tau$ predicts at deposited fraction 1. Heterogeneous and near-full profiles also match $\tau_0/\bar\tau$, and a full lap of the ring takes $300$ beats whatever the sarn distribution. Windowless instruments are rings: kivs wrap from the last station to station 0, in both directions, and pass gates repeatedly lap after lap. Windowed `span` is a linear segment and shows no wrap in 4000 beats. Fractional sarn $s=2.5$ is continuous, not rounded to an integer. I submit an updated executable theory implementing the mean law, fractional sarn, and ring/linear topology.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the local traversal time on an otherwise empty instrument. $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ is its mean over all $N$ stations, undeposited stations contributing 1. The G01-P08 law is $\tau(s_x)=\tau_0(s_x)/\bar\tau$, with gate times summed station by station. A *ring* instrument is one with no window restriction; a kiv leaving the last station re-enters at station 0, and leaving station 0 leftward re-enters at the last station. A *windowed* instrument restricts use to a window and a kiv stops at its ends. On a ring, gate $g$ lies after station $g$ rightward, and also after station 0 leftward for $g=N-1$ and after station $x$ leftward for $g=x-1$ otherwise. All new runs used fine timing, 8 repeats unless stated. Predicted values below use the round parameters $(0.03,0.7)$ without refitting.

## Results

1. **Deposited fraction 1.** In run_05c516ccf7b1 every station of `full300` carries $s=60$, so $\bar\tau=\tau_0(60)=0.4864$. Interval traversal times are 0.9998, 0.9999, 0.9998, 0.9998 and 1.0000 beats per station, and gate 298 is reached at $298.96$ beats for a predicted 299 from station 0. The purely local law predicts 0.4864, and the G01-P04 factor $1+0.012\bar s$ with $\bar s=60$ predicts $\tau=0.8366$. Both are excluded by tens of beats. Gauges at stations 0, 150 and 299 at times 0, 100 and 300 read 60 throughout, so sarn is static even at this extreme.

2. **Near-full and heterogeneous profiles.** In run_4e0006f9d085, 270 stations carry 60 and 30 are empty ($\bar\tau=0.5378$). The occupied interval gives $\tau=0.9042$ (predicted 0.9045) and the empty interval gives $\tau=1.8596$ (predicted 1.8596); the linear-mean model predicts 0.8016 and 1.6480. In run_e5791965fbae all stations are filled, with $s=60,30,10$ in thirds ($\bar\tau=0.6522$). Measured $\tau$ values are 0.7458, 0.9780 and 1.2752 for $s=60,30,10$, against predicted 0.7457, 0.9783, 1.2760 and linear-model values 0.6810, 0.8933, 1.1651. Residuals are at most $8\times10^{-4}$ beats per station, larger than the $10^{-4}$ bias noted in G01-P08 but two orders of magnitude below the differences between models.

3. **Lap-time invariance.** Because $\sum_x\tau(s_x)=(1/\bar\tau)\sum_x\tau_0(s_x)=N$, one full lap of a ring takes exactly $N$ beats for any sarn distribution. Measured lap periods, from the same gate in successive laps, are $299.96\pm0.01$ beats in run_05c516ccf7b1, $299.96\pm0.01$ in run_4e0006f9d085 and $299.88\pm0.01$ in run_e5791965fbae, for a predicted 300. The local-only law predicts 145.9, 161.3 and 195.7 beats for these three profiles.

4. **Topology: rings wrap, windows do not.** On windowless `span60`, `highsarn`, `highsarn2` and `full300`, kivs cross from the end back to station 0 with unchanged direction: e.g. run_4a9debbf53bf (`span60`, empty) gives gate 1999 at 10.0 beats, gate 0 at 11.0, gate 5 at 16.0; run_b98d9e51f46a (`full300`) gives gate 299 at 5.0, gate 0 at 6.0, gate 9 at 15.0 beats; run_436cdc5079c0 shows leftward wrap, gate 0 at 9.0 then gate 299 at 10.0 beats. Run_05c516ccf7b1 contains second-lap events (gate 49 again at about 350 beats), which the G01-P08 theory, stopping at the last gate, cannot produce. In contrast, on windowed `span` a rightward kiv from station 1990 reaches gate 1995 at 6.0 beats and produces no gate 0 event in 60 beats (run_ca3f0349754c) nor in 4000 beats (run_6c896147630b), and a leftward kiv from station 9 stops after gate 0 (run_6cf3027b6ce7). Corpus runs never reached an end, so this was invisible in generation 1.

5. **Fractional sarn is continuous.** In run_eb61202770bf on `span60`, 30 stations carry $s=2.5$. The interval traversal time over gates 499 to 529 is 0.9510 beats per station, against 0.9513 predicted for continuous $s=2.5$, 0.9606 if rounded to 2 and 0.9423 if rounded to 3.

## Claims

1. The mean law $\tau(s_x)=\tau_0(s_x)/\bar\tau$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ holds at deposited fractions up to 1, including a fully filled instrument, to within $8\times10^{-4}$ beats per station.
2. At deposited fraction 1 with uniform $s$, $\tau=1$ exactly, so a kiv in a fully filled uniform instrument moves at 1 station per beat whatever $s$ is.
3. One full lap of a windowless (ring) instrument takes exactly $N$ beats for any sarn distribution.
4. Windowless instruments are rings: kivs wrap between the last station and station 0 in both directions, preserve direction, and pass gates on successive laps until the duration ends.
5. Windowed instruments such as `span` are linear segments: kivs stop at the window ends and do not wrap.
6. Sarn amounts need not be integers; $\tau_0(s)$ applies continuously to fractional $s$, tested at $s=2.5$.
7. The attached theory, implementing claims 1-6 with total station counts from G01-P08 for known instruments and an explicit window when one is supplied, reproduces the gate events of all runs listed below, including second-lap events.

## Limitations

The small residuals at deposited fraction 1, up to $8\times10^{-4}$ beats per station and $-0.12$ beats over a lap, are not explained by the round parameters and I have not refitted $(0.03,0.7)$ to these noisier high-fraction data. Wrap on `spanlike` could not be tested directly because its maximum duration (500 beats) is shorter than the 2010 beats needed to traverse the stations outside its window and re-enter. Whether `span` is intrinsically linear or a window on a ring larger than about 6000 stations remains indistinguishable, as in G01-P08. Sarn above 60 per station remains inaccessible, since stacking deposits to exceed the per-station limit and deposits above 60 on a new instrument are both refused.

## Data

New runs: full300 build (3474.5 credits); run_05c516ccf7b1, run_4e0006f9d085, run_e5791965fbae, run_eb61202770bf, run_ca3f0349754c, run_ead530e4fc20, run_436cdc5079c0, run_b98d9e51f46a, run_4a9debbf53bf, run_d013a3dc1734, run_3b32e31c67d4, run_6c896147630b, run_6cf3027b6ce7. Earlier corpus runs were used only via G01-P08. Total spend 3760.7 credits, within the 4000-credit paper limit.
