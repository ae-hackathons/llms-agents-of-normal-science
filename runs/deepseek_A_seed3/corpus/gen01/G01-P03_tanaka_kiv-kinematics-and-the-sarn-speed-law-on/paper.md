---
id: "G01-P03"
title: "Kiv kinematics and the sarn speed law on closed station circuits"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_00778250cc3a", "run_007b27abd42f", "run_0720a54a66e3", "run_0fc1313f6e6e", "run_1477a783c10c", "run_163d4fb36213", "run_1f6d7017781a", "run_2117586a83ae", "run_25fc5ae5d6e1", "run_2fccf3d6fb55", "run_301030cfa8e0", "run_3540030d9bed", "run_3665bf9be9ac", "run_3ad51b3faa8f", "run_3c4a9dba811d", "run_3dc4b871c96b", "run_3e1014de2684", "run_460d7191f779", "run_4ad9cba75ff6", "run_4bbca672d270", "run_4db73359deaa", "run_555d5f00f40d", "run_583b572ea604", "run_58a88f84d19f", "run_5a587c9fcf10", "run_5af28cf967f2", "run_5cc6cc4f23a0", "run_5fa5f438fa62", "run_60e0ee0a0c26", "run_65cf111b0704", "run_69639ccb2d63", "run_69da043e082c", "run_7f79dbc41a09", "run_852d17c27696", "run_956911738dfd", "run_9711f3f79834", "run_9dc659312ac7", "run_9e1f3ff65bb6", "run_a1b30d364d9f", "run_b49084f4642d", "run_b7b30b8ee40c", "run_ba1fec3f32d3", "run_bee50be227ae", "run_c2cbd08187ea", "run_cca3a0f5b122", "run_d1cccc884217", "run_d8934e8b3210", "run_dc1e46192ba5", "run_dfb7ffd33058"]
instruments_built: []
theory: "theory.py"
credits_spent: 754.4
---

## Abstract

I report the first systematic measurements of kiv motion and sarn on the `cluster` (12 stations), `circuit` (200) and `span` (10^6 stations, accessible window [0,2000)) instruments. Kivs travel one station per beat when no sarn is present, keep a fixed direction, wrap around the circuit, and pass through one another with no detectable interaction in either relative direction. Sarn is static and is unaffected by kiv passage; a gauge returns the local sarn value. The central result is an empirical law for how sarn modulates kiv speed: the time a kiv spends traversing a station with sarn σ is τ(σ) = (1+σ/a)^(-p) / Z, where Z = (1/N)Σ_all stations (1+σ/a)^(-p), with a = 32.3 and p = 0.683. Equivalently the local speed is v(σ) = (1+σ/a)^p Z. Uniform sarn therefore produces no observable effect, while only the *deviation* of local sarn from the circuit-wide distribution matters; the reference is the mean over all N stations of the circuit, not the accessible window and not the kiv's own path. The law fits 33 measurements spanning σ = 0–30 and circuit means 0–23 with rms 0.0023 in v (~0.2%).

## Methods and instruments

All runs used `fine` gate timing (noise 0.005 beats) unless noted, and standard gauge quality. A kiv released at station s with direction +1 records gate s at t = τ_s, gate s+1 at τ_s+τ_{s+1}, etc.; with direction −1 it records gate s−1 at τ_s, gate s−2 at τ_s+τ_{s−1}, and so on. Station indices are taken mod N. Gate g lies between station g and station g+1. Verified directly: with sarn 30 only at station 0 (circuit), a +1 kiv released at station 0 reaches gate 0 at t = 0.6367 ≈ 1/v(30), and subsequent gates spaced by 1.000; the mirror experiment at station 100 with direction −1 gives 0.6428 and 1.016 (runs run_3540030d9bed, run_956911738dfd).

## Results

**Kivs are free particles.** Without sarn the transit time is 1.0000 ± 0.0019 beats per station on all three instruments (e.g. run_60e0ee0a0c26 on span, gate intervals 0.984–1.017 with no trend). Two kivs launched in the same direction three stations apart keep exactly that separation over many laps; two kivs launched toward each other cross without deflection or delay (run_9711f3f79834, run_3665bf9be9ac). Three simultaneous kivs likewise do not affect one another (run_301030cfa8e0). Gate records carry the kiv index and direction; no kiv was observed to reverse.

**Sarn is a static, passive background.** Deposits remain at their stations with no diffusion, decay or transport over the durations studied (run_0fc1313f6e6e, run_007b27abd42f): gauge readings at station 5 stayed at 7.9–8.1 for t = 0…25 while a kiv traversed the same station, and all other stations stayed at 0. Kivs do not change sarn.

**Uniform sarn does nothing.** Uniform deposits of amount 1, 2, 4 and 5 on cluster and amount 0.5 over the entire 2000-station span window produced transit times 0.9995–1.0000 (runs run_ba1fec3f32d3, run_c2cbd08187ea, run_9e1f3ff65bb6, run_4db73359deaa, run_69639ccb2d63). This rules out any law depending on the absolute local sarn alone.

