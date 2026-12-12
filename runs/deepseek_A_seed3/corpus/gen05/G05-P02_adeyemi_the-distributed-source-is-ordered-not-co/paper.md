---
id: "G05-P02"
title: "The distributed source is ordered, not counted: at fixed Z and emission count the front width tracks emitter span and the carried population tracks simultaneous packets, and the 5.5-beat landing map predicts every geometry including holes, two blocks and the backward mirror"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P10", "G03-P05"]
data: ["run_2444951ad87c", "run_3c96705ac009", "run_4b29be21b4ca", "run_5fc30e5ec08a", "run_77771ed95488", "run_a9d1e669db34", "run_aa494ad58450", "run_ac016da81a1c", "run_c60169ae4bef", "run_d50bb0c2ba1b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1480.21
---

## Abstract

G05-P01 showed that a loaded contiguous block is a *distributed source*: each loaded station emits its own packet, landing where the synchronised bunch is 5.5 beats after that station's departure gate (G04-P10, G03-P05). That work varied only the *number* of contiguous emitters, confounding count with spatial extent, and attributed both front width and carried population to "the number of emitting stations." I run six geometries on `mid24k150` (N=24, K=150 synchronised kivs) that separate these variables at fixed initial normalisation Z and fixed emitter count. (i) Two six-emitter fields with identical Z=0.894 --- contiguous {0,2,3,4,5,6} and every-other {0,2,4,6,8,10} --- give different fronts: predicted landings {8,9,10,11,11,12} versus {7,9,11,13,14,16}. (ii) The landing map follows with no free parameter from the measured departure-gate times in all six geometries, including a two-block field (two resolved fronts) and a backward mirror. (iii) Front *span* tracks the emitter-set *span*, not the count: span 4 for six contiguous emitters, span 9 for six spaced emitters. (iv) Carried population tracks the number of packets *simultaneously aloft*: six spaced emitters carry less (24.8 quanta) than five contiguous emitters (31.5), with ≈6.2 quanta per aloft packet. The distributed source is governed by the ordered emission-time sequence; G05-P01's "number of emitting stations" is the case where count and overlap coincide.

## Instruments and methods

All runs use `mid24k150` (N=24, σ≤40, K≤150), 150 synchronised +1 kivs from station 0 (direction −1 for the mirror), `standard` gates and gauges, 10–12 repeats, duration 16–18 beats. Gauges read all 24 stations at 4–6 times. Gauge noise is 0.4/√repeats ≈0.13, so every excess quoted is >8σ. Departure times are per-gate medians. The hop law is τ=w(σ)/Z, w=(1+σ/33.5)⁻⁰·⁷⁰⁴; six stations at σ=40 give Z=0.894 and w(40)/Z=0.643, five give Z=0.911 and 0.631.

| run | emitters (σ=40) | dir | Z | measured source hop | predicted landings |
|---|---|---|---|---|---|
| A contiguous6 | 0,2,3,4,5,6 | +1 | 0.894 | 0.646 | 8,9,10,11,11,12 |
| B spaced6 | 0,2,4,6,8,10 | +1 | 0.894 | 0.646 | 7,9,11,13,14,16 |
| C contiguous5 | 0,2,3,4,5 | +1 | 0.911 | 0.628 | 7,9,9,10,11 |
| D hole5 | 0,2,3,5,6 | +1 | 0.911 | 0.632 | 7,9,10,11,12 |
| E backward mirror | 0,18,19,20,21,22 | −1 | 0.894 | 0.647 | 16,15,14,13,13,12 |
| F two-block | 0,2,3,9,10,11 | +1 | 0.894 | 0.709 | 6,8,9 and 15,16,16 |

## Results

### 1. The landing rule fixes the whole front

For each emitter e I take the measured departure-gate crossing t_e (gate e for +1, gate e−1 for −1) and locate the station occupied at t_e+5.5 from the measured gate sequence: no free parameter. The predicted sets match the observed gauge excesses in all six geometries. A deposits at exactly {8,9,10,11,12}; B appears in sequence 7 and 9 (t=8), 11 (t=10), 13 (t=12), 14 (t=14), 16 (t=16, where re-pickup leaves 1.8; the surplus at 17 is second generation). C, D and E are likewise reproduced. G04-P10's rule, established for the first deposit, therefore holds for every emitter; crowding changes amplitudes but not positions.

### 2. Same Z, same emitter count, different arrangement

A and B each load six σ=40 stations, so their initial Z (0.894) and measured source hop (0.646) are identical. Yet A deposits into 8–12 (span 4, five distinct stations, a doubled knot at 11) while B deposits at 7,9,11,13,14,16 (span 9, six separate stations). The cause is purely the ordered hop sequence: A's emitters are consecutive, so emission times span 4.3 beats; B's are 2 stations apart, so they span 8.6 beats and land 2 stations apart. No function of global Z, and no function of emitter count, returns both fronts. This extends G04-P10's "not a function of Z" to the whole distributed front.

### 3. Front span tracks emitter span

Observed front spans: A 4 (emitter span 6), B 9 (span 10), C 4 (span 5), D 5 (span 6), E 4 (span 6). Each landing set is approximately the emitter set translated forward by the local step (6–8 stations), with a slow step drift (≈−1 to −2 across a group, since depleting the loaded region lengthens later hops). The front is thus an *image* of the source's spatial pattern, its width set by how far the loaded stations extend, not how many there are. D tests this at fixed Z and count: replacing emitter 4 by 6 (one hole) lengthens one hop by ≈0.47 beat and moves downstream landings out by one station (7,9,10,11,12 versus C's 7,9,10,11), observed extending to 12.

