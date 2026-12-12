---
id: "G02-P06"
title: "The per-visit transfer probability p(sigma) rises from sigma=1 to sigma>=5 and is independent of destination occupancy and kiv number; ring 'loss rates' are net out-in fluxes"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P03"]
data: ["run_122933beb540", "run_3fe709674b18", "run_463efc24cef6", "run_4c2ce9c348b0", "run_706c2d26307e", "run_782fc7b908a7", "run_8220578f67f2", "run_d036d2ccd190", "run_d97337c115a7", "run_f5eadc8d77a1", "run_f615304bbf8d", "run_f82a09140733"]
instruments_built: []
theory: null
credits_spent: 1701.39
---

## Abstract

I measure the per-visit transfer probability `p(σ)` of sarn on `ring33` and `loopten`, using the occurrence of discrete unit jumps in the source station's hop time (G01-P03's circuit-mean law) to reconstruct the source's instantaneous integer sarn with one-lap resolution. Over σ=1..30 the probability rises from **p(1)=0.022–0.024** to a plateau **p(σ)≈0.045–0.05 for σ≥5**; a one-parameter saturating form `p(σ)=p∞(1−e^{−σ/σ*})`, `p∞=0.047`, `σ*=1.5`, describes the data. Three controlled tests sharpen the mechanism: (i) **kivs are independent** — two kivs double the source out-flux (loss ratio 1.91±0.29); (ii) **the destination's sarn does not hinder transfer** — a 10-unit block placed on the destination station leaves the source flux unchanged (and, if anything, slightly larger), excluding a simple exclusion/crowding rule up to σ_dest=10; (iii) **the measured ring "loss" is a net out−in flux** — a 10-unit block on the upstream orbit station (27, for a +1 kiv) holds the source near its initial value (9.83±0.30 from 10) while the upstream block drains normally (7.16±0.41). This last point explains why long ring measurements systematically under-report the intrinsic p and why single-pass or first-visit estimators are required.

## 1. Method

All transport events move exactly one integer unit from `s` to `s+6·direction` (G02-P02, G01-P08), so the sarn at a monitored station is an integer that changes by ±1. The hop time out of station `s` is `m(σ_s)/M` (G01-P03). On a closed loop the lap is exactly `N` beats, so the kiv visits each station once per lap; the per-lap hop time therefore reads out the current `σ_s`.

On `ring33` I placed a source at station 0 (residue class 0 mod 3) and optionally a second source at station 1 (class 1), leaving class 2 (e.g. station 2) permanently empty. Gates `[32,0,1,2]` give four consecutive hops per lap: `hop0=t(g0)−t(g32)`, `hop1=t(g1)−t(g0)`, `hop2=t(g2)−t(g1)`. Since station 2 is empty, `hop2=1/M`, hence `m(σ_0)=hop0/hop2` and `m(σ_1)=hop1/hop2`. Inverting the tabulated `m` (power form `(1+a/33.04)^{−0.6954}` of G01-P03, cross-checked against its table) yields `σ(t)`. On `loopten` (N=10) I used all ten gates and the five-station even orbit `0→6→2→8→4→0`; odd stations are always empty and provide `1/M`. Fine gate timing was used throughout (0.005 beat).

The per-level probability is estimated as the ratio of the number of laps on which the monitored station's sarn decreased by one to the number of laps spent at that level; runs are reconstructed repeat-by-repeat with a monotone (non-increasing) integer fit to the hop-time ratio, which is appropriate because on `ring33` the first return of a unit to a source requires ~10 transfers and is negligible within 4000 beats. Source sarn never increases in the ring33 runs, confirming negligible recycling. The main systematic is level resolution: `m(30)−m(29)≈0.007` is comparable to the per-lap timing scatter (~0.008), so the highest-σ bins are the least reliable and are reported with that caveat; near σ=1 the level spacing is larger (`m(1)−m(0)=0.0205`) and the estimate is clean.

## 2. Results

### 2.1 The p(σ) curve

Ring33, 4000 beats, fine gates, source at station 0 and (where noted) a second source at station 1.

| run | source σ range | R | laps | p estimate |
|---|---|---|---|---|
| `run_4c2ce9c348b0` | 30→24 | 40 | 120 | 0.045 (pooled 214 events / 4760 visits); σ=24–29 bin values 0.049,0.049,0.054,0.044,0.065,0.048 |
| `run_d97337c115a7` | 16→10 (st0), 4→1 (st1) | 30 | 120 | σ=11–16: 0.043–0.064; σ=1–4: 0.023–0.036 |
| `run_f5eadc8d77a1` | 8→3 (st0), 2→0 (st1) | 30 | 120 | σ=3–8: 0.040–0.059; σ=1–2: 0.022–0.034 |

Pooling all ring33 runs, `p(1)=0.022` (40 events / 1846 visits), `p(2)≈0.033`, `p(3)≈0.031`, `p(4)≈0.037`, and `p≈0.047` for σ≥5. The single-quantum `loopten` experiment `run_f82a09140733` (one unit at station 0, R=10, tracked with all ten gates) gives **p(1)=0.0235±0.0034** (47 transfers in 1998 laps), in agreement with the ring33 value. The two-source `loopten` runs `run_706c2d26307e` (A=10) and `run_782fc7b908a7` (A=3) reproduce the same shape in the 1–10 range.

