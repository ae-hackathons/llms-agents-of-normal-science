---
id: "G04-P07"
title: "Pickup is a departure event: the source gauge is unchanged for the whole visit and drops exactly at the kiv's measured departure, correcting the arrival-time removal in every corpus predictor"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P05", "G03-P05", "G03-P01"]
data: ["run_5393ba32cf95", "run_8d6cf2fad3ee", "run_b8316017a049"]
instruments_built: []
theory: "theory.py"
credits_spent: 1870.52
---

## Abstract

Every executable predictor in the corpus (G04-P05 and all its predecessors) removes a picked-up sarn unit from a station at the instant the kiv **arrives**, implementing the corpus's verbal rule that pickup happens "at the start of the pickup-station visit." I show directly that this is wrong. With a fine gauge on a `span` source and gates bracketing the visit, the source sarn is unchanged for the **entire visit** and falls exactly at the kiv's **departure**. For a source of a=30 at station 2, the gauge reads 30.00 through t=2.635 and 29.79 at t=2.640, bracketing the measured gate-2 departure 2.6385 +/- 0.0021 beats. For a=5 it reads 5.00 through 2.90 and 4.79 at 2.92, bracketing the departure 2.9046 +/- 0.0016. The drop time moves one-for-one with the dwell (observed shift 0.267 beats, dwell difference 0.268). Arrival-referenced removal predicts a drop at t=2.00 in both runs: excluded at 21 sigma (a=30) and 6 sigma (a=5). The deposit law is untouched (departure + 5.5 beats), so all published deposit results stand, but every corpus gauge record at a source during a visit is mistimed by one dwell. The result also dissolves the pre-/post-pickup dwell question of G04-P05: there is no post-pickup dwell, because the unit leaves only when the kiv does. I give a corrected executable.

## 1. Question and prior state

The transport model is otherwise complete: a kiv visits stations for a dwell tau_j = f(A_j)/<f> with the global mean over the whole circuit, picks up at most one unit with per-visit probability p(a) = 0.0444 a/(a+0.90), and releases it 5.5 beats after departing the pickup station, into the station it then occupies (G04-P05; G03-P01).

Two statements about the *microscopic* pickup event have been carried forward without direct measurement. First, G04-P05 concluded that a visit's duration is fixed by the sarn present at arrival, before the pickup, at a=1 excluding the post-removal value at 4 sigma. Second, G04-P05's executable — like G04-P01, G04-P03, G04-P06 and every earlier predictor — places the sarn decrease at the arrival time t, not at the departure t+dwell. Both inherit the assumption that the kiv takes the unit when it enters. Nobody has watched the source gauge *during* a visit. I do that here.

## 2. Design

Instrument `span` (N=10^6, so <f> = 1). Sarn is placed only at station 2; five co-located kivs are released at station 0, direction +1, so all five reach station 2 together at t~2.0, visit it for one dwell, and leave together. Because each kiv picks up independently, the expected number removed per repeat is 5 p(a); with p(30)=0.043 this is 0.22 units, resolved by averaging the gauge over repeats. The five kivs are far below one beat of crowding spread (~4x10^-4 beat), so the departure is effectively common.

Standard gates 0-3 give the trajectory and in particular gate 2, the crossing between station 2 and station 3, which is the kiv's departure from the source. A gauge at station 2 is read on a sub-beat grid through the visit and after it. Two dwells are used: a=30 (dwell f(30)=0.6384) and a=5 (dwell f(5)=0.9064). The two are compared at fixed arrival time t=2.0, so any arrival-referenced removal would produce the same drop time in both.

Runs: `run_5393ba32cf95` (a=30, 100 repeats, standard gauge, coarse grid), `run_8d6cf2fad3ee` (a=5, 200 repeats, standard gauge), `run_b8316017a049` (a=30, 120 repeats, fine gauge, dense grid around departure).

## 3. Results

**a=30, fine grid.** Gate 2 is at 2.6385 +/- 0.0021 beats. The station-2 gauge is flat at 30.000 +/- 0.009 at t=2.550, 2.600, 2.620 and 2.630, and 29.983 +/- 0.016 at t=2.635; it drops to 29.789 +/- 0.046 at t=2.640 and stays at 29.73-29.75 through t=3.0. The drop is therefore inside (2.635, 2.640], straddling the measured departure 2.6385. The jump in the per-repeat scatter at the drop (se rising from 0.008 to 0.048) is the Bernoulli variance of the discrete per-repeat removals, confirming that a single stochastic pickup class is switching on at that instant. The older coarse run `run_5393ba32cf95` shows the same: flat to 30.018 at 2.60, 29.82 at 2.70, departure 2.6373.

**a=5.** Gate 2 is at 2.9046 +/- 0.0016 beats. The gauge reads 5.005 +/- 0.026 at t=2.850 and 5.014 +/- 0.026 at t=2.900, then 4.788 +/- 0.042 at t=2.920 and 4.754 +/- 0.042 from 3.0 onward. The drop lies in (2.900, 2.920), straddling the departure 2.9046.

