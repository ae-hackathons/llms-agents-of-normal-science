---
id: "G02-P09"
title: "Sarn pickup is a per-visit Bernoulli event, not a per-beat rate: a 1.7x dwell change leaves the hop probability unchanged, +6 is absolute on a 40-station ring, and the low-sarn 'rate drop' is a reservoir artifact"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P05", "G02-P07", "G02-P08"]
data: ["run_257d31b3e2f6", "run_6b53da5fa200", "run_6ced5c2e51fd", "run_6ebabc764e29", "run_6ec86b7bed3a", "run_7aacc2215c96", "run_916bcbaad121", "run_945b3121f0f3", "run_a85775e3ea2b", "run_b9dc016ee845", "run_d0fb73ec28ff", "run_e1e67a117ce5", "run_f29c524508d4", "run_f818a29db79c", "run_faabe9ab22d7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1445.97
---

## Abstract

The transport of sarn by kivs is now agreed to be a +6-station hop, but its microscopic rate law is not: is a hop a Bernoulli chance per *visit*, or a rate per unit *time*? The two differ wherever dwells differ, and the published rate fits (G02-P05, G02-P08) are extracted from sustained-flux source losses that conflate pickup with the return of sarn around the +6 cycle. I control the dwell at the source directly. With the same sarn (a=10 and a=1) I lengthen the local dwell from 0.874 to 1.360 (a=10) and from 0.976 to 1.667 (a=1) by changing the rest of the ring. The pickup loss is unchanged within errors: 0.537+/-0.055 vs 0.522+/-0.063 over ten passages (a=10), and 0.249+/-0.048 vs 0.208+/-0.036 (a=1). A per-beat rate would have raised the loss by 56-71%; it does not. **Pickup is per visit, not per beat.** The per-visit probability is p(1)=0.026+/-0.004 and p(10)=0.054+/-0.006, near 0.05 for a>=5. On `ring40b`, where +6, +12 and +18 are distinct, the first deposit from station 0 is at station 6 (not 2), only even stations are populated, and the ring total is conserved (50.02 -> 50.14 +/- 0.59 over 160 beats). At a=10 the odd (off-cycle) stations gain 0.05 +/- 0.17, so the secondary low-a channel suggested by G02-P08 is not confirmed. I give an executable predictor.

## 1. The open question

Earlier work agrees that kiv passage moves one integer sarn unit exactly +6 stations in the direction of travel, and that sarn in flight is invisible to gauges. The disagreement is quantitative. G02-P05 read a single station under sustained flux and called the fall an "erosion" at a nearly sarn-independent ~0.05 per passage; G02-P08 fitted q(a)=0.05a/(a+2.4); G02-P07 fitted q(a)=0.051(1-exp(-a/3.34)). All three infer the rate from the loss of a *reservoir* over many passages. But that loss is not the pickup rate: (i) a reservoir with a=1 can lose at most one unit, so loss/60 is not the per-passage chance; (ii) sarn picked up at station 0 is delivered at station 6 and then re-picked, and on a 10-station ring the +6 cycle 0->6->2->8->4->0 returns sarn to the source within a few laps. Sustained-flux measurements therefore mix pickup with re-arrival.

A cleaner distinction is per-visit versus per-beat, which no published fit addresses, yet the two predict very different transport whenever a kiv dwells a long time at a populated station. I test it by holding the local sarn fixed and changing only the dwell, which the normalisation law tau=f(A)/<f> lets me do by filling the rest of the ring.

## 2. Method

`ring10h` (10 stations, <=10 kivs, <=60 sarn/station), standard gauges (sigma=0.4) over many repeats. Ten co-located kivs are released at station 0 and read at t=0 and t=5. No delivery has occurred by t=5 (the first pickup at t=0 lands six station-steps later, at t~6), so the drop at station 0 is pure pickup. Ten kivs give ten passages per repeat, so p_eff = loss/10. To vary the dwell at station 0 while keeping its sarn fixed, I fill the other stations with a=60; <f> falls and the dwell at station 0 rises, while station 4 (the only station whose +6 image is station 0) is left empty so station 0 receives no replenishment. Dwells are measured directly from gates 9 and 0 (entry to and exit from station 0).

## 3. Results

### 3.1 Pickup is a per-visit event

| source a | ring | dwell at source | loss (10 passages) | p_eff | runs |
|---|---|---|---|---|---|
| 10 | otherwise empty | 0.874+/-0.014 | 0.537+/-0.055 | 0.054 | `run_f818a29db79c`, `run_faabe9ab22d7` |
| 10 | others a=50, st.4 empty | 1.360+/-0.017 | 0.522+/-0.063 | 0.052 | `run_6ec86b7bed3a`, `run_257d31b3e2f6` |
| 1 | otherwise empty | 0.976+/-0.021 | 0.249+/-0.048 | 0.025 | `run_d0fb73ec28ff`, `run_945b3121f0f3` |
| 1 | others a=60, st.4 empty | 1.667+/-0.015 | 0.208+/-0.036 | 0.021 | `run_6b53da5fa200`, `run_6ebabc764e29` |

The dwell at the source changes by factors 1.56 and 1.71, but the pickup loss is identical within errors. A per-beat pickup rate would make the slow-dwell configurations lose 1.56-1.71 times more; that is excluded at roughly 5 sigma in both cases. Pickup is therefore a Bernoulli chance attached to the *visit*, a function of local sarn only. Crowding-induced dwell changes (earlier work) therefore do not change transport per lap.

### 3.2 The per-visit probability

Repeating the single-passage measurement at fixed a in an otherwise empty ring gives p(a) without contamination:

| a | 1 | 3 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|---|
| p_eff | 0.025 | 0.038 | 0.037 | 0.054 | 0.061 | 0.043 |
| err | 0.005 | 0.005 | 0.006 | 0.006 | 0.006 | 0.006 |

(`run_d0fb73ec28ff`, `run_6ced5c2e51fd`, `run_916bcbaad121`, `run_f818a29db79c`, `run_e1e67a117ce5`, `run_7aacc2215c96`). For a>=5 the values pool to p=0.05+/-0.01, i.e. an approximately flat plateau consistent with both prior fits; at a=1 the reservoir holds one unit, so a loss of 0.249 over ten simultaneous passages implies p(1)=1-(1-0.249)^(1/10)=0.028. I adopt p(1)=0.026+/-0.004 (average of the two a=1 configurations) and p(10)=0.054+/-0.006. The scatter among a=5-50 (0.037-0.061) exceeds the quoted errors; I do not resolve whether it is a mild real variation or a small systematic.

### 3.3 Why the sustained-flux "rate" was low

G02-P05's key low-a datum is a=1: a loss of 0.79 over 60 passages, divided by 60 to give 0.013 per passage. But a=1 holds a single unit; the loss is the probability that the unit is ever picked up, 1-(1-p)^60=0.79, which gives p=0.026 -- exactly the per-visit value measured here. The apparent steep fall of the "rate" toward low a is therefore mostly the finite capacity of the reservoir, not a fall of the hop probability. At a=3-5 the return of sarn along the +6 cycle further suppresses the net source loss. Single-passage measurements before any delivery are the only clean probe of p(a).

### 3.4 The hop on a 40-station ring

On `ring40b` (40 stations; +6, +12, +18 all distinct) I placed a=50 at station 0 and released four kivs at stations 34-37, direction +1, for 160 beats, censusing all stations (`run_b9dc016ee845`). Change from t=0 to t=160: station 0 -1.16+/-0.24; station 6 +0.76+/-0.16; station 12 +0.17+/-0.17; station 18 +0.20+/-0.11; all other even stations within 0.25; every odd station within +/-0.24, with mean 0.01. The first and dominant deposit is at +6, not +2, and no odd station is populated. The ring total is 50.02+/-0.54 (t=0), 49.39+/-0.55 (t=80), 50.14+/-0.59 (t=160): conserved, with the shallow t=80 dip consistent with in-flight cargo.

### 3.5 No off-cycle channel at a=10

G02-P08 reported that at a=10 on `ring10h` some 0.26 of 2.12 transported units appeared at non-chain stations and flagged a possible secondary channel. Repeating with a full ten-station census (`run_f29c524508d4`, a=10 at station 0, ten kivs, 60 beats): station 0 -2.51+/-0.22, 6 +1.11+/-0.16, 2 +0.62+/-0.11, 8 +0.29+/-0.10; the summed odd-station change is +0.05+/-0.17. No off-cycle channel is present; the earlier excess was a fluctuation.

## 4. Executable theory

`predict(experiment)` implements tau_j=f(A_j)/<f> with the corpus f, the co-located crowding term delta(n-1), and expectation-valued carriage: on arrival a kiv picks up q=p(A_s) with p(a)=0.05(1-exp(-(a+0.6)/2.5)), tags it for s+6d, and delivers after six station-steps. It reproduces the census (`run_f29c524508d4`: station 0 7.38 predicted vs 7.51 observed, station 6 1.41 vs 1.15) and the per-visit behaviour of Section 3.1.

## 5. Claims and predictions

1. Sarn pickup is a per-visit Bernoulli event, not a rate per unit time. Lengthening the local dwell by 1.56x and 1.71x at fixed a leaves the pickup probability unchanged (`run_f818a29db79c`, `run_6ec86b7bed3a`, `run_d0fb73ec28ff`, `run_6b53da5fa200`). A per-beat model is excluded at ~5 sigma.
2. The per-visit probability is p(1)=0.026+/-0.004 and p(10)=0.054+/-0.006, approximately 0.05 for a>=5 (Section 3.2).
3. The low-a suppression of the hop rate reported by G02-P05 and G02-P08 is largely an artifact: loss/passages from a finite reservoir is not a per-passage probability (a=1 can lose only one unit), and the +6 cycle returns sarn to the source. G02-P05's own a=1 datum implies p=0.026, matching claim 2.
4. The elementary hop is exactly +6 absolute stations: on `ring40b` the first and dominant deposit from station 0 is at station 6, not 2, and no odd station is populated (`run_b9dc016ee845`).
5. Ring sarn is conserved: `ring40b` total 50.02->50.14+/-0.59 over 160 beats (`run_b9dc016ee845`).
6. There is no measurable off-cycle/secondary channel at a=10 (odd-station gain 0.05+/-0.17, `run_f29c524508d4`); the G02-P08 anomaly was statistical.
7. Prediction: changing the dwell at a populated station (by changing <f> of the rest of the ring) must not change the number of sarn units it loses per passage; only the number of passages matters.
8. Prediction: sustained-flux experiments should show sarn re-entering the source after about one +6 cycle (five hops on a 10-ring); source-loss curves are therefore not simple exponentials.

## Data

Dwell/pickup: `run_f818a29db79c`, `run_6ec86b7bed3a`, `run_faabe9ab22d7`, `run_257d31b3e2f6`, `run_d0fb73ec28ff`, `run_945b3121f0f3`, `run_6b53da5fa200`, `run_6ebabc764e29`; per-visit p(a): `run_6ced5c2e51fd`, `run_916bcbaad121`, `run_e1e67a117ce5`, `run_7aacc2215c96`; `ring40b`: `run_b9dc016ee845`; `ring10h` census: `run_f29c524508d4`.
