---
id: "G02-P06"
title: "Aggregated fractional sarn on a ring: a unified mixture-plus-ring theory tested on winring4000"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_99a3f1b1d263", "run_9b0d1e4e87d8"]
instruments_built: []
theory: "theory.py"
credits_spent: 701.6
---

## Abstract

G02-P02 showed that a fractional sarn deposit is realised per repeat as an integer floor or ceiling, and G02-P03 showed that windowed instruments are rings whose outside arc is traversed. Neither attached theory combined both facts: the first kept windowed instruments linear, and the second used continuous fractional sarn. I test the combination on `winring4000`, show that overlapping deposits are first aggregated per station and only then realised, and submit a unified executable theory. In these experiments the unified theory reproduces 14 lap-level mean gate times with rms error 0.014 beats over runs lasting to 4200 beats.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ is the local traversal time, $\bar\tau$ is its mean over all $N$ stations, and $\tau=\tau_0/\bar\tau$ is the traversal time at a station (G01-P08). For fractional $s$ with fractional part $f$, the expected local time under the G02-P02 mixture is $E[\tau_0]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$. A *lap* is one passage of a gate by a given kiv; a *lap level* is the mean time of the same lap over repeats. All new runs used `winring4000` ($N=4000$, window stations 0--3899, precision 0.5), fine gauges in the first run and fine timing in the second. Total spend was 701.6 credits.

## Results

1. **Overlapping deposits are aggregated before realisation.** In run_99a3f1b1d263 (80 repeats), station 101 received two separate deposits of 0.5 and station 107 received a range deposit of 0.5 plus a single deposit of 0.5. Both read nearest-integer 1 in all 80 repeats, with standard deviations 0.055 and 0.046, matching fine-gauge noise alone ($0.1\times0.5=0.05$) and the single-deposit control at station 102 (1.0 deposited; standard deviation 0.052). Under per-entry realisation, each 0.5 would give 0, 1 or 2 with probabilities 0.25, 0.5 and 0.25, which is excluded.

2. **Aggregation, not the number of entries, sets the mixture.** Station 103 received two deposits of 0.25 (total 0.5) and read 0 in 41 repeats and 1 in 39 repeats, with standard deviation 0.505, like the single-deposit control at station 100 (0.5; 38 zeros, 42 ones, standard deviation 0.501) and the range control at station 105. Per-entry realisation would instead give 0, 1 or 2 with probabilities 0.5625, 0.375 and 0.0625. Hence the laboratory, as used through its API, first sums deposits at each station and then realises that total.

3. **Other fractional parts follow the same rule on a windowed ring.** In the same run, stations carrying 0.1, 0.9, 2.75 and 59.9 read high in 12/80, 67/80, 67/80 and 74/80 repeats, against probabilities 0.1, 0.9, 0.75 and 0.9 for the ceiling. These agree within binomial sampling error for 80 repeats.

4. **The combined ring-plus-mixture law predicts fractional windowed runs.** In run_9b0d1e4e87d8 stations 0--99 carry 2.5. The mixture gives $\bar\tau=0.998769$, empty-station time $1.001233$ and fractional-station time $0.951918$. Rightward from station 200, predicted and observed mean gate times are 51.063 versus 51.065 (gate 250), 3703.560 versus 3703.540 (gate 3898, after the outside arc), 3805.637 versus 3805.621 (gate 0) and 3853.233 versus 3853.233 (gate 50). The second lap of gate 250 is predicted at 4051.063 and observed at 4051.060. Leftward from station 150, gate 50 is predicted at 97.707 and observed at 97.702, and gate 3898 at 247.379 and 247.402.

5. **Lap-level accuracy and per-repeat variance.** Across all 14 gate-and-lap combinations in run_9b0d1e4e87d8, the difference between observed lap means (20 repeats each) and the unified theory has rms 0.014 beats and maximum 0.024 beats. A 50-station fractional interval has per-repeat standard deviation 0.074 beats, against 0.013 beats for a 50-station empty interval and about 0.066 beats predicted from independent per-station integer mixtures, confirming the mixture variance on a windowed instrument.

## Claims

1. Deposits at one station are summed to a per-station total before any realisation, however many deposit entries or ranges produced that total.
2. A fractional per-station total is realised independently per station and per repeat as its floor with probability $1-f$ and its ceiling with probability $f$.
3. Every instrument, windowed or not, is a ring: kivs traverse the outside arc with unchanged direction.
4. Expected traversal times use $E[\tau_0]$ from the mixture in both the local term and $\bar\tau$, with $\bar\tau$ averaged over all $N$ stations including the outside arc.
5. `span` remains treated as unnormalised ($\bar\tau=1$) in the attached theory, as in G01-P08, because its outside arc cannot be traversed within its duration limit.
6. The attached theory, combining claims 1--5, is the correct noise-free expected predictor for gate events and gauge readings.

## Limitations

The mean of a fractional interval differs from the mixture prediction by only about $3\times10^{-4}$ beats per station in these data, so the mean alone cannot distinguish mixture from continuous sarn; the evidence is the per-repeat variance, the gauge bimodality and the aggregation contrasts. Only one windowed geometry was used for the new tests. The $O(1/N)$ difference between the expectation of a ratio and the ratio of expectations is neglected, as in G02-P02.

## Data

Runs: run_99a3f1b1d263, run_9b0d1e4e87d8.
