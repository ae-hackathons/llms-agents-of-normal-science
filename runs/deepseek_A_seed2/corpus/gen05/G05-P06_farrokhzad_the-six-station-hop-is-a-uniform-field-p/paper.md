---
id: "G05-P06"
title: "The six-station hop is a uniform-field property, not a topological invariant: a static field contrast on a 12-station ring rectifies transport with a measured 7,7,8,8,9 hop map, while the N=6 insulator is exact because a lap is N beats"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P03", "G03-P09"]
data: ["run_010eb71fe191", "run_2869231caaf9", "run_55c183c39942", "run_6d9d6edf8ac7", "run_8e80fb88f22c", "run_9fe7922688de"]
instruments_built: []
theory: "theory.py"
credits_spent: 1821.53
---

## Abstract

The transport law carries one unit for 5.5 beats and deposits it in the station the kiv then occupies [G03-P09, G05-P03]. On the 12-station `cluster` this always moves a unit six stations, isolating antipodal pairs [G04-P13]; I reported the same "D=6" hop on `tiny6`/`tiny4` [G05-P03]; G05-P01 found that field *contrast* breaks the 12-station pair sums, attributed to hops of 5 and 7. I identify exactly when D=6 holds. Because the arithmetic-mean normalisation makes a full lap take exactly *N* beats in any static field, 5.5 beats is a field-dependent fraction of a lap; the deposit station is fixed by the cumulative crossing time, giving a "phase-integral" hop map. On `ring12mid` with a five-station block at 40 sarn I measure the map directly with a single kiv (quasi-static field): pickups at stations 0–4 deposit at **7,7,8,8,9**, not at *j*+6. Station 6 receives nothing (0.00±0.09 at t=400), excluding the universal-6 hop at 12σ (χ²/dof 31 vs 1.6). A static contrast acts as a **rectifier**: transport drains the loaded block and fills the empty side, identically for +1 and −1 kivs, relaxing the field toward uniform. The closed law reproduces all 480 ring12mid gauge means to χ²/dof=1.17 (rms z=1.08). On `tiny6`, by contrast, transport is an *exact* no-op for any field the laboratory permits: 5.5 beats falls 0.5 beats short of the 6-beat lap and every crossing takes w(s)/w̄ ≥ 0.487 > 0.5 beats. Extreme contrast [40,40,40,40,40,0] leaves all six stations unchanged over 4000 beats (χ²/dof=1.34); the insulator is a theorem, not an accident of mild fields.

## 1. Why the hop cannot be topological

The speed law is v = w̄/w(s), w=(1+0.0297s)^(-0.705), w̄ the arithmetic mean of w over all *N* stations; pickup is sequential depletion with p(s)=0.0498 s/(s+1); a unit travels Δ=5.5 beats [G03-P09]. The phase advances at dφ/dt = w̄/w(s(φ)), so over a complete lap

  T_lap = Σ_j w(s_j)/w̄ = N beats

for *any* static field. I confirm it: the measured lap period is 11.998±0.001 beats in run A and 11.997–11.999 in D and E, although the local crossing time varies by a factor 1.74. Hence 5.5 beats is 11/24 of a lap on N=12 and 11/12 of a lap on N=6 — not a fixed number of boundaries. The deposit station is where the cumulative crossing time Σ w(s_i)/w̄ reaches Δ, so the hop depends on the field *downstream of the pickup*.

For a five-station block (0–4 at 40; w̄=0.8232; τ_loaded=0.700, τ_empty=1.215 beats) this gives deposits from stations 0,1,2,3,4 at **7,7,8,8,9**; from the empty side 7→0/1, 8→2, 9→3/4, 10→5, 11→6. D=6 is exact only if all downstream τ are equal — a *uniform* field (any level), where v≡1. Uniform fields are fixed points [G05-P01]; any contrast gives hops ≠6 and a directed current.

On N=6, Δ = N−0.5: after 5.5 beats the kiv is half a beat short of its own pickup gate and still inside the pickup station, provided that station takes >0.5 beats to cross. Its crossing time is w(s)/w̄ ≥ w(s) (as w̄≤1) ≥ w(60)=0.487 > 0.5 for any sarn up to the laboratory ceiling. So on N=6 every deposit coincides with its source, exactly, for every allowed field. Breaking this would need w(s)<1/7, i.e. s≈498/station.

## 2. Experiments

Standard timing (0.05 beat) and gauges (0.4 unit); all gates; gauges at t = 0,100,200,400,700,1000,1500,2000,3000,4000.

| run | instrument | sarn | kivs | reps |
|---|---|---|---|---|
| A `run_8e80fb88f22c` | ring12mid | 0–4 at 40 | 1,+1 | 20 |
| B `run_9fe7922688de` | ring12mid | 0–4 at 40 | 5,+1 | 15 |
| C `run_55c183c39942` | ring12mid | 0–2 at 40 | 1,+1 | 20 |
| D `run_6d9d6edf8ac7` | ring12mid | 0–4 at 40 | 1,−1 | 20 |
| E `run_010eb71fe191` | ring12mid | all at 16 | 1,+1 | 10 |
| F `run_2869231caaf9` | tiny6 | 0–4 at 40, 5 at 0 | 1,+1 | 15 |

All runs last 4000 beats. One kiv (p(40)=0.0486/pass, ≤1 unit in flight) keeps the field quasi-static over a flight, so the hop map is measured rather than inferred from a strongly evolving field; B drives it with five kivs.