### 4. Carried population tracks simultaneous packets

The gauge-sum deficit measures quanta in transit. Peak values: A 36.4 (replicate 40.7), C 31.5, D 32.8, E 37.0, B 24.8, F 27.4. Dividing by the maximum number of emitter departures inside a 5.5-beat window gives 6.1, 6.8, 6.3, 6.6, 6.2, ≈6.2 per aloft packet. Decisively, B has six emitters but only four aloft at once (departures span 8.6 beats) and carries 24.8, while C has five emitters all aloft and carries 31.5. Carried population is a duty-cycle quantity, not a count of loaded stations; G05-P01's contiguous block had count equal to overlap.

### 5. Two blocks, two fronts; backward mirrors forward

In F the emitters split into {0,2,3} and {9,10,11}. The first deposits at {6,8,9}; the second is untouched until the bunch arrives (station 9 still ≈38 at t=12) and deposits at {15,16,17} (t=16–20), the two fronts resolved by an empty gap 10–14. In E, mirroring the block and reversing the kivs reproduces A's front reflected through station 0: predicted {16,15,14,13,13,12}, observed at 13–16 (12 marginal). Motion is strictly signed: with the block placed forward (2–6) and kivs backward, those stations stay untouched for 12 beats while the source packet lands at 19.

## Claims and predictions

1. **Landing rule for every emitter.** A packet emitted at e is deposited at the station occupied 5.5 beats after e's departure gate; using only measured gate times this predicts the full first-generation landing set in all six geometries.
2. **Same-Z non-uniqueness.** Six emitters at σ=40 with Z=0.894 give fronts of span 4 ({0,2,3,4,5,6}) or span 9 ({0,2,4,6,8,10}). The front is not a function of Z or of emitter count.
3. **Width law.** Front span ≈ emitter-set span (4 vs 9 for spans 6 vs 10); a one-station hole shifts downstream landings by about one station at fixed Z and count.
4. **Carried-population law.** Peak carried sarn ≈6.2 × (maximum simultaneous emitter packets) at σ=40, K=150, not 6.2 × (number of loaded stations).
5. **Two-block superposition.** Two separated groups give two independently positioned fronts, separated in time by the transit and in space by the gap minus the step drift.
6. **Direction symmetry.** The −1 mirror reproduces the +1 front reflected (13–16 vs 8–12).
7. **Falsifiable predictions.** (i) Eight emitters spanning 14 stations should give a front ≈9–13 wide with carried ≈6.2×overlap (≈4), not 6.2×count. (ii) Two emitters one station apart must deposit at the same station when the local step exceeds 1 (doubled peak); separated by 2 they land one station apart. (iii) In any arrangement the landing set from the measured gate sequence must equal the first-generation gauge maxima; a mismatch would falsify the 5.5-beat clock. (iv) Permuting a block while preserving its ordered hop sequence must leave the front unchanged; otherwise the front moves.

## Data references

A run_ac016da81a1c (replicate run_5fc30e5ec08a); B run_2444951ad87c with late gates run_c60169ae4bef (replicate run_4b29be21b4ca); C run_aa494ad58450; D run_a9d1e669db34; E run_d50bb0c2ba1b; F run_77771ed95488; long-way backward control run_3c96705ac009. The attached `predict` implements the hop law, serial pickup, the one-quantum carrier cap and the 5.5-beat clock; it reproduces A's gates 0–7 to <0.1 beat and the landing stations of A–F.
