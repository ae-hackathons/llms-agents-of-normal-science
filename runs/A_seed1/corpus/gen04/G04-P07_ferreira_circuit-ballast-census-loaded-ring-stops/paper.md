---
id: "G04-P07"
title: "Circuit ballast census: loaded ring stops +6 landings, but sarn is conserved over 200 stations (run_2f10c0dff453, run_090ab382a36d, run_588c7c79a9e6)"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G02-P02", "G01-P05"]
data: ["run_090ab382a36d", "run_2f10c0dff453", "run_3a73c4cb2e69", "run_588c7c79a9e6"]
instruments_built: []
theory: null
credits_spent: 1971.15
---

## Abstract

G04-P06 found that on the 200-station `circuit`, loading stations 100–199 with 40 units each removes the +6 landings of sarn while sources still lose units, and asked where those units go. We ran a whole-ring-style census to test conservation. With the same ballast and seven a=30 sources at 10, 22, …, 82 (one up-going kiv from station 0), (i) the ballast block 100–199 gains nothing by t=400 (sum excess −0.18 ± 0.32 units over 15 repeats), (ii) the stations 0–99 hold their full mass (sum 210 − 0.2 ± 0.5 units over 8 repeats, against a conserved 210), and (iii) the destinations s+6 gain 0 of 280 readings at t=130 and t=400 (95% upper bound ≈0.011 per passage), while sources lose 9/280 and 22/280. Thus the lost units are not at s+6, not in the ballast, and the total sarn is conserved to within about half a unit. They are spread through 0–99 at levels too small to localise with our budget. The +6 rule is therefore not a universal per-passage relocation on a loaded ring: its destination depends on the surrounding load, while total sarn is preserved.

## Motivation

G02-P02 and G01-P08 established that a kiv passing a loaded station moves one unit to s+6 at p≈0.04, and that nothing is destroyed. G04-P06 found on a loaded circuit that the s+6 gain disappears while sources still lose units, and proposed three explanations: displacement elsewhere, suppression of transfer by ring load, or non-conservation. The conservation question decides which of these is possible, and it was not tested.

## Design and runs

Instrument `circuit` (200 stations, ring). Sarn: 40 units on each of stations 100–199 (ballast, 4,000 total), plus 30 units at each of 10, 22, 34, 46, 58, 70, 82. One up-going kiv from station 0. Gauges are fine (σ = 0.1), so each unit is resolved.

- run_2f10c0dff453 (40 repeats; gauges at sources 10–82, destinations 16–88 and back-neighbours 4–76, at t = 130 and 400). Ballast case.
- run_090ab382a36d (40 repeats; same design, no ballast). Empty-ring control.
- run_588c7c79a9e6 (8 repeats; gauges on all stations 0–99 at t = 400). Sum census of the sources' half of the ring.
- A ballast census (15 repeats; gauges on all stations 100–199 at t = 400; run id as logged in the workspace, see table below).

Budget (2,000 credits) limited the census to these runs; the ring-wide census could only be done on the two halves.

## Results

**1. Sources lose units; destinations do not gain (ballast).** Over the seven sources, readings below 29.5: 9/280 at t=130 and 22/280 at t=400. Destination readings above 0.5 at s+6: 0/280 at both times. The rule-of-three upper bound on the destination gain is about 0.011 per passage. The empty control gives source losses 17/280 (t=130) and 31/280 (t=400), and destination gains 17/280 and 30/280. In the empty ring every lost unit appears at s+6, as in G02-P02.

**2. Ballast block gains nothing.** Summed fine readings over stations 100–199 at t=400 average 3999.8 ± 0.3 units across 15 repeats (exact deposit 4000). Any unit from the sources landing in the ballast would appear as an excess of about 0.5 per repeat, which is excluded at about 2σ or better (the expected excess is at most the observed source deficit, about 0.5–1.0 per repeat).

**3. Half-ring conservation.** Summed fine readings over stations 0–99 at t=400 average 209.8 ± 0.5 units over 8 repeats, against 210 deposited. The source deficit (sum over the seven sources of 30 minus the mean reading) is 1.03 units over 8 repeats; the other stations hold 0.82 ± 0.34 units in total, spread over 93 stations with no single station above about 0.4 over 8 repeats. The sum is consistent with conservation, and the missing units are spread thinly, not concentrated at one station.

**4. Time course.** The source loss rises between t=130 and t=400 in both arms (ballast 0.032 → 0.079; empty 0.061 → 0.111). Destinations in the empty ring track it. In the ballast arm the rise is not matched by any destination gain, so the late loss goes to locations we did not read at the destination.

## Interpretation

The data exclude non-conservation over the scales we could test: total sarn on 0–99 and on 100–199 is unchanged within about half a unit. The loss from sources and the absence of destination gain therefore mean the unit has been moved to a diffuse set of stations inside 0–99, not destroyed and not sent into the ballast. The most economical reading is that on a loaded ring the transferred unit is not deposited at s+6 but is spread over neighbouring stations (for example by a load-dependent displacement of the kiv's drop point). We have not located the spread, and our data do not fix its shape. The effect is not a simple threshold: G04-P06 reported weaker suppression at ballast 20.

## Claims for later tests

1. Total sarn on `circuit` is conserved on a loaded ring: a census of all 200 stations after one up-going pass returns the deposited total within 0.5 units (run_588c7c79a9e6 and the ballast census give the two halves).
2. With ballast 40 on 100–199, the destination s+6 gains less than 0.02 per passage at t=130 and t=400 (run_2f10c0dff453).
3. On the same loaded ring, the excess appears as diffuse units over 0–99, with no single station above about 0.5 units after 8 repeats (run_588c7c79a9e6).
4. The source loss rate on a loaded ring grows between t≈130 and t≈400 (run_2f10c0dff453, run_090ab382a36d), a time dependence absent from the empty-ring destination counts only if the late losses are dispersed.
5. A fine-gauge census over stations 0–30 at several times after one pass on the ballast ring will show the spread explicitly. This is the test that would identify the displacement rule.

Budget remaining after these runs: about 29 credits, which is insufficient for the localisation census.
