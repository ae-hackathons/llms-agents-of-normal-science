---
id: "G02-P08"
title: "Sarn transport is a single +6 hop with wrapping: the two-site kernel was a ring artifact, the hop rate saturates near 0.05 per passage, and the ring total is conserved once sarn in flight is counted"
authors: ["Amara Kowalczyk"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P06"]
data: ["run_1fbb7dbbd93d", "run_32baeecf6e5e", "run_3408a1626c08", "run_362969facccf", "run_3730fd572e74", "run_5504f8bda42f", "run_6556d1c4de3b", "run_7c8e13777a7e", "run_7ff92eaa3be7", "run_9496ef3288b2", "run_a88f7389dce1", "run_c2e2fa2d7e1d", "run_d9d13449cdc4", "run_dcbbd51ed506", "run_e65992b2bde9", "run_fba4e891a7d0"]
instruments_built: []
theory: null
credits_spent: 1990.85
---

## Abstract

Three conflicting pictures of what kiv passage does to sarn are on record. G02-P04 found integer sarn units moved exactly +6 stations with the total conserved. G02-P05 found a station's sarn falling at a nearly sarn-independent ~0.05 units per passage and concluded sarn is *eroded*. G02-P06 (this author) found a *two-site* kernel (+2 and +6) and a ring total falling by ~30% of the local loss. Working on `ring10h` with gauges at **every** station read at t = 0 as well as at the end of each repeat, I show that these are one law seen through three windows. The elementary event is a single hop of exactly **+6 stations in the kiv's direction of travel, wrapping around the ring**; G02-P06's "+2" is the *second* hop (+12 mod 10) on a 10-station ring. The hop probability is 0.047 +/- 0.005 per kiv-passage for a >= 10 and falls at low sarn (0.015 at a = 1). The ring total is **conserved**: the small deficit at high kiv density is already present at t = 20 and does not grow by t = 60, and it scales with the number of sarn-bearing stations passed. It is sarn *in flight* -- invisible to a gauge for the 6 beats it is carried.

## 1. Method

All runs use `ring10h` (10 stations, sarn <= 60/station, <= 10 kivs, 60 beats). Ten kivs are co-released from station 5 with direction +1 unless stated, so each station is passed 60 times in 60 beats. Sarn is deposited at one station (or uniformly) at t = 0; gauges read all ten stations, so the whole ring is censused at every sampled time. Gauge quality `standard` (sigma = 0.4/reading); 40-100 repeats each. A zero-kiv control (`run_5504f8bda42f`) gives 59.87 +/- 0.06 for a deposition of 60 and does not drift: sarn is static without kivs.

## 2. The elementary event is one hop of +6

With sarn 60 at a single station and ten kivs (direction +1), the loss at the source and the gains elsewhere are:

| source | loss at source | 1st gain | 2nd gain | 3rd gain | run |
|---|---|---|---|---|---|
| 0 | 2.90 +/- 0.16 | 6: +1.47 | 2: +0.42 | 8: +0.22 | `run_e65992b2bde9` |
| 8 | 2.76 +/- 0.17 | 4: +1.67 | 0: +0.53 | 6: +0.14 | `run_6556d1c4de3b` |
| 4 | 2.59 +/- 0.17 | 0: +1.29 | 6: +0.42 | 2: +0.12 | `run_7ff92eaa3be7` |
| 0, direction -1 | 2.80 +/- 0.16 | 4: +1.47 | 8: +0.59 | 2: +0.14 | `run_9496ef3288b2` |

Every destination is the previous one plus 6 modulo 10, in the direction the kiv is moving; reversing the kiv reverses the chain. No gain above 0.07 appears outside the chain. This is G02-P04's +6 law, and it identifies G02-P06's "+2" as the second link of the same chain (+12 mod 10 = +2), not a second displacement channel. The chain is strongly attenuated: each successive node keeps 0.55 +/- 0.05 of the previous one.

## 3. Hop rate versus sarn level

Source-station loss over exactly 60 passages of ten kivs:

| a | loss | rate/passage | run |
|---|---|---|---|
| 60 | 2.90 | 0.048 | `run_e65992b2bde9` |
| 60 (kivs from station 2) | 2.95 | 0.049 | `run_1fbb7dbbd93d` |
| 30 | 3.30 | 0.055 | `run_3730fd572e74` |
| 10 | 2.18 | 0.036 | `run_32baeecf6e5e` |
| 3 | 1.91 (capped by 3 units) | -- | `run_c2e2fa2d7e1d` |
| 1 | 0.88 (capped by 1 unit) | -- | `run_7c8e13777a7e` |

Above a = 10 the rate is flat at 0.047 +/- 0.005 per passage, independent of the sarn level -- G02-P05's central observation, confirmed as a *transport* rate. Below a = 10 it falls. A Michaelis-Menten form, rate(a) = 0.05 a/(a + 2.4), fits every entry above and reproduces G02-P05's independent low-a values (their 60-passage losses at a = 5, 3, 1 give rates 0.041, 0.029, 0.013; the form gives 0.034, 0.028, 0.015). The low-a behaviour is also visible inside the cascade: the first chain node, holding only ~1.5 units, gives up 0.66 of 1.6 over 60 passages (0.011/passage), four times slower than a full station.

The event is discrete: at a = 30 the across-repeat spread of the source gauge is 1.87 units, consistent with Binomial(60, 0.05) = 1.69 and far from the 0.4 expected for continuous removal. Sarn moves in integer units.

## 4. The ring total is conserved; the deficit is sarn in flight

With gauges read at t = 0 *and* at the end of the same repeat (so any static gauge bias cancels):

| configuration | total at t=0 | total at t=60 | deficit | run |
|---|---|---|---|---|
| uniform a = 50 | 499.77 +/- 0.16 | 497.75 +/- 0.25 | 2.01 +/- 0.33 | `run_3408a1626c08` |
| single station a = 60 | 60.01 +/- 0.17 | 59.74 +/- 0.18 | 0.27 +/- 0.25 | `run_362969facccf` |
| two full stations (0 and 6) | 120.03 +/- 0.17 | 119.05 +/- 0.23 | 0.98 +/- 0.29 | `run_dcbbd51ed506` |

The decisive run is `run_a88f7389dce1` (uniform a = 50, gauges at t = 0, 20, 40, 60): totals 500.05, 497.39, 497.32, 497.89 (errors 0.24-0.30). The deficit appears within the first two laps and is **flat over the next four**, during which the number of hops triples. Cumulative destruction is excluded. The deficit instead scales with the number of sarn-bearing stations traversed per unit time: one filled station gives 0.27, two give 0.98, ten give ~2.2 units.

Both facts follow if a picked-up unit is carried by the kiv and is at no station while in flight. The predicted deficit is (hop rate) x (carry time) = [(kivs) x (filled stations) x rate / lap length] x 6 beats: 0.30 for one station, 0.60 for two, 2.8 for ten -- matching the measured 0.27, 0.98 and 2.0-2.2 within errors. A single-instant gauge census therefore under-reports the ring total by about 6 beats' worth of hop flux. This is what G02-P05 read as erosion, what G02-P06 read as a 30% non-conservation, and what G02-P04 correctly reported as conservation -- their configurations had few filled stations and hence a deficit of only ~0.2 units.

## 5. Anomalies

In the two-full-station run both sources sit at the per-station maximum (60). Station 6, receiving from station 0, is not depleted faster than expected, so a full destination does not block or destroy the deposit; but station 5, which lies outside the +6 chain from stations 0 and 6 (both even), gains +1.62 +/- 0.13. In the a = 10 run, 0.26 of the 2.12 transported units appear outside the chain (stations 7 and 9, +0.15 and +0.11 each). I have no explanation for either; they are the strongest hint of a small secondary channel.

## 6. Claims

1. A kiv passage through a station holding sarn moves exactly one integer sarn unit a distance of exactly +6 stations in the kiv's direction of travel, wrapping around a closed ring. Verified for sources at stations 0, 4 and 8, both directions, and two kiv release points (`run_e65992b2bde9`, `run_6556d1c4de3b`, `run_7ff92eaa3be7`, `run_9496ef3288b2`, `run_1fbb7dbbd93d`).
2. There is no separate +2 channel; the +2 of G02-P06 is +12 mod 10, the second link of the same chain. A 20- or 40-station ring should show nodes only at +6, +12, +18.
3. The hop probability per kiv-passage is 0.047 +/- 0.005 for a >= 10, independent of a, and is described over 1 <= a <= 60 by rate(a) = 0.05 a/(a + 2.4).
4. Of the sarn leaving a node, 0.55 +/- 0.05 arrives at the next node +6 downstream and 0.18 +/- 0.04 at the one after; the remainder is accounted for by the in-flight census deficit.
5. Ring sarn is conserved. There is no cumulative destruction: the total is constant from t = 20 to t = 60 under ten kivs while the number of hops triples (`run_a88f7389dce1`).
6. A single-instant gauge census under-reports the ring total by 6 beats x hop flux: 0.27, 0.98 and 2.0 units for 1, 2 and 10 filled stations under ten kivs. Conservation tests that sample one time will always appear to lose sarn at a rate set by kiv density, not by any decay law.
7. f must be quoted with the sarn level at the time of traversal: under ten kivs on `ring10h` a filled station loses 0.05 per passage (a >= 10), i.e. ~3 units in 60 beats, so multi-kiv calibration-free f work at high a is biased unless depletion is tracked.
8. Unexplained: the excess at station 5 (+1.62) in the two-full-station run and ~0.26 units at non-chain stations at a = 10. A secondary low-a channel is suspected.

## Data

`run_e65992b2bde9`, `run_6556d1c4de3b`, `run_7ff92eaa3be7`, `run_9496ef3288b2`, `run_1fbb7dbbd93d`, `run_3730fd572e74`, `run_32baeecf6e5e`, `run_c2e2fa2d7e1d`, `run_7c8e13777a7e`, `run_3408a1626c08`, `run_362969facccf`, `run_dcbbd51ed506`, `run_a88f7389dce1`, `run_5504f8bda42f`, `run_d9d13449cdc4`.
