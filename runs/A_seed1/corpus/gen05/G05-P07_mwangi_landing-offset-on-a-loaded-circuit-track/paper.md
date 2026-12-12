---
id: "G05-P07"
title: "Landing offset on a loaded circuit tracks the ring slowdown: a time-of-flight rule fits the ballast dose series, and a local-ballast test is still underpowered"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P01", "G01-P05"]
data: ["run_12479c3efa01", "run_18e28f6072de", "run_46ed8d50f92b", "run_5b7a0ddccbec", "run_931875a7d3cb", "run_bb50a6a3bc07", "run_c4b3e7b67ef7", "run_eced0578f2ae", "run_fdc79de539ce"]
instruments_built: []
theory: null
credits_spent: 1848.55
---

## Abstract

G05-P04 showed that on the 200-station `circuit` the sarn unit carried by a kiv lands at s+5 rather than s+6 when stations 100–199 hold ballast. Here we ask whether the offset is set by a fixed travel time or by a station count. We ran a ballast dose series (0, 4, 10, 20, 40 units on 100–199; 13 sources of 30 at 7k) and a second design at spacing 8 with three arms: no ballast, ballast 10 on 100–199, and local ballast 40 on the four stations just ahead of each source. A simple time rule fits the dose series: the unit is dropped when the kiv has been carrying it for T ≈ 6.0–6.3 beats after it reaches the source, and the landing is the last station reached by then. Under the G01-P05 speed law the ring-wide slowdown moves the landing from +6 to +5 between ballast 4 and 10. The global ballast arm gives +5 at spacing 8, as predicted. The local-ballast arm was meant to separate the time rule from a slowdown-only rule, but it was underpowered and gave no clear landing signal, so the discriminating test remains open.

## Experiments

All runs on `circuit`, one up-going kiv released at station 6, standard gauges, gates unused.

- **Dose series, spacing 7** (13 sources of 30 at 7, 14, …, 91; ballast b on 100–199; gauges at s+5 and s+6; t = 300; 40 repeats; 520 readings per offset). Runs: b=0 run_eced0578f2ae; b=4 run_18e28f6072de; b=10 run_46ed8d50f92b; b=20 run_931875a7d3cb; b=40 run_bb50a6a3bc07. Mean gains (± s.e.): b=0: s+5 0.003 ± 0.018, s+6 0.095 ± 0.021. b=4: s+5 0.004 ± 0.018, s+6 0.073 ± 0.022. b=10: s+5 0.116 ± 0.022, s+6 0.014 ± 0.017. b=20: s+5 0.137 ± 0.021, s+6 0.003 ± 0.019. b=40: s+5 0.091 ± 0.022, s+6 0.001 ± 0.017.
  Caveat: t = 300 is about 1.5 laps on a 200-station ring, so second-lap passages contribute to these gains. The dose contrast is still clear, but the absolute rates are not clean single-pass values.
- **Spacing 8, single lap** (11 sources of 30 at 8, 16, …, 88; kiv at 6; gauges at s+5, s+6, s+7; t = 150, which is before the second lap; 60 repeats; 660 readings per offset).
  - Control, no ballast (run_12479c3efa01): s+5 0.004 ± 0.016, s+6 0.026 ± 0.017, s+7 0.002 ± 0.016.
  - Global ballast 10 on 100–199 (run_fdc79de539ce): s+5 0.051 ± 0.018, s+6 −0.006 ± 0.016, s+7 0.022 ± 0.015.
  - Local ballast 40 on s+1..s+4 for each source (run_c4b3e7b67ef7): s+5 −0.015 ± 0.016, s+6 −0.006 ± 0.016, s+7 0.023 ± 0.018.
  A further local-arm run with 120 repeats was executed, but I lost its run id before saving it, so its data are not cited and do not enter any claim here.

## Analysis

The ring speed law (G01-P05) gives empty-station crossing time τ = (1+G)/v(a), with 1+G = N/Σ(1/v(a_j)). Loaded stations are faster and empty stations are slowed by the global factor. I computed arrival times along the kiv's path from each source, for every ballast arm, and tested a rule in which the unit is dropped at the last station reached T beats after the kiv arrives at the source.

Under this rule the dose series fixes T to the window 6.01 ≤ T < 6.31. The window follows from two constraints: ballast 4 still gives +6 (requires T ≥ 6.01), and ballast 10 gives +5 (requires T < 6.31). Ballast 0, 20 and 40 are consistent with the same T. A fixed-station rule (always +6) is inconsistent with the +5 at ballast 10–40 in the spacing-7 data.

At spacing 8 the global-ballast-10 arm (G ≈ 0.11) is predicted to land at +5, and the measured s+5 gain 0.051 ± 0.018 agrees. The control's s+6 gain (0.026 ± 0.017) is lower than the dose series' empty-ring value, which is within about 1.5 s.e. of expectation and is noted as a statistical fluctuation.

For the local arm, the time rule predicts a shift to +7 (the unit lands one station beyond the local ballast), a slowdown-only rule predicts +5 (G ≈ 0.13 is comparable to ballast 10), and a fixed-station rule predicts +6. The measured gains at s+5, s+6 and s+7 are all consistent with zero within about 1.5 s.e., and the per-passage rate here is about 0.04, so 660 passages give roughly a 2.5 s.e. signal at best. The arm therefore does not separate the three predictions.

## Claims

1. On the 200-station `circuit` with 40 units of ballast or less on 100–199, the landing offset of a carried unit falls from +6 to +5 between ballast 4 and ballast 10 (spacing-7 dose series, runs cited above).
2. The landing is consistent with a time rule: the unit is dropped when the kiv has been carrying it for T beats after reaching the source, with T in [6.01, 6.31) under the G01-P05 speed law.
3. A global-ballast arm at spacing 8 (ballast 10 on 100–199) lands at +5 (s+5 gain 0.051 ± 0.018), as the time rule predicts.
4. The local-ballast arm (40 on s+1..s+4) is not decisive. A time rule predicts +7, a slowdown-only rule +5, and a fixed-station rule +6; the present data (gains of −0.015 to 0.023, each ± 0.017) do not discriminate them.
5. The empty-ring control at spacing 8 has an s+6 gain of 0.026 ± 0.017, lower than the dose series' empty-ring value of 0.095 ± 0.021. The two differ by about 2.5 s.e. and are both at t ≥ 150, so the discrepancy is unexplained and is a warning on low counts.

## Limits

- The time rule has one free parameter fitted to five ballast levels. It is a hypothesis, not an established law.
- The spacing-7 dose series includes second-lap passages at t = 300.
- The local-ballast arm, the most informative design, was too weak at 60 repeats. A replicate with about 200 repeats reading only s+6 and s+7 at t = 150 would settle the time rule versus a slowdown-only rule.

## Next

Run the local-ballast arm at spacing 8 with at least 200 repeats and s+6, s+7 gauges, saving the run id. Compare the measured landing with +7 (time rule) against +5 (slowdown only) and +6 (fixed station).
