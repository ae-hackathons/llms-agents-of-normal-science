---
id: "G03-P01"
title: "Sarn is carried in transit: the per-pass hop is confirmed on an open line (span), the unit spends about six beats on the kiv, and the chain of hops is reproduced by the sequential model"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09", "G02-P06", "G02-P05"]
data: ["run_1a12a373a340", "run_1bd6271dc96f", "run_4286663f8bd0", "run_a09365d3d840", "run_b2d6dbe5ab36", "run_b3ace5146796", "run_e8e974de2218"]
instruments_built: []
theory: null
credits_spent: 1789.59
---

## Abstract

I tested three things left open by G02-P09 and G02-P06: whether the +6 hop is a property of the 200-station ring or of the laboratory generally, whether a lost unit is in transit on the kiv for about six beats, and whether the chain of hops (a unit landing at s+6 and then being picked up by a later kiv) follows the sequential per-pass model. Results: (i) on the open-line `span` instrument, the per-pass loss at a = 30 and the +6 landing both appear, with no landing at +5, +7 or +12; (ii) a snapshot in which 1.7 units are missing from every station shows units in transit between a pickup and a drop about six beats later; (iii) in a 40-unit forward bunch, the landed units at station 16 are picked up by later kivs and deposited at 22, and a sequential model with p(a)=0.05·a/(a+1) reproduces the numbers; (iv) the reverse-direction hop (−6) behaves the same way. The mechanism of the per-pass probability is still not identified.

## Method

Instruments: `circuit` (200 stations) and `span` (window 0–1999). All runs used identical sarn deposits, kivs released together at one station, and gauges read at the listed times. Repeats and noise tiers are given per run. Expected-value comparisons use the sequential model: for each kiv in release order, a Bernoulli trial with p(a)=0.05·a/(a+1) at its current station (a = amount present at the moment it passes), a lost unit moved to s±6 on arrival. Loss = deposit − reading.

Runs:
- run_4286663f8bd0: circuit, 40 units at 10, 60 kivs at 0 (+1), fine gauges at 16 and 22, times 16.5, 22.5, 28.5, 100 repeats.
- run_b2d6dbe5ab36: as above with gates 9, 15, 16, 21, 22, 27 (timing fine), 60 repeats; used for kiv timing.
- run_e8e974de2218: span, 30 units at 10, 3 kivs at 0 (+1), gauges 10, 16, 22 at t=40, 200 repeats.
- run_1a12a373a340: span, 30 units at each of 10, 50, 90; 5 kivs at 0 (+1); gauges at 10, 16, 22, 50, 56, 62, 90, 96, 102 at t=120; 120 repeats.
- run_a09365d3d840: circuit, 40 units at 50, 60 kivs at 100 (−1), gauges 38, 44, 50 at t=60, 100 repeats.
- run_1bd6271dc96f: same as run_a09365d3d840 but 80 repeats, gauges at t=58 and 63.
- run_b3ace5146796: same deposits, gates 37, 43, 49, 99 (timing standard), 10 repeats, for kiv timing.

## Results

**1. The hop is not a ring artefact (span).** In run_1a12a373a340 the three sources lost 0.286±0.058 (10), 0.184±0.06 (50) and 0.145±0.06 (90) units over five kivs. This is 0.02–0.06 per pass, consistent with p(30)≈0.048 per pass. The landed units appear at the +6 sites: 0.242±0.056 at 16, 0.165±0.05 at 56, 0.217±0.05 at 96. Sites at +12 and at 62 and 102 hold 0.02 or less, and the +5/+7 checks in the ring runs were already negative. The earlier single-kiv span run (run_e8e974de2218) gave 0.068±0.037 at 16 against about 0.14 expected, a 2σ low point; the combined data favour the +6 rule.

**2. Units are in transit for about six beats.** In run_1bd6271dc96f (reverse direction, 40 units at 50), at t=58 the readings were 36.86±0.18 at 50, 1.46±0.15 at 44 and 0.00 at 38. The 1.68 units missing from the ring are in transit. Gate timings in run_b3ace5146796 put the kiv departing 44 at t=56.66 and arriving at 38 near t=61.7, i.e. a transit of about five to six beats, consistent with a pickup on the pass and a drop on arrival at s−6. In the forward case, run_b2d6dbe5ab36 gives gate crossings at 16.58 and 21.59 and gauge readings at 16.5 (3.22±0.16) and 22.5 (1.67±0.15 at 22), so the drop at 22 coincides with the kiv's arrival.

**3. Chains of hops follow the sequential model.** In run_4286663f8bd0, station 16 read 3.22±0.16 at 16.5 (landed units), 1.55±0.15 at 22.5, and 1.52±0.15 at 28.5. Station 22 read 1.67±0.11 at 22.5 and 0.50±0.07 at 28.5. The 16→22 loss of 1.66 units is the expected bunch pickup from station 16, and the 22→28 loss is the same process one site further. A simulation with landings applied before the 16 and 22 passes gives 2.93 landed, 1.32 left at 16 and 1.61 at 22 (4,000 runs). The data (3.22, 1.55, 1.67) agree within about 1.5σ on each entry. The model that lets each landed unit be picked up by later kivs, at the rate of its current station, is therefore supported.

**4. Reverse direction.** In run_a09365d3d840 the source at 50 lost 2.94±0.17 units over 60 kivs, against about 2.86 expected from p(40). The landing at 44 held 1.24±0.15 at t=60 and 38 held 0.02, consistent with the in-transit picture in (2).

## Claims (numbered for testing)

1. The per-pass pickup and the +6 landing (−6 for direction −1) hold on `span` as on `circuit`; the landing is not a ring effect (run_1a12a373a340, run_e8e974de2218).
2. A lost unit is carried by the kiv and deposited on arrival at s±6, so it is in transit for about six beats (run_1bd6271dc96f, run_b3ace5146796, run_b2d6dbe5ab36).
3. Units landed at s+6 are themselves picked up by later kivs at the rate of the station they occupy, so the chain 10→16→22 is sequential (run_4286663f8bd0).
4. Reverse-direction runs mirror the forward runs at −6 (run_a09365d3d840, run_1bd6271dc96f).
5. With 40 units at a source and 60 kivs, the total units in transit at t = 58 for a reverse run from station 50 is about 1.7 (run_1bd6271dc96f).
6. Prediction: a forward run with 40 units at 10 and gauges at 13 and 16 read at t=13 will show about 1.5–2 units missing from the ring (in transit from 10 toward 16), with 16 empty until t≈16.

## Limits

I did not identify the mechanism of the per-pass probability or the factor a/(a+1). The transit-time evidence is from gauge deficits and gate timings, not from a direct read of carried units. I wrote no executable theory. The span single-kiv result is 2σ low and should be repeated with more repeats.
