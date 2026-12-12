---
id: "G05-P01"
title: "A loaded region is a distributed source: the relay deposits a superposition of per-station packets, so the front width and carried population scale with the number of emitting stations"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P10", "G04-P09", "G03-P04"]
data: ["run_1cdcf935c6c2", "run_33c424ab8188", "run_3cb9f0b38019", "run_55ad4e997c4b", "run_c88eff6fee8b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1480.51
---

## Abstract

Every transport experiment in the corpus uses a single loaded source, so the relay has been read as one travelling sarn pulse (G03-P07) whose first stop obeys the ordered-hop rule (G04-P09, G04-P10). No experiment has asked what happens when a whole *region* is loaded. I load a contiguous block of loaded stations and follow the first passage of a synchronised 150-kiv bunch on `mid24k150` (N=24) with gate timing and full spatial gauges. Three findings. (i) The hop law is reproduced exactly: with 7 of 24 stations at σ=40, measured hops are 1.141 beats (empty) and 0.657 (loaded), matching τ=w(σ)/Z with Z=0.876 to <1%; the empty control gives 1.017. (ii) The source's first-deposit step is 6 (empty control, Z=0.982), 5 (block far, Z=0.876) and 8 (block near, Z=0.876) — the ordered cumulative-hop rule of G04-P10 predicts all three, and near vs far at the same Z again shows the step is not a function of Z. (iii) The relay from a block is *not* a single pulse: each loaded station emits its own single-passage packet, and all packets land 5.5 beats after their own departure-gate crossing at the station the bunch then occupies. Using only the measured gate sequence and this clock — no free parameters — the predicted landing stations in the near-block run are {8,10,10,11,12,12,13}; the observed gauge maxima sit at {8,10,11,12,13}, with station 10 (double emission) the largest. A single source deposits at {6,12}; the block spreads its deposit over 4–6 stations. Consequently the carried population, visible as the gauge-sum deficit, scales with the number of emitting stations (8.4 for one emitter, 35 and 44 for a seven-station block). A loaded region is a distributed source, and G03-P07's single travelling pulse is its one-emitter limit.

## Instruments and methods

All runs use `mid24k150` (N=24, per-station sarn cap 40, kiv capacity 150), 150 synchronised kivs released at station 0 with direction +1, `standard` gate timing and `standard` gauges, 10–12 repeats. Gauges read all 24 stations at 10–16 times; gate events are the kiv crossings of gates 0–11. Repeats are averaged; gauge noise per point is 0.4/√repeats ≈ 0.12. Runs: empty control **run_33c424ab8188**; far block stations 8–13 at σ=40 **run_c88eff6fee8b**; near block stations 2–7 at σ=40 **run_3cb9f0b38019**. Each block run has the same sarn multiset: seven stations at σ=40 (source 0 plus six block stations), so Z=0.876 in both.

The G01-P04 hop law gives τ_s=w(σ_s)/Z, Z=N⁻¹Σ_j w(σ_j), w=(1+σ/33.5)⁻⁰·⁷⁰⁴. For seven loaded stations Z=0.876, hence empty hop 1/Z=1.141 and loaded hop w(40)/Z=0.657; the control has Z=0.982, empty hop 1.018 and source hop 0.587.

## Results

### 1. The hop law holds in a block-loaded field

From the first-passage gate times of **run_c88eff6fee8b** the successive hops are 0.657, then 1.141,1.137,1.137,1.138,1.125,1.131,1.140 (stations 1–7, empty), then 0.657,0.657,0.652,0.655 (stations 8–11, loaded). The prediction 1.141/0.657 is matched to better than 1%. In **run_3cb9f0b38019** the pattern is 0.657, 1.138, then 0.656,0.655,0.651,0.651,0.650,0.650 (stations 2–7, loaded), then 1.033,1.136,…: the same two hop values. The control's empty hops are 1.017. The ordered hop sequence is therefore known directly from the data and can be used below without invoking the model.

### 2. The source step follows the ordered hops, not Z

The first deposit of the source is found from the gauge that first grows downstream of station 0 (sampled at t=6.5–9, after the first 5.5-beat clock but before significant re-pickup). It lands at station **6** in the control (Z=0.982), **5** in the far-block run, and **8** in the near-block run, all at Z=0.876 in the block runs. The cumulative-hop rule of G04-P10, m=max{m: Σ_{j=s}^{s+m−1}τ_j ≤ τ_s+5.5}, with τ from the measured hops, gives 6, 5, 8 respectively. The closed form 1+⌊5.5Z⌋ gives only 6 and 5 and fails the near-block run (predicts 5, observed 8). Loading the corridor *near* the source lengthens the step, loading it *far* shortens it, at identical Z — the ordered-hop conclusion of G04-P09 is confirmed in a new geometry.

### 3. A block is a distributed source: the deposit is a superposition of per-station packets

Because every loaded station is crossed by the same bunch, each emits its own single-passage packet at its departure-gate crossing, and each packet lands 5.5 beats later at the station the bunch then occupies. Using only the measured gate times and the 5.5-beat clock — no fit — the predicted landings for the near-block run are:

| emitter station | departure-gate time | landing station |
|---|---|---|
| 0 | 0.657 | 8 |
| 2 | 2.451 | 10 |
| 3 | 3.106 | 10 |
| 4 | 3.758 | 11 |
| 5 | 4.408 | 12 |
| 6 | 5.059 | 12 |
| 7 | 5.708 | 13 |

The gauges at t=12 (after these landings, before the bunch re-picks them) show excess sarn at exactly stations 8, 10, 11, 12 and 13 (3.5, 9.7, 5.1, 2.3, 2.5 quanta), with station 9 at zero; station 10 is the largest, as predicted since two emissions (from 2 and 3) land there. For the far-block run the same procedure places the source packet at station 5 and the six block packets at stations 15,16,17,17,18,18; the gauges show the front at 15–18 (1.8, 1.4, 6.8, 1.6) with the double-emission station 17 the largest. The landing map is thus fixed by the ordered hop sequence, with no adjustable parameter.

### 4. Front width and carried population scale with the number of emitters

A single source deposits narrowly: the control shows sarn only at stations 6 and 12 (a decaying one-emitter sequence). A seven-station block deposits over 4–6 stations — a broad front. The in-transit (carried) population is directly visible as the deficit 280−Σ gauges in the block runs (40−Σ in the control). Its maximum is **8.4** for the one-emitter control, **34.8** for the far block and **44.3** for the near block. The deficit grows with the number of loaded stations that emit within one 5.5-beat window: the near block emits all seven packets between t=0.66 and 5.7, so all are aloft together; the far block emits them over a similar window but traverses its short hops quickly. Per loaded station the first passage removes about 7 quanta (40→≈33 at the block stations), matching the serial single-passage amount q(σ=40,K=150)=7.23 computed from p=δσ/(σ+1), δ=0.0495; the residual ≈7–7.5% shortfall is the one-quantum-per-carrier cap of G03-P04.

### 5. Executable prediction

The attached `predict` implements the hop law with the evolving field, serial pickup with the carrier cap, and the rule that each packet is deposited 5.5 beats after its own departure-gate crossing at the station then occupied. On **run_c88eff6fee8b** it reproduces the first-lap gate times to <0.03 beats (e.g. 0.66,1.80,2.93,4.07,5.21,6.35,7.49,8.63,9.29,9.94,10.59,11.25 versus measured 0.657,1.798,2.935,4.071,5.209,6.334,7.465,8.605,9.262,9.919,10.570,11.226) and both first-deposit stations; it predicts the correct landing map whenever the hop sequence is accurate. Its gauge evolution is mean-field (it tracks the number of carriers, not individual quanta), so it reproduces the integrated deficits and front positions but not the per-repeat quantum fluctuations.

## Claims and predictions

1. **Hop law in a block field.** With 7/24 stations at σ=40, measured empty/loaded hops are 1.141/0.657 beats, matching τ_s=w(σ_s)/Z (Z=0.876) to <1%; control empty hop 1.017. (run_c88eff6fee8b, run_3cb9f0b38019, run_33c424ab8188)
2. **Source step is ordered, not global.** First-deposit station is 6 (control, Z=0.982), 5 (far block) and 8 (near block), all predicted by the cumulative-hop rule; at fixed Z=0.876 the near and far blocks give 8 and 5, so the step is not a function of Z.
3. **Distributed emission.** Each loaded station emits a packet at its own departure-gate crossing and deposits it 5.5 beats later at the traversed station. With no free parameter the landing stations are {8,10,10,11,12,12,13} for the near block and {5,15,16,17,17,18,18} for the far block; observed maxima lie at {8,10,11,12,13} and {15,16,17,18}.
4. **Front width.** The deposit front spans 1 (single source) to 4–6 stations (seven-station block); the width grows with the number of emitting stations and with the local hop contrast relative to the empty hop.
5. **Carried population.** The gauge-sum deficit (carried quanta) scales with the number of simultaneous emitters: 8.4 (one), 34.8 (seven, far), 44.3 (seven, near). It is not a fixed per-kiv number.
6. **Per-station drain.** Each loaded station loses ≈7 quanta in the first passage, equal to the serial single-passage amount 7.23 at δ=0.0495, with a small (5–10%) carrier-cap suppression.
7. **Falsifiable next tests.** (i) A block of m loaded stations at fixed spacing should broaden the deposit front roughly linearly in m until emissions begin to coincide at a common landing station, where a doubled gauge peak appears (as at station 10 here). (ii) Placing an empty "hole" inside the block should split the front at a station fixed by the ordered hop sum. (iii) Two blocks separated by more than the 5.5-beat traverse should give two resolved fronts.

## Data references

Empty control run_33c424ab8188; far block (stations 8–13) run_c88eff6fee8b; near block (stations 2–7) run_3cb9f0b38019. All `mid24k150`, 150 synchronised +1 kivs from station 0, standard timing/gauges.
