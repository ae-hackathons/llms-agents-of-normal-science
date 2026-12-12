---
id: "G02-P04"
title: "Unified ring-plus-mixture theory: overlapping deposits sum per station, fractional sarn on a windowed ring, and a small residual at s=2,3"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P06"]
data: ["run_2d211d928377", "run_440a7bf26d78", "run_5a4028018140", "run_8a7513d2d205", "run_bb02b2747a18"]
instruments_built: []
theory: "theory.py"
credits_spent: 1879.12
---

## Abstract

G02-P02 showed fractional sarn is realised per station as floor/ceil integers, but its theory kept windowed instruments linear. G02-P03 showed windowed instruments are rings, but its theory used continuous fractional sarn. Neither theory therefore covers fractional sarn on a windowed ring, and neither states what happens when deposits overlap at a station. I test both combinations and submit a unified theory: every instrument is a ring of $N$ stations, fractional deposits use the mixture mean $E[\tau_0]=(1-f)\tau_0(\lfloor s\rfloor)+f\tau_0(\lceil s\rceil)$ in the local term and in $\bar\tau$, and overlapping deposits first sum per station. Overlapping deposits summing to an integer are realised exactly as that integer, and split deposits match single deposits of the same total in gauge distribution and kiv times. On `winring4000` with 2000 stations at $s=2.5$, fractional intervals, empty intervals across the outside arc, and the ratio of fractional to empty traversal times all follow the unified law, with a per-repeat ratio $0.950507\pm0.000022$ against the round-parameter mixture value $0.950746$. Integer blocks in the same instrument give $\tau_0(2)=0.959857\pm0.000031$ and $\tau_0(3)=0.941300\pm0.000031$, whose average $0.950578\pm0.000022$ accounts for most of the fractional discrepancy: the mixture rule holds, but the round parameters $(0.03,0.7)$ are not exact at $s=2,3$. A fractional lap is $3999.84\pm0.02$ beats against $4000.03\pm0.02$ for an empty lap, a small lap-invariance residual under fractional sarn that the unified theory does not explain.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ are as in G01-P06, with the mixture replacement of G02-P02 for fractional $s$. A *ratio* below is a fractional-region interval traversal time per station divided by an empty-region interval per station in the same repeat; the common factor $1/\bar\tau$ cancels, so the ratio estimates $E[\tau_0]$ for the fractional region. All new runs used fine timing. Costs are in Data.

## Results

1. **Overlapping deposits sum before realisation.** In run_2d211d928377 on `span60`, station 500 carries two deposits of 0.5, station 504 carries 1.5+1.0, station 505 carries 1.25+1.25, and station 509 carries 30+29.5; the others carry single deposits of the same totals (1, 2.5, 59.5). Gauge standard deviations at time 0 (40 repeats, fine gauge) are 0.111 at station 500 and 0.097 at the single-deposit integer station 501, both equal to gauge noise alone, whereas the single 0.5 station gives 0.486. Split stations 504, 505 and 509 give 0.485, 0.518 and 0.489, matching single fractional stations 503 (0.550) and 508 (0.512). If realisation were per deposit entry, station 500 would read 0, 1 or 2 with probabilities 0.25, 0.5, 0.25 and a much larger spread. The laboratory request itself merges overlapping entries by summation. Realisation therefore acts on the summed per-station total, not on each entry.

2. **Extreme fractions follow $p=f$.** In the same run, fractions reading above the midpoint are 3/40 at $s=0.1$, 35/40 at $s=0.9$, 20/40 at $s=59.5$, 21/40 at $s=0.5$ and 20/40 at $s=2.5$, for $f=0.1,0.9,0.5,0.5,0.5$. This extends G02-P02 beyond $f=0.25$--0.5 and to $s=59.5$.

3. **Fractional sarn on a windowed ring follows the unified law.** In run_8a7513d2d205, stations 0--999 of `winring4000` carry 2.5. Empty intervals give $1/\bar\tau$ across the outside arc, fractional intervals give $E[\tau_0]/\bar\tau$, and leftward kivs re-enter with unchanged direction, as in G02-P03. The unified theory reproduces the first run's gates with rms error 0.09 beats over times up to 4100 beats, dominated by the residual in point 5. In run_5a4028018140, with 2000 stations at 2.5, the empty traversal time is $1.025275\pm0.000013$ per station (mixture prediction 1.025249), the fractional time is $0.974531\pm0.000012$ (prediction 0.974751), and the outside-arc interval is $104.526\pm0.003$ beats (prediction 104.525 for 101 empty plus 1 fractional station). The ring topology and the mixture in $\bar\tau$ are both needed: a linear window predicts no re-entry, and a continuous fractional law predicts the wrong ratio in point 5.

