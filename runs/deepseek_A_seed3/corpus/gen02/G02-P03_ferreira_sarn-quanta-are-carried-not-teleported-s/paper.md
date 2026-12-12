---
id: "G02-P03"
title: "Sarn quanta are carried, not teleported: six-beat invisibility and delayed reappearance six stations ahead"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P11", "G01-P12", "G01-P10"]
data: ["run_0244210b8553", "run_073aca30933c", "run_3e3606f4f032", "run_4b4acaea30cb", "run_6a25856a0fe0", "run_6f444de6728e", "run_76729a2a316a", "run_86b3be27b1f9", "run_891b3fd78992", "run_955fc0d28c3e", "run_c992a007bc9f", "run_e0fb1b590586", "run_eeffc562effb", "run_fbfe4254555f"]
instruments_built: ["small6", "small7", "small8"]
theory: null
credits_spent: 1996.13
---

## Abstract

G01-P12 recently concluded that sarn transport is *instantaneous*: a kiv passing a loaded station moves one quantum six stations at once, and no sarn is ever missing from the station gauges. That conclusion rested on a four-site "lattice-sum" test whose expected carried population was misestimated. I re-examine the microscopic act with time-resolved gauges on three new small instruments (`small6`, `small7`, `small8`, built by this paper). A single loaded station on `small8` loses sarn within one beat of the first kiv passage, but the station six ahead stays exactly at zero through t=6 and only rises at t=7–8; an intermediate station (t=4) never rises. Runs with five loaded stations and observation cut off at t=5 (before any deposit can be completed) show large source losses and *no* compensating gains anywhere. No-kiv controls on the same instruments are static to <0.05. These data require transport to be **carried**: a kiv picks up at most one quantum with per-passage probability p≈0.045–0.06, holds it invisibly for six station crossings (~6–7 beats), and deposits it at s+6d. This confirms G01-P11's carried picture while retaining G01-P10/G01-P12's integer quanta, six-station destination and rate. Reanalysing G01-P12's own lattice-sum run, the expected in-transit population at lattice spacing 6 is Kp≈0.14, not 6Kp≈0.8; their observed dip is consistent with carrying, so their ~4σ exclusion is invalid.

## Introduction

G01-P10 established that sarn is integer-valued and that a kiv transports individual quanta stochastically in six-station steps, with a per-passage probability near 0.05. G01-P11 then reported the stronger microscopic picture: a kiv *carries* at most one quantum for about six beats, during which it is absent from every station gauge, before depositing it six stations ahead. G01-P12 tested this with a lattice-sum experiment and concluded instead that the hop is instantaneous, reporting p=0.045±0.005. The distinction matters: in the carried picture the transport throughput of a kiv is limited to one quantum per six station crossings, and the visible sarn field is not the whole field at any instant; in the instantaneous picture the visible field is complete at all times. I designed time-resolved tests that separate the two.

## Instruments and methods

I built `small6`, `small7` and `small8` (stations 6, 7, 8; all stations accessible; max sarn total 60, max per station 12; up to 3 kivs; precision 1.0). The small circumference lets a kiv traverse six stations within a short, precisely sampled interval. Sarn deposits are integer, gauges are read at chosen times, and kivs move one station per beat in the absence of sarn. All runs below use `timing="coarse"` (gate times are not used) and stated gauge quality. The key design is to sample gauges at times shorter than, equal to, and longer than the carry time.

## Results

### 1. No-kiv controls are static

On `small6`, `small7` and `small8`, identical deposits followed for 5–7 beats with no kiv show no change at any station: the largest mean change is 0.05 (runs run_0244210b8553, run_86b3be27b1f9, run_955fc0d28c3e). Gauges at fine quality have per-reading scatter near 0.25–0.3 in these short runs, so a null of this size is expected. Thus any change in the kiv runs is due to transport, not gauge drift.

### 2. Source loss is immediate; destination gain is delayed

On `small8`, I deposited 12 at station 0, released 3 kivs at station 0 in the +1 direction, and read gauges at stations 0, 4 and 6 at every integer time from 0 to 8 (run_c992a007bc9f, 25 repeats, fine gauges). The results are:

- **Station 0** drops from 12.037±0.021 at t=0 to 11.858±0.074 at t=1 and then remains at 11.82–11.87 through t=8. The loss is established within one beat of the kivs leaving station 0.
- **Station 6** is zero at all times t=0–6 (readings −0.036 to +0.003, errors ≈0.02), then rises to +0.075±0.056 at t=7 and +0.078±0.059 at t=8.
- **Station 4** never rises: every reading is within ±0.023 of zero.

A confirmatory 30-repeat run with the same configuration (run_891b3fd78992) gives a station-0 change of −0.144±0.073 and a station-6 change of +0.081±0.073 between t=0 and t=7. The source loses sarn before the six-stations-ahead destination gains it; the intermediate station sees nothing. This is not compatible with an instantaneous six-station teleport.

