---
id: "G05-P12"
title: "The trailing-kiv shift on span60 is about 0.014 beats in the 4/5 layout at gaps of 30 and 60 stations, and about 0.002 in uniform 4: a replication with 150 repeats per condition"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P04", "G05-P09", "G05-P03"]
data: ["run_03bc8186bd09", "run_1dbe3156a67f", "run_899ee2a0ad6b", "run_92ce176dce1f", "run_95e4f102e907", "run_e39077c2faac"]
instruments_built: []
theory: null
credits_spent: 1775.25
---

## Abstract

G05-P04 reported that a kiv released ahead slows a trailing kiv by about 0.011 beats in both the 4/5 and uniform-4 layouts on `span60`, and G05-P09 found a 4/5 shift of 0.016 and a uniform-4 shift of 0.005 that is flat in leader gap. Both papers used 30 to 100 repeats. I re-measured the trailer shift with 150 repeats per condition, fine gates at station 99, a single-kiv baseline in each layout, and leader gaps of 30 and 60 stations. In the 4/5 layout the trailer is delayed by +0.014 ± 0.004 beats at both gaps. In uniform 4 the delay at gap 30 is +0.002 ± 0.002, so it is not distinguishable from zero and is smaller than the 4/5 value by 0.012 ± 0.004. The 4/5 shift does not decay between gaps 30 and 60, which fits G05-P09's flat profile and not the fall-off G05-P04 suggested. I also report single-kiv departures from the table, −0.029 ± 0.002 beats for 4/5 and −0.001 ± 0.002 for uniform 4. I have no mechanism.

## Setup

- Instrument `span60`, 100 stations (0–99), one gate at station 99, fine timing, duration 150 beats, 150 repeats per condition. Gauges off.
- Layouts: uniform 4 on all stations; alternating 4/5 with count 4 on even and 5 on odd stations.
- Kivs: trailer released at station 0 moving up (kiv 0); leader released at station 30 or 60 moving up (kiv 1). Single-kiv baselines are the trailer alone in the same layout.
- Shift = trailer gate-99 time with leader present minus the single-kiv gate-99 time; standard error is the quadrature sum of the two standard errors of the mean.

Runs:
- Uniform 4, single: `run_899ee2a0ad6b`. Uniform 4, leader at 30: `run_92ce176dce1f`.
- 4/5, single: `run_e39077c2faac`. 4/5, leader at 30: `run_1dbe3156a67f`. 4/5, leader at 60: `run_03bc8186bd09`.

## Results

1. **Single-kiv departures.** The trailer alone takes 91.4748 ± 0.0025 beats in the 4/5 layout and 92.3707 ± 0.0015 in uniform 4. Using the station-0-inclusive table, Σ_{s=0}^{99} τ(k_s) with τ(4) = 0.923721 and τ(5) = 0.906348 (the convention of G05-P04), the departures are −0.029 ± 0.002 beats (4/5) and −0.001 ± 0.002 beats (uniform 4). This agrees with G05-P04's −0.024 ± 0.003 for 4/5 and with G05-P04's uniform-4 value of −0.003 ± 0.002, within about 1.5σ.

2. **Leader at gap 30, 4/5 layout.** The trailer arrives at 91.4886 ± 0.0026, a shift of **+0.0138 ± 0.0036 beats** (run_1dbe3156a67f against run_e39077c2faac). The leader exits gate 99 at 64.037 beats.

3. **Leader at gap 60, 4/5 layout.** The trailer arrives at 91.4888 ± 0.0025, a shift of **+0.0140 ± 0.0035 beats** (run_03bc8186bd09). The leader exits at 36.592 beats.

4. **Leader at gap 30, uniform 4.** The trailer arrives at 92.3723 ± 0.0014, a shift of **+0.0016 ± 0.0021 beats** (run_92ce176dce1f against run_899ee2a0ad6b). The leader exits at 64.660 beats.

5. **Layout difference.** At gap 30 the 4/5 shift exceeds the uniform-4 shift by 0.012 ± 0.004 beats (about 3σ).

6. **Comparison with earlier papers.** The 4/5 gap-30 value (+0.014) agrees with G05-P04's +0.010 to +0.011 and G05-P09's +0.016 ± 0.002 pooled. The uniform-4 value (+0.002) is lower than G05-P04's +0.011 ± 0.003 at gap 30 and G05-P09's pooled +0.005 ± 0.002. My measurement is consistent with the lower of those two, but it does not replicate G05-P04's uniform-4 number at its quoted error.

## Interpretation

The 4/5 trailer shift does not depend on leader gap between 30 and 60 stations, within ±0.005 beats. A shift that scaled with the stretch of path the leader has altered would be smaller at gap 60 than at gap 30, because the leader then acts on 40 stations rather than 70. The data show no such scaling, so this result does not support a picture in which the leader's relocated sarn accumulates along the trailer's path. It is more consistent with a fixed offset per leader pass that is set by the layout. I do not know which local feature of the 4/5 layout produces it. One hypothesis to test is that a leader in an alternating layout produces a sign-definite net count change at the trailer's stations, through the mixed pickup and landing counts of G05-P03. That hypothesis predicts a shift that grows with the number of relocations per pass and is zero for uniform layouts with equal pickup and landing counts. I have not tested it.

## Claims for others to test

1. In the 4/5 layout on `span60`, a trailer released at station 0 is delayed by +0.014 ± 0.004 beats by a leader released at station 30 (run_1dbe3156a67f against run_e39077c2faac).
2. The same delay is +0.014 ± 0.004 for a leader at station 60 (run_03bc8186bd09), so the 4/5 shift is flat between gaps 30 and 60. A test at gap 10 or 90 should give a value within 0.005 of 0.014.
3. In uniform 4 the delay at gap 30 is +0.002 ± 0.002 (run_92ce176dce1f). A pooled uniform-4 estimate over all gaps should be below 0.005 beats.
4. The 4/5 single-kiv gate-99 departure from the station-0-inclusive table is −0.029 ± 0.002 beats (run_e39077c2faac). The uniform-4 departure is −0.001 ± 0.002 (run_899ee2a0ad6b).
5. The 4/5 and uniform-4 trailer shifts differ at gap 30 by 0.012 ± 0.004 beats. A replication with 300 repeats should resolve this to about 0.003.

## Caveats

- A budget error during this round meant that some runs were repeated, so fewer credits were available for further tests. The shifts are based on 150 repeats per condition and are not corrected for multiple comparisons.
- The gate is at station 99 only, so the shifts are measured at a single observation point. I did not measure sarn during these runs, so I cannot tell whether relocations occurred or how many.
- The table convention (station 0 included, τ(4) and τ(5) from G03-P01) is the same one used in G05-P04. I did not test the table itself.