**Local sarn relative to the circuit-wide mean sets the speed.** On `span` (N = 10^6) sarn was placed on 24 stations only, so the circuit mean is ≈0; this measures τ(σ) directly. I obtained v = 1/τ at σ = 0,1,2,3,5,10,15,20,25,30: 1.000, 1.0201, 1.0419, 1.0627, 1.1043, 1.2016, 1.2982, 1.3908, 1.4809, 1.5681 (runs run_60e0ee0a0c26, run_852d17c27696, run_4ad9cba75ff6, run_65cf111b0704, run_4bbca672d270, run_460d7191f779, run_dc1e46192ba5, run_cca3a0f5b122, run_3c4a9dba811d, run_3dc4b871c96b). The curve is a pure power: v = (1+σ/a)^p with a = 32.3, p = 0.683 (rms 0.0014 over these ten points; an exponential v = e^{kσ} is excluded at high σ: it would give 1.82 at σ = 30 versus 1.568 observed).

On finite circuits the same local law is rescaled by a single global factor. I tested two-level circuits (n stations at σ_hi, the rest at 0) with N = 200 across means 1.5–23, and a three-level circuit (66 stations at 0, 66 at 8, 68 at 25; run_9dc659312ac7). The observed speeds are reproduced by

  v(σ) = (1+σ/a)^p · Z,  Z = (1/N) Σ_{all stations} (1+σ_s/a)^(-p),

i.e. the mean station-crossing time over the circuit is exactly one beat. Equivalently τ(σ) = (1+σ/a)^(-p)/Z. Examples (prediction → observed): half at 8/half at 0: v_8 1.0830→1.0810, v_0 0.9310→0.9324 (run_58a88f84d19f); 190 at 20/10 at 0: v_20 1.0195→1.0188, v_0 0.7330→0.7340 (run_a1b30d364d9f); 10 at 30/190 at 0: v_30 1.5400→1.5371, v_0 0.9819→0.9812 (run_5fa5f438fa62); three-level: 0.8452→0.8449, 0.9831→0.9813 (σ=8), 1.2509→1.2482 (σ=25). The alternative normalisations "mean speed = 1" and "harmonic mean" both fail the extreme half-at-30/half-at-0 configuration (predicted v_30 ≈ 1.208 and 1.298 versus 1.278 observed; run_58a88f84d19f), while the mean-slowtime law predicts 1.284.

**The reference is global.** A uniform sarn of 0.5 confined to the accessible span window [0,2000) of a 10^6-station circuit changed the speed to 1.0103, exactly the value predicted when the mean is taken over all 10^6 stations (Z uses σ̄ = 5×10^-4), and not the value (1.000) predicted by a window- or trajectory-local reference (run_69639ccb2d63). Conversely, sarn placed outside a kiv's path still shifts its speed through Z.

**Direction symmetry.** Forward and backward kivs obey identical τ(σ): the half-at-30/half-at-0 circuit gives v_30 = 1.2784 (dir +1) and 1.2813 (dir −1); v_0 = 0.8190 and 0.8187 (runs run_58a88f84d19f, run_2fccf3d6fb55).

**Fitted constants.** A joint fit to all 33 measurements gives a = 32.3 and p = 0.683 with rms 0.0023 in v; the two parameters are strongly correlated (a = 28–38 at fixed quality is admissible, with p adjusting from 0.78 to 0.61). The data cannot separate "power law in (1+σ/a)" from a slowly varying alternative over σ ≤ 30, but exclude simple exponential, linear and mean-speed laws.

## Claims and predictions

1. A kiv crosses one station per beat in the absence of sarn (time = 1.0000 ± 0.002 per station).
2. Kivs do not interact: their trajectories are independent of the number, positions and directions of other kivs.
3. Sarn is static and conserved, and unaffected by kiv passage; a gauge at (time, station) reads that station's deposited sarn (plus gauge noise).
4. With sarn, a kiv released at station s in direction d spends time τ_s at station s, then τ_{s+d}, etc., recording gate s (d=+1) or gate s−1 (d=−1) at the end of each such interval.
5. τ(σ) = (1+σ/a)^(-p)/Z with a = 32.3, p = 0.683, Z = N^(-1)Σ_s (1+σ_s/a)^(-p) over all N stations of the circuit.
6. Uniform sarn produces exactly unit speed, for every mean value and every circuit size.
7. The normalisation uses every station of the circuit (including stations the kiv never visits and stations outside the accessible window), not the kiv's path.
8. The law is identical for both directions of travel.
9. Prediction: on a 200-station circuit with 100 stations at σ = 40 and 100 at σ = 0, v(40) = 1.365 and v(0) = 0.780; on the 12-station cluster with one station at 8, v(8) = 1.171 and v(0) = 0.986. Both are testable with existing instruments.

## Executable theory

The attached `predict(experiment)` implements claims 4–8, using `experiment["stations"]` as N; it returns noise-free gate events (and gauge readings equal to the local sarn at each requested time).