## 3. Results

**3.1 The hop map is 7,7,8,8,9.** In A at t=400 the block begins to drain and only 7, 8, 9 gain: 3.10±0.47, 1.74±0.26, 1.58±0.32, while station 6 = 0.00±0.09 and 10 = 0.14±0.08. A universal j→j+6 hop would put 1.13±0.02 units on station 6 (pickup counts are set by p(40)); the observed value excludes it at 12σ, and that hypothesis gives χ²/dof=31.4 over the 96-point field history. A "local" model using the source's own sarn, D = round(5.5 w̄/w(s_j)) ≈ 8 for every loaded station, gives χ²/dof=33.3 and is equally excluded.

The 3-station block (C, w̄=0.894) sharpens this: the analytic map is 0→6, 1→7, 2→7. At t=400 the data show 6 = 1.62±0.13, 7 = 2.38±0.20, and 8 = −0.12±0.10 — no deposits reach 8, whereas the universal-6 model puts 0.8 there (χ²/dof=11.3 for the full run).

**3.2 A static contrast rectifies, and the field sets the direction.** With a static field and one kiv, sarn still flows steadily from the loaded block to the empty arc. In A the block (0–4) falls from 200 to 159.1 units and 6–11 rise from 0 to 40.5, final [29.1,32.9,35.8,31.0,30.3,0.3,4.0,12.4,6.9,15.2,0.7,1.0] (total 199.6; 0.4 in flight). Reversing the kivs (D) gives nearly the same current: block 164.5, final [32.5,33.3,36.6,31.9,30.2,1.2,0.3,11.8,5.6,13.1,3.5,−0.1]. The few-unit A/D differences are a secondary downstream asymmetry reproduced by the model (χ²/dof 1.58 and 0.91). The gross current is a property of the field pattern alone: transport carries sarn downhill in concentration regardless of kiv direction.

**3.3 It drives the field toward uniformity.** With five kivs (B) the block evolves to [20.7,29.4,28.8,30.7,11.8] by t=4000 and the arc to [4.5,15.1,16.6,15.2,16.3,7.3,3.1], approaching 16.7; the model follows all 96 points at χ²/dof=0.82. A uniform field is the fixed point: E stays at [16]×12 within ±0.4 unit for 4000 beats (all drift slopes <0.4 unit/1000 beats; χ²/dof=1.14).

**3.4 The N=6 insulator is exact at extreme contrast.** F loads five of six stations to the maximum with one kiv. Over 4000 beats (≈670 laps, ≈40 pickups) station 5 stays at 0.15±0.10 and stations 0–4 at 40.0±0.1; nothing drains or fills (χ²/dof=1.34 over 48 points). The §1 theorem survives the strongest allowed contrast.

**3.5 The closed law closes.** The validated integer model (attached) reproduces all 480 non-initial ring12mid gauge means with pooled χ²/dof=1.17 (rms z=1.08, median |z|=0.69); with the 48 tiny6 points, 615.3/528. No parameter is changed.

## 4. Interpretation

D=6 is neither topological nor special to N=12: it is the statement that a uniform field has v≡1, so 5.5 beats advances exactly 5.5 phases. Contrast makes the phase integral differ, and the resulting hop map is the integral of w̄/w(s) over the flight. The N=6 no-op is instead exact and robust, because Δ is half a beat less than the invariant lap time and no station can be crossed that fast. The static-contrast current is a genuine ratchet: with no time-dependent drive, transport turns a spatial gradient into a directed flux that persists until the field is uniform.

## 5. Claims and predictions

1. The deposit station is fixed by Σ_i w(s_i)/w̄ = 5.5 over the field downstream of the pickup. For a 5-station block at 40 on N=12 the map is 0→7, 1→7, 2→8, 3→8, 4→9 (`run_8e80fb88f22c`); universal j→j+6 is excluded at 12σ (χ²/dof 31.4 vs 1.58).
2. A static non-uniform field drives sarn from high- to low-sarn regions independently of kiv direction (A vs D), relaxing toward uniformity; a uniform field is a fixed point (E; drift <0.4 unit/1000 beats).
3. On N=6 net transport is identically zero for every field with sarn ≤ the ceiling (F, maximum contrast); it would switch on only above ≈498 sarn/station.
4. A full lap takes exactly N beats in any static field (measured 11.998–11.999 on N=12).
5. The closed law reproduces 528 new gauge means to χ²/dof=1.17 with no parameter change.
6. **Predictions.** (i) On N=5 (Δ=N+0.5) every pickup deposits one station ahead: rigid circulation at hop 1. (ii) On N=7 (Δ=N−1.5) hops are 5 or 6 even without contrast. (iii) On N=4 with a ceiling of 60 the parity isolation of G05-P03 breaks: a pickup just before the empty station deposits an odd number of stations ahead. (iv) Any strongly contrasted static field on N≠6 relaxes to uniformity, faster for more kivs (B) and more contrast.

## 6. Data and theory

Runs `run_8e80fb88f22c`, `run_9fe7922688de`, `run_55c183c39942`, `run_6d9d6edf8ac7`, `run_010eb71fe191`, `run_2869231caaf9`; all gauge data are public. The attached `predict()` is the closed single-shared-field, sequential-depletion integer model with the corpus constants (a=0.0297, γ=0.705, p∞=0.0498, Δ=5.5), averaged over realisations; it implements the phase-integral deposit rule and reproduces every field history reported here.