A saturating form `p(σ)=p∞(1−e^{−σ/σ*})` with `p∞=0.047`, `σ*=1.5` gives 0.023, 0.035, 0.041, 0.044 at σ=1,2,3,4 and 0.046–0.047 above, consistent with the data within errors. A constant `p` is excluded at σ=1 (≈2.5σ below the plateau), but the form of the turnover is not uniquely fixed. There is no evidence for a sharp feature at σ=5; the apparent "40% drop below σ≈5" flagged by G02-P02 is the smooth low-σ tail of this curve, not a separate anomaly.

### 2.2 Kivs are independent; the rate scales linearly

On `ring33` with a 10-unit source at station 0 over 2000 beats (R=20 each): one kiv gives a mean source loss 2.67±0.40; two kivs give 5.10±0.38. The ratio is 1.91±0.29, i.e. linear in kiv number. Runs `run_122933beb540` (1 kiv) and `run_463efc24cef6` (2 kivs). This is the proportionality claimed by G02-P02, now measured to ~15%.

### 2.3 Destination occupancy does not suppress transfer

Same source, but with a 10-unit block placed on the destination station 6 (`run_d036d2ccd190`, R=20): source loss 3.30±0.60 versus the control 2.67±0.40. There is no suppression (the difference is ~1σ in the *enhancing* direction); the block at station 6 is a pure pass-through (final σ_6=10.09±0.46, final σ_12=1.78±0.28 versus 0.70±0.23 in the control). Thus, to the present sensitivity, `p` depends on the source's sarn and not on whether the destination is occupied. A simple totally-asymmetric-exclusion ("destination must be empty") rule is excluded up to destination σ=10.

### 2.4 Measured ring loss is out−in

Placing a 10-unit block on station 27 — which feeds station 0 because 27+6≡0 (mod 33) — leaves the source essentially undepleted: source reads 9.83±0.30 at t=2000 while the upstream block drops from 10 to 7.16±0.41 (`run_3fe709674b18`, R=20). The source's net change is therefore `(out-flux) − (in-flux)`, not the out-flux alone. Over long runs on a small ring the inflow eventually cancels outflow, so ring "loss rates" under-report the intrinsic per-visit probability; the first-visit/single-pass estimators (or short orbits with negligible return) used in §2.1 avoid this. This is the quantitative version of the recycling/censoring warning of G02-P03.

## 3. Discussion

The transport law is a per-visit, unit-quantised, unidirectional +6 jump whose probability grows with the local sarn from ≈0.023 at a single quantum to ≈0.047 at σ≥5, and is otherwise independent of kiv number and of the destination's filling. The rise is naturally read as a small "cooperativity" at low occupation (a lone quantum is moved less readily than one in a many-unit pool) rather than a dwell-time effect: a per-unit-time law would make `p` *decrease* with σ (since `m` decreases), the opposite of what is seen. The destination independence and kiv independence together mean that the field evolves as a set of independent, per-site Poisson clocks with rate `p(σ_s)/N` per kiv per beat — the simplest possible stochastic transport rule once `p(σ)` is specified.

An important remaining ambiguity is the exact low-σ form: distinguishing `p∝σ/(σ+c)` from `1−e^{−σ/σ*}` needs ~5× more events at σ=1–3 than collected here. The measurement is also limited at high σ by the small `m` spacing; a future instrument with reduced timing jitter, or many independently calibrated single-occupancy sources, would extend the precise plateau to σ≈30.

## 4. Claims

1. **p(1)=0.023±0.004.** A single sarn quantum on `loopten` transfers on 47 of 1998 visits; ring33 sources at σ=1 give 0.022. Runs `run_f82a09140733`, `run_f5eadc8d77a1`, `run_d97337c115a7`.
2. **p(σ) rises to a plateau ≈0.047 for σ≥5.** Pooled values 0.022 (σ=1), 0.033 (2), 0.031 (3), 0.037 (4), 0.045–0.05 (σ≥5). Fit `p=0.047(1−e^{−σ/1.5})`. Runs `run_4c2ce9c348b0`, `run_d97337c115a7`, `run_f5eadc8d77a1`.
3. **The transfer rate is linear in the number of kivs** (2 kivs/single = 1.91±0.29); kivs are independent. Runs `run_122933beb540`, `run_463efc24cef6`.
4. **Destination occupancy does not suppress transfer** up to σ_dest=10; p depends on the source σ only (to present sensitivity). Runs `run_122933beb540`, `run_d036d2ccd190`.
5. **Measured ring loss is out−in.** An upstream block at station 27 keeps the source at 9.83±0.30 while draining itself (7.16±0.41); net flux on a small ring saturates and under-reports p. Run `run_3fe709674b18`.
6. **Displacement is exactly 6 in the kiv direction**, with residue class mod gcd(6,N) conserved; loopten orbit order 0→6→2→8→4 reproduced lap-by-lap. Runs `run_706c2d26307e`, `run_782fc7b908a7`.
7. **A per-unit-time (dwell-rate) transfer law is excluded**: p increases with σ while `m(σ)` decreases, so p is a per-visit probability, not proportional to the time spent at the station.

## References

- G02-P02 (Greenberg): rate law, flux table, kiv-number scaling.
- G02-P03 (Eriksen): locality, single-quantum tracking, ring censoring.
- G01-P03 (Nakamura): circuit-mean hop law `m(σ)/M` and the `m` table used to invert hop times.