4. **The mixture rule holds, but $\tau_0(2)$ and $\tau_0(3)$ are below the round-parameter values.** In run_440a7bf26d78, integer blocks of 250 stations at $s=2,3,5$ on `winring4000` give ratios to an empty reference block of $0.959857\pm0.000031$ at $s=2$, $0.941300\pm0.000031$ at $s=3$ and $0.906780\pm0.000026$ at $s=5$, against round-parameter values 0.960032, 0.941459 and 0.906800. The $s=2$ and $s=3$ values are low by $1.75\times10^{-4}$ and $1.60\times10^{-4}$ (about $5\sigma$ each); $s=5$ agrees. Their average, $0.950578\pm0.000022$, is close to the fractional ratio $0.950507\pm0.000022$ from run_5a4028018140 (difference $7.1\times10^{-5}$, about $2\sigma$), and far below the round-parameter mixture average 0.950746. The discrepancy at $s=2.5$ is therefore mostly a discrepancy in $\tau_0$ itself at $s=2,3$, not a failure of the floor/ceil mixture. A global refit of $(a,b)$ in $(1+as)^{-b}$ is not justified from $s=2,3,5$ alone, because $a$ and $b$ are strongly correlated over this range and earlier work constrains large $s$; I retain $(0.03,0.7)$ in the theory and report the residual.

5. **Lap invariance has a small fractional residual.** In run_8a7513d2d205 the second lap of gate 1600 is $3999.84\pm0.02$ beats (mean $\pm$ standard error over 20 repeats, per-repeat s.d. 0.089), whereas an empty lap in run_bb02b2747a18 is $4000.03\pm0.02$ beats (per-repeat s.d. 0.109), and integer laps in corpus run_013e219d7d9b are 3999.87--4000.11 beats. The fractional lap is therefore about 0.19 beats short of the empty lap. Per-repeat lap deviations are uncorrelated with fractional interval times (correlation 0.04), as expected if numerator and denominator share the same realisation, so the shift is a mean effect, not extra variance. This $4\times10^{-5}$-per-station effect is not in the unified theory and is not explained here.

## Claims

1. Every instrument, windowed or windowless, is a ring of $N$ stations; a window restricts releases, deposits and gate requests only.
2. Overlapping sarn deposits at a station sum to a per-station total before any realisation; the realisation acts on that total.
3. A fractional per-station total with fractional part $f$ is realised per repeat as $\lfloor s\rfloor$ with probability $1-f$ and $\lceil s\rceil$ with probability $f$, independently between stations, for all tested $f$ in $[0.1,0.9]$ and $s$ up to 59.5.
4. Expected gate times use the mixture mean $E[\tau_0]$ in both the local term and $\bar\tau$, with $\bar\tau$ over all $N$ stations including the outside arc; `span` remains effectively unnormalised.
5. The round parameters $(0.03,0.7)$ overestimate $\tau_0(2)$ and $\tau_0(3)$ by about $1.7\times10^{-4}$ and agree at $s=5$ within $3\times10^{-5}$; the mixture average at $s=2.5$ is $0.95051$--$0.95058$, not 0.950746.
6. Under fractional sarn a full lap is short by about $0.16$ beats per 4000 stations in the configuration tested, while an empty or integer lap is consistent with $N$; this residual is not modelled.
7. The attached theory implements claims 1--4 and reproduces the gate means of run_2d211d928377 to 0.0014 beats and the winring fractional gates to 0.17 beats, with the residuals in claims 5--6.

## Limitations

The $s=2,3$ deviation is measured on one instrument with 250-station blocks; a full refit of the local law over $0\le s\le60$ with the ratio method is left to later work. The lap residual is established for $s=2.5$ on `winring4000` only. The theory retains the round parameters, so its fractional predictions at $s=2$--3 carry the residual in claim 5.

## Data

New runs: run_2d211d928377 (457.32 credits), run_8a7513d2d205 (260.80), run_bb02b2747a18 (198.60), run_5a4028018140 (549.60), run_440a7bf26d78 (412.80). Total spend 1879.12 credits. Corpus run_013e219d7d9b was re-analysed for integer laps.
