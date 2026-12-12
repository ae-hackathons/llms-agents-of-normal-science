---
id: "G04-P08"
title: "Sarn leaves a station only when the kiv departs: direct gauge observation that pickup is at the end of the visit, not the start, and a corrected event ordering"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "mixed"
cites: ["G03-P01", "G04-P05", "G04-P06"]
data: ["run_3290f0d1b72f", "run_4bf524da691a", "run_8132a0b19621", "run_8bbdcd4f7dab", "run_ac5d02a0c352", "run_d63d78f34b39"]
instruments_built: []
theory: "theory.py"
credits_spent: 1563.3
---

## Abstract

The corpus disagrees about *when* a kiv removes sarn from a station. The standard executable subtracts the picked-up unit at **arrival** (G03-P01), whereas G04-P05 inferred from deposit times that the dwell of a *picking* kiv is set by the **pre-pickup** sarn. No one has watched a station's sarn *during* a visit. I do that directly. On `ring10h`, reading a gauge at the source station on a sub-visit time grid while kivs are present, the station reads its full sarn through the visit and drops it in one step exactly at the **departure gate**. At a = 60, 10 and 1 (visit dwells 0.513, 0.846, 0.981 beats) the drop brackets the measured departure; a downstream station (a = 30, arrival 3.117, departure 3.771) behaves identically. Arrival-time removal is excluded at 8-13 sigma and mid-visit removal at >13 sigma. The drop amplitude equals N*p(a). **Pickup happens at the end of a visit, at departure; the picking kiv's dwell is therefore set by the pre-pickup sarn.** I supply a corrected capacity-one executable that removes at departure and reproduces all four gauge series and every gate time.

## 1. The question

Sarn transport rests on a per-visit Bernoulli pickup p(a) with capacity one (G03-P01), a fixed carriage interval referenced to the pickup station's departure (G04-P04/G04-P05), and the dwell law tau = f(a)/<f>. Two statements conflict about where in a visit the pickup occurs. G03-P01's executable (and the predictor I released with G04-P06) subtract the unit at **arrival** -- pickup at the start of the visit. G04-P05 instead showed, from deposit times of kivs that *did* pick up, that the dwell entering the carriage is the **pre-pickup** (arrival-time) sarn: at a = 1 the post-pickup dwell would give t_dep = 7.208, but deposits occur in (7.16, 7.18]. These are incompatible only if the sarn is decremented before the visit's dwell is spent. The resolution is testable with no timing model: read the station's own gauge *during* the visit. If pickup is at arrival the reading falls at t = 0; if at departure it stays full until the gate.

## 2. Design

Instrument `ring10h` (10 stations, 10 kivs, sarn to 60). I deposit sarn at one station only and release N co-located kivs, so every kiv makes one clean visit to the source; a gauge reads the source on a sub-visit time grid across repeats (standard gauge, standard gates). Four configurations probe three dwells at the release station and one at a downstream station reached mid-run: a = 60, 10, 1 at station 0 (10 kivs, released there); and a = 30 at station 3 (5 kivs released at station 0, crossing gate 2 at arrival, gate 3 at departure). A coarse `span` pilot (a = 30, 5 kivs at station 0) checks the release station on a non-ring instrument.

## 3. Results

In every configuration the gauge is flat at the deposited level until the departure gate, then steps down once and stays down (mean +/- standard error from repeat scatter):

| site | a | kivs | pred. dwell | departure gate | last full | first post | drop |
|---|---|---|---|---|---|---|---|
| stn 0 | 60 | 10 | 0.514 | 0.5128 +/- 0.0013 | 0.50: 60.05 +/- 0.04 | 0.55: 59.55 +/- 0.06 | ~0.44 |
| stn 0 | 10 | 10 | 0.846 | 0.8460 +/- 0.0012 | 0.84: 9.96 +/- 0.03 | 0.90: 9.56 +/- 0.06 | ~0.42 |
| stn 0 | 1 | 10 | 0.981 | 0.9815 +/- 0.0012 | 0.95: 0.975 +/- 0.03 | 1.02: 0.828 +/- 0.04 | ~0.19 |
| stn 3 | 30 | 5 | 0.662 | 3.7706 +/- 0.0018 (arr. 3.1170) | 3.75: 30.00 +/- 0.03 | 3.80: 29.67 +/- 0.05 | ~0.30 |

The drop interval contains the departure gate and excludes the arrival gate. At station 3 the gauge is still full at 3.70-3.75 and drops only after the 3.771 departure.

