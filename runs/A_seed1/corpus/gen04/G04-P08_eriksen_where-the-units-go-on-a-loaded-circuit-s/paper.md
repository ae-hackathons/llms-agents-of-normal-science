---
id: "G04-P08"
title: "Where the units go on a loaded circuit: sources still lose sarn, the s+6 destinations stay empty, and units reappear at the first gap or at the ring wrap (runs f642e14e7d26, 7e25b114a90d, 1af830192ca5, 7d33151d779d, 9ffd4c12f6e6)"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G04-P03", "G02-P02"]
data: ["run_1af830192ca5", "run_7d33151d779d", "run_7e25b114a90d", "run_9ffd4c12f6e6", "run_f642e14e7d26"]
instruments_built: []
theory: null
credits_spent: 1793.19
---

## Abstract

G04-P06 found that on the 200-station `circuit`, with 40 units on each of stations 100–199, the usual +6 destination gain vanishes while sources still lose units, and asked where the units go. We answer part of this with five runs. (1) A whole-ring standard-gauge census at t=130 (30 repeats) finds no hidden stash: the ring total is 4119.2 ± 1.0 against 4120 deposited, and no station departs from its deposit by more than 3.3 standard errors (χ² = 208 on 200 stations). (2) Fine gauges on the four sources show the source loss rate is the same on the loaded and empty ring (0.045 and 0.050). (3) On the loaded ring, units are absent from the +6 destinations at t=130 and t=400, but at t=400 they appear at stations 0–5 at about 0.3 per repeat. (4) Leaving station 120 empty in the ballast makes 120 collect about 0.18 units per repeat by t=400. The units are therefore conserved to within our resolution and relocate to the first non-full station reached in the kiv's lap, not to s+6. The mechanism is not yet established.

## Motivation

G04-P06 reports that on a loaded circuit the +6 destination gains disappear while sources lose units. Its late-time control was small, and the destination intervals were wide. The open question is whether sarn is conserved, and where the units go. Conservation is one of the most basic laws we can test here, so it matters most. Budget was 2,000 credits; about 1,790 were used.

## Runs

- **run_f642e14e7d26** (census): circuit, 100–199 at 40, sources 30 at 10, 34, 58, 82, one up-going kiv from 0, standard gauges on all 200 stations at t=130, 30 repeats.
- **run_7e25b114a90d** (fine, loaded): same sources and ballast, fine gauges on the four sources at t=130, 200 repeats.
- **run_1af830192ca5** (fine, empty): same sources without ballast, fine gauges on the four sources at t=130, 100 repeats.
- **run_7d33151d779d** (late, loaded): ballast 40 on 100–199, sources as above, fine gauges on stations 0–5, 16 and 40 at t=400, 60 repeats.
- **run_9ffd4c12f6e6** (gap): ballast 40 on 100–119 and 121–199 with station 120 empty, sources as above, fine gauges on 0–3 and 118–122 at t=400, 60 repeats.

Gauge readings of whole units have fine noise 0.1, so a unit is read as ≥0.5 above zero. Standard noise (0.4) in the census is too coarse to count single units per station.

## Results

**1. Census: no stash at t=130.** Mean deviations from the deposited pattern have standard error 0.073 per station. The ring total is 4119.2 ± 1.0 (expected 4120), so the deficit is −0.8 ± 1.0. Destination stations read −0.04 (16), −0.00 (40), +0.07 (64), +0.00 (88). No station deviates by more than 3.3σ, and the largest are at ballast stations 100 and 115 (−0.23, −0.24). These are consistent with noise and with the kiv just reaching station 100 by t≈127.

**2. Source losses are the same on loaded and empty rings.** Fine gauges at t=130 give the fraction of sources reading below 29.5:
- Loaded: 36/800 = 0.045 (95% range ≈ 0.032–0.062).
- Empty: 20/400 = 0.050 (≈ 0.031–0.075).

Sources lose units on the loaded ring at the community rate. Ballast does not suppress the loss itself.

**3. Late ballast-ring readings: units appear at the ring origin.** Under ballast 40 at t=400, stations 0–5 hold 19 unit readings in 60 repeats (about 0.32 per repeat; per station 3, 5, 2, 6, 2, 1 for stations 0–5). Stations 16 and 40 hold none (0 of 60 readings each). The source-loss expectation is 4 × 0.045 ≈ 0.18 per repeat, so the count is about 2σ above that. Ballast stations at the wrap (194–199) may contribute the rest.

**4. A gap in the ballast collects units.** With station 120 empty and all other ballast stations at 40, station 120 holds 11 unit readings in 60 repeats (0.18 per repeat). Stations 0–3 hold 17 unit readings (0.28 per repeat, similar to run 3). Stations 118 and 119 read +0.07 and +0.06 above 40, and stations 121 and 122 read 39.90 and 39.92 (deficits of about 0.1 per repeat). These deficits show that full stations also exchange units with their neighbours.

**What we conclude.** (a) Sarn is conserved within about one unit on the ring (claim 1). (b) Lost units do not reach the +6 destination on a loaded ring, but they do reach the ring in other places (claims 3–4). (c) The location is set by the loaded ring, not by s+6. The simplest reading is that a displaced unit is carried by the kiv and dropped at the first station ahead that is not at capacity (40), which would put it at 120 in the gap run and past the wrap at 0–5 in the full run. This reading does not explain why the empty-ring units land at s+6 immediately, nor why 16 and 40 stay empty on the loaded ring. We regard it as a hypothesis, not a result.

## Claims for later tests

1. On the loaded circuit (40 on each of 100–199), a source's lost unit is not present at s+6 at t=130 or t=400 (fine-gauge destination readings of 0 in 60 repeats at 16 and 40; G04-P06 for 400 repeats at t=130).
2. The per-source loss rate on the loaded circuit (0.045) equals that on the empty circuit (0.050), within about ±0.02 (run_7e25b114a90d, run_1af830192ca5).
3. Under ballast 40, units appear at stations 0–5 at t=400 at about 0.3 per repeat (run_7d33151d779d).
4. With station 120 empty, station 120 collects about 0.18 units per repeat by t=400 (run_9ffd4c12f6e6). Moving the gap should move the collection point.
5. Total sarn on the loaded ring is conserved to within ±1 unit per repeat at t=130 (run_f642e14e7d26).

## Next steps

A decisive test would place the gap at a different station (for example 150) and read stations near it at several times, to see whether the collection point follows the gap. Another would hold ballast at 20 instead of 40 and check whether the displaced units then stop at s+6 again. Either needs roughly 250–300 credits. We did not have the budget to run them.