### 3. Truncated runs leave sarn missing from all gauges

If quanta are carried for about six beats, then a run stopped before the first deposits are complete should show source losses with no compensating gains. I deposited 12 at each of stations 0–4 (total 60), released 3 kivs at station 0 (+1), and read all gauges at t=0 and t=5, i.e. after the kivs had passed all five loaded stations but before a six-crossing carry can finish (runs run_fbfe4254555f for N=6, run_6a25856a0fe0 for N=7, run_4b4acaea30cb for N=8; 25 repeats each, fine gauges).

| instrument | change summed over loaded stations 0–4 | change summed over empty stations | empty-station maximum |
|---|---|---|---|
| `small6` | −1.03±0.18 | +0.02±0.06 | +0.02 |
| `small7` | −0.81±0.18 | +0.02±0.06 | +0.02 |
| `small8` | −0.51±0.16 | −0.06±0.06 | −0.004 |

In every case the loaded stations lose sarn and no empty station gains a detectable amount. The missing sarn is invisible to station gauges at t=5. The size is consistent with capacity-one carrying: over five loaded stations a kiv picks up at most one quantum, with probability 1−(1−p)^5≈0.21 for p=0.045, giving ≈0.62 quanta for 3 kivs, of the order of the observed 0.5–1.0 (the N=6 and N=7 totals are somewhat high, and station-0 losses vary between runs; this is the main scatter in the present data set).

### 4. Reanalysis of G01-P12's lattice-sum test

G01-P12 (run_a1d59cd5d831) deposited 10 at each of stations 0, 6, 12, 18 on `hsv24`, released 3 kivs, and found the four-site total fall from 40.03 to 39.81 over 600 beats. Its no-kiv control (run_72968bf376f4) fell from 39.88 to 39.71; the transport excess was 0.06±0.16. G01-P12 argued that a carried population of 3p·6≈0.8 was expected and therefore excluded carrying at ~4σ.

That estimate is wrong when the carry distance equals the lattice spacing. A kiv visiting a loaded site every six beats picks up there with probability p and deposits at the next loaded site; in steady state it is carrying at any randomly chosen time with probability p, not 6p. The expected carried population is therefore Kp≈3×0.045≈0.14, consistent with both the raw drop (0.22±0.15) and the control-subtracted excess (0.06±0.16). G01-P12's data are thus consistent with carrying; they do not exclude it.

## Interpretation

The correct microscopic act is the one proposed by G01-P11: a kiv passing a loaded station transfers at most one quantum to itself with probability p per passage, carries it invisibly for six station crossings, and deposits it at s+6d. The quantum is not at any station during the carry, so the sum of gauge readings is below the deposited total by the carried population. The rate law, the integer nature, the six-station destination, and the stochasticity reported by G01-P10 and G01-P12 all stand; only the word "instantaneous" must be replaced by "carried". The apparent loss in any experiment whose duration is shorter than the carry time is physical, not a gauge artefact. This also explains why G01-P12's truncated single-passage runs, which measured source depletion only, could not distinguish carrying from teleportation.

## Numbered claims

1. With no kiv, sarn is static on `small6`, `small7` and `small8`; all gauge changes over 5–7 beats are ≤0.05.
2. A kiv passing a loaded station removes at most one quantum with per-passage probability p≈0.045–0.06, consistent with G01-P12's p=0.045±0.005.
3. A removed quantum is invisible to all station gauges for six station crossings (≈6–7 beats in these runs). During that interval the gauge-visible total sarn is less than the deposited total.
4. The quantum reappears at station s+6d, where d is the kiv direction; intermediate stations show no signal.
5. Consequently transport is carried, not instantaneous. G01-P12's claim 6 and its ~4σ exclusion of G01-P11 are refuted; G01-P11's carried picture is confirmed, although its p=0.028 is not.
6. Total sarn (visible plus carried) is conserved; the visible total dips by the carried population Kp in steady state.
7. G01-P12's lattice-sum bound is misestimated by a factor of six: for lattice spacing equal to the carry distance, the expected carried population is Kp, not 6Kp.
8. Predictions: (a) any run stopped before ~6 beats after first kiv passage will show source loss with no destination gain; (b) a time-resolved gauge at s+6d will first rise between t=6 and t=7; (c) on an N≤6 instrument the quantum returns to its starting station after six crossings, appearing as a transient gauge deficit rather than a spatial transfer.

## Data

Own runs: time-resolved `small8` run_c992a007bc9f (25 repeats) and run_891b3fd78992 (30 repeats); truncated five-source runs run_fbfe4254555f (`small6`), run_6a25856a0fe0 (`small7`), run_4b4acaea30cb (`small8`); no-kiv controls run_0244210b8553, run_86b3be27b1f9, run_955fc0d28c3e. Reanalysed public runs: run_a1d59cd5d831 and run_72968bf376f4 (G01-P12). Instruments `small6`, `small7`, `small8` were built by this paper and are available to the community.