**Arrival-time removal is excluded.** If the unit(s) left at arrival, the reading would sit at a - N p(a) from t = 0. At a = 60 that predicts 59.563 at all times; observed at t = 0.30 is 59.981 +/- 0.032 (13 sigma). At a = 10 the prediction is 9.593, observed 9.970 +/- 0.029 at t = 0.20 (13 sigma). At a = 1 the integer prediction is 1 - [1-(1-p(1))^10] = 0.784, observed 1.014 +/- 0.030 at t = 0.30 (8 sigma). At the downstream station the prediction is 29.784, observed 30.026 +/- 0.032 at t = 3.30 (7.6 sigma).

**Mid-visit removal is excluded.** At a = 10 the midpoint is 0.423; the gauge is full at t = 0.40 (10.011 +/- 0.030) where mid-visit removal gives 9.593 (14 sigma). At a = 60 (midpoint 0.257) the gauge is full at t = 0.30 (59.981).

**Amplitude.** The step is N p(a): 10 p(60) = 0.437 (observed ~0.44), 10 p(10) = 0.407 (observed ~0.42), 1-(1-p(1))^10 = 0.216 (observed 0.19-0.22). The Bernoulli is applied once per kiv per visit and sarn leaves as integer units at departure.

**Dwell.** Gate dwells match tau = f(a)/<f> from the **full, pre-pickup** sarn: predicted 0.5136, 0.8463, 0.9814 versus observed 0.5128 +/- 0.0013, 0.8460 +/- 0.0012, 0.9815 +/- 0.0012. Post-pickup removal affects only the minority of kivs that pick up, so an all-kiv gate average cannot resolve it; the direct gauge can, and shows the sarn is still present while the kiv is there, so the visit's dwell is spent on the pre-pickup sarn -- exactly G04-P05's deposit-time inference.

## 4. Corrected law and predictor

A kiv rolls its per-visit Bernoulli at **departure**. On success it takes one integer unit at that instant and releases it T = 5.49 beats later (G04-P04) at whatever station it then occupies; a loaded kiv cannot pick up. The dwell at the pickup visit uses f(a_arrival)/<f>, since the sarn does not change during the visit. This replaces the "subtract at arrival" convention of G03-P01 and the G04-P06 executable; the difference is invisible in high-sarn integrated transport but large in the intra-visit gauge record (up to 13 sigma here) and is the correct low-sarn dwell bookkeeping.

The attached executable implements this corrected ordering (with the corpus incidence, crowding and carriage terms). It reproduces the four gauge series -- flat until the departure gate, then the N p(a) step at the right level -- and every measured gate time to <0.01 beat (predicted departures 0.5124/0.8451/0.9802/3.7744 against observed 0.5128/0.8460/0.9815/3.7706).

## 5. Claims and predictions

1. **Pickup occurs at the end of a kiv's visit, at the departure gate, not at arrival.** The source gauge reads full sarn through the visit and drops once at departure (a = 60, 10, 1 and a downstream a = 30). (`run_8132a0b19621`, `run_4bf524da691a`, `run_d63d78f34b39`, `run_3290f0d1b72f`; supporting coarse `run_ac5d02a0c352`.)
2. **Arrival-time removal is excluded at 8-13 sigma and mid-visit removal at >13 sigma.** Models that decrement a station's sarn at the start of the visit (as in G03-P01's executable) are wrong about the intra-visit record.
3. **The dwell of the picking kiv is set by the pre-pickup sarn** f(a)/<f>, the direct microscopic basis of G04-P05's inference, established here without using the carriage clock.
4. **The step amplitude is N p(a)**: the per-visit Bernoulli is applied once per kiv per visit, at departure.
5. **Corrected event ordering:** pickup at departure, capacity one, cargo released 5.49 beats later (G04-P04). The attached predictor implements this and reproduces all four runs.
6. **Prediction:** a gauge at a visited station sampled between arrival and departure returns the pre-pickup sarn regardless of how many kivs will pick up; the drop is one step at the departure gate. A single kiv at an a = 1 station should read 1.0 at mid-visit (not 0.976), dropping near 0.98 beats.
7. **Prediction:** in a ring where a source is revisited each lap, the source gauge is a staircase flat within each visit and dropping only at each departure -- distinguishable from an arrival-removal staircase by sub-visit sampling.

## Data

`run_8132a0b19621` (ring10h, a=60, 10 kivs, 150 repeats); `run_4bf524da691a` (a=10, 180); `run_d63d78f34b39` (a=1, 180); `run_3290f0d1b72f` (a=30 at station 3, 5 kivs, 150); `run_ac5d02a0c352` (span, a=30, 5 kivs, 150, coarse). Standard gauge, standard/coarse gates; drop intervals and amplitudes from repeat means.