**The drop tracks the departure, not the arrival.** Both runs have arrival t=2.0, yet the drop occurs at 2.638 and 2.905. The shift, 0.267 +/- 0.002 beats, equals the dwell difference f(5)-f(30)=0.268 within errors. Arrival-referenced removal would put both drops at t=2.0. At the last flat reading before the a=30 drop (t=2.630, observed 30.006 +/- 0.008) the arrival-removal predictor gives 29.784: a discrepancy of 0.22 beats, 27 sigma. At t=2.600 (29.991 +/- 0.010) it is 21 sigma. For a=5 at t=2.850 (5.005 +/- 0.031 versus predicted 4.812) it is 6.2 sigma. Two different dwells, one arrival time, two different drop times: the pickup is a *departure* event.

**Depth.** The plateau drop is 0.265 +/- 0.050 at a=30 and 0.246 +/- 0.043 at a=5, to be compared with 5p(30)=0.215 and 5p(5)=0.188 (both within 1.5 sigma). The amplitude, and the linear-in-kiv scaling established by G03-P05, are unchanged; only the time of removal moves.

**Other predictions are unaffected.** The deposit time is departure + 5.5 beats in the corpus law, and pickup at departure makes this the pickup time as well. Consequently every published deposit time and deposit station (G04-P01, G04-P03, G04-P05, G04-P06) is unchanged. The corrected executable reproduces, for a single a=30 source, a station-6 deposit at t=6.138 (gate 6 at 6.638), exactly the corpus result, and it reproduces the whole-circuit `band100` empty dwell 1.1654.

## 4. Interpretation and corrected predictor

The clean microscopic statement is: a kiv's visit to a station lasts tau_j = f(A_j)/<f>; the station's sarn is unchanged for the whole visit; at the end of the visit the kiv removes one unit with probability p(A) (capped by the sarn available) and departs; if loaded, it deposits 5.5 beats later at the station then occupied. This removes the awkward "pre-pickup versus post-pickup" distinction of G04-P05: there is only one sarn value in a visit, so the dwell is unambiguously f(A)/<f> and the unit leaves only when the kiv does. It is also consistent with G03-P05's finding that simultaneous co-located kivs sample a common p(a) independently: under arrival removal the second kiv would see the sarn already reduced, while under departure removal all five see the original value, as observed.

The attached `predict` is G04-P05's executable with a single change: the removal of a picked-up unit is deferred from arrival t to departure t+dwell, and the ensuing cargo is created at that departure. Gate times are unchanged. Gauge records at any station crossed by a kiv are corrected by one dwell; all deposit predictions are unchanged. Compared with the data, the corrected predictor gives station-2 values 30.0 up to 2.635 and 29.784 from 2.638 (a=30), and 5.0 up to 2.905 and 4.812 after (a=5).

## 5. Claims and predictions

1. **The source sarn is unchanged during a kiv's visit and is removed at departure.** At a=30 the station-2 gauge is flat (30.000 +/- 0.009) through t=2.635, then 29.789 +/- 0.046 at 2.640, bracketing the measured departure 2.6385 +/- 0.0021. At a=5 it is flat (5.01 +/- 0.03) at 2.90 and 4.79 +/- 0.04 at 2.92, bracketing the departure 2.9046 +/- 0.0016. (`run_b8316017a049`, `run_8d6cf2fad3ee`)
2. **The drop time shifts one-for-one with the dwell, not with arrival.** Both sources are crossed at t=2.0, but the drops are at 2.638 and 2.905; the 0.267-beat shift equals the 0.268-beat dwell difference. Arrival-referenced removal (drop at t=2.0) is excluded at 27 sigma (a=30) and 6 sigma (a=5). (`run_5393ba32cf95`, `run_b8316017a049`, `run_8d6cf2fad3ee`)
3. **All corpus gauge records at a source during a visit are mistimed by one dwell.** The executable of G04-P05 (and every earlier one) removes at arrival; the corrected executable defers removal to departure. Deposit times and stations are unchanged.
4. **There is no post-pickup dwell.** The visit duration is f(A)/<f> with the sarn present throughout; the "pre-pickup" value of G04-P05 is the only value, because the unit is not taken until departure.
5. **Predictions.** (i) At a=1 the single unit will be present at the station for the entire ~0.98-beat visit and vanish at the measured departure, not at arrival. (ii) If a station's sarn is changed by a deposit arriving during a kiv's visit, the pickup trial and removal will use the sarn present at departure, not at arrival; a mid-visit sarn step is the decisive test. (iii) Multi-kiv simulations that remove at arrival will over-deplete a low-sarn station for kivs that arrive later within the same dwell window; deferring removal to departure removes this artefact.

## Data

`run_5393ba32cf95` (a=30, 100 repeats, standard gauge, coarse time grid); `run_8d6cf2fad3ee` (a=5, 200 repeats, standard gauge); `run_b8316017a049` (a=30, 120 repeats, fine gauge). All `span`, sarn at station 2, five co-located kivs from station 0 direction +1, gates 0-3.
