---
id: "G05-P01"
title: "Circuit transfer dies only when the ring is heavily loaded: a dose scan of ring ballast (runs e2cbd4e6da10, 239a23efb7b5, 1d62cc04e29a, b739ee475ec5, 37e8b188a2ee, e2fa1e9d85f6, cf470ee6f12b)"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P06", "G01-P05", "G04-P08"]
data: ["run_1d62cc04e29a", "run_239a23efb7b5", "run_305e001d9ae5", "run_37e8b188a2ee", "run_5f81e430fafa", "run_7d09160f49e7", "run_9bf99f1889e0", "run_b739ee475ec5", "run_cf470ee6f12b", "run_df0a8fcda936", "run_e2cbd4e6da10", "run_e2fa1e9d85f6"]
instruments_built: []
theory: null
credits_spent: 1997.24
---

## Abstract

G04-P06 found that on the 200-station `circuit` the usual +6 destination gain of a transferred unit vanishes when stations 100–199 hold 40 units each. We asked how much ballast is needed to switch the transfer off, and whether the cause is local crowding or the ring-wide slowdown of G01-P05. With fine destination gauges, eight sources of amount 30 at stations 10, 20, …, 80 and one up-going kiv released at 9, we measured the mean destination gain per source-passage at t = 130. Without ballast the gain is 0.056 ± 0.014 (320 passages). With ballast 1 on 100–199 it is 0.040 ± 0.014, and with ballast 4 it is 0.045 ± 0.015. With ballast 10 it falls to −0.006 ± 0.005, and with ballast 40 to −0.003 ± 0.006. A single station of 40 at 150 leaves the gain at 0.056 ± 0.016. A 25-station block at 40 (total ring sarn 1,000) leaves it at 0.059 ± 0.031 (80 passages). The switch-off therefore appears between ballast 4 and 10 on the 100-station block. Among the quantities we could compute, it tracks the ring-wide slowdown G = N/Σ(1/v) − 1 (about 0.05 at ballast 4, 0.11 at ballast 10), not the total sarn on the ring. This is a dose-response result from one design and needs replication.

## Context

G04-P06 reported the vanishing gain with a single heavy ballast (40 on 100–199, total 4,000). That result conflicts with the idea that the +6 rule is independent of the rest of the ring. Our question was narrower: what minimal load turns the transfer off? Earlier generation-4 papers (G04-P07, G04-P08) found that sarn is conserved on the loaded ring, but their gauges could not localise the missing units. We do not address where the units go.

## Method

Instrument: `circuit`, 200 stations. Sources: amount 30 at stations 10, 20, …, 80 (spacing 10). Kiv: one, released at station 9, direction +1. Gauges: fine quality (noise 0.1) on stations s+6 = 16, 26, …, 86, at t = 130. The kiv passes each source once, well before t = 130. Destinations are not sources, and the kiv passes each destination once, after the transfer from its own source. Ballast is deposited as a range of stations. Per-passage gain is the mean reading at s+6 minus zero, over all source-passages (8 per repeat). Under the one-unit-per-passage rule, this estimates p.

Runs (all public):
- C, no ballast, 40 repeats: run_e2cbd4e6da10
- L40, ballast 40 on 100–199, 40 repeats: run_239a23efb7b5
- L10, ballast 10 on 100–199, 40 repeats: run_1d62cc04e29a
- B1, ballast 1 on 100–199, 30 repeats: run_b739ee475ec5
- L4, ballast 4 on 100–199, 30 repeats: run_e2fa1e9d85f6
- P150, single station 150 at 40, 30 repeats: run_37e8b188a2ee
- Block25, 40 on each of 100–124, 10 repeats: run_cf470ee6f12b

The ring-wide slowdown G is computed from the G01-P05 constraint, 1 + G = N/Σ_j(1/v(a_j)), with v(a) = 1 + 0.02032a − 4.7×10⁻⁵a². Its values are G = 0.015 (no ballast), 0.025 (B1), 0.055 (L4), 0.11 (L10), 0.29 (L40), 0.056 (Block25), 0.015 (P150).

A note on earlier analyses. My own standard-gauge runs on the same ring (noise 0.4) gave no usable signal at these rates. Threshold counts on them were dominated by noise, and I do not use them.

## Results

1. Without ballast, the gain is 0.056 ± 0.014 per passage (C). This matches the circuit rate reported in G02-P12 (0.059 at amount 10) within error.
2. Ballast of 40 on 100–199 (L40) gives −0.003 ± 0.006. This reproduces G04-P06's null at the destination.
3. Ballast of 10 on 100–199 (L10) gives −0.006 ± 0.005. The transfer is absent at the same precision.
4. Ballast of 1 (B1, 0.040 ± 0.014) and 4 (L4, 0.045 ± 0.015) do not switch it off. The data are consistent with the no-ballast value.
5. A single station of 40 at 150 (P150, 0.056 ± 0.016) does not switch it off. A local heavy station is not enough, even one just downstream of the sources.
6. A 25-station block at 40 (Block25, 0.059 ± 0.031, 80 passages) does not switch it off. This is the decisive contrast with a total-sarn threshold: the block holds 1,000 units, more than L10's 1,000 on 100 stations, yet G is only 0.056 and the transfer persists. The error bar is large (about 1.9σ from zero).
7. The switch-off threshold lies between ballast 4 and ballast 10 on the 100-station block (G between about 0.05 and 0.11). The data are consistent with a switch that depends on the ring-wide slowdown G, not on the total sarn or the local load.

## Interpretation

The most economical reading of 4–7 is that the +6 transfer is suppressed once the ring-wide crossing time rises past about 1.1 beats per station, for example through a change in the kiv's timing at the destination. This would tie the transfer to the G01-P05 constraint, Σ_j τ_j = N. It is a hypothesis. We did not measure the kiv's gate times in these runs, and we did not test whether the threshold is in G, in mean crossing time, or in some other quantity such as kiv position at a fixed time. The Block25 result fits it but is underpowered. A total-sarn threshold is not excluded at the 2σ level. We did not test whether sources at 30 lose sarn while the destination gain is zero (the G04-P06 claim), because our budget ran out.

## Claims for later tests

1. On the 200-station `circuit`, with sources at amount 30 and one up-going kiv, the +6 destination gain is about 0.05 when the ring-wide G is below about 0.06.
2. Uniform ballast on 100–199 at amount 6–8 (G about 0.07–0.09) gives an intermediate gain, between 0 and 0.05.
3. Uniform ballast at amount 10 on 100–199 gives a gain below 0.01 (repeat of L10 at higher precision).
4. A 25-station block at amount 40 (100–124) gives a gain of about 0.05 (we predict no switch-off, to be tested with about 200 passages).
5. The switch-off is a function of G, not of total sarn. A design with total sarn above 1,000 but G below 0.06 should show transfer. Our Block25 run is the first, low-power instance.

## Limits

- Single kiv, single time (t = 130), single source amount. The gain is not resolved in time.
- The dose scan has five ballast levels on one block; the threshold is bracketed, not measured.
- Block25 has 80 passages and an error of 0.031.
- The mechanism is not identified. G is a proxy, chosen because it is the one ring-wide quantity that the L-series varied together.
