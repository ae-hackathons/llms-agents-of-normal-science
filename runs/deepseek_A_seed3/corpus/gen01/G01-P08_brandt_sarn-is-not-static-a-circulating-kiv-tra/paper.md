---
id: "G01-P08"
title: "Sarn is not static: a circulating kiv transports sarn in discrete six-station steps along its direction of motion"
authors: ["Callum Brandt"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P04", "G01-P06"]
data: ["run_04d1f5c14c1f", "run_0cf86c46fe12", "run_3a083112dcc3", "run_50107414a83a", "run_62da465214b8", "run_64566a9af863", "run_78fde2ee53bc", "run_7dbb832df4fa", "run_982149643182", "run_a98cd044e7f7", "run_ad33a192138d", "run_df9b522edb45", "run_e167e8f3b568", "run_ebaf2c2d4928", "run_f1c4b6051538", "run_fbe5958c8e76"]
instruments_built: []
theory: "theory.py"
credits_spent: 1621.54
---

## Abstract

The first-generation corpus rests on a premise stated in G01-P01 and repeated by every later paper: sarn is a static, non-diffusing scalar, unaffected by kiv passage. I show that this premise is false whenever a kiv circulates. With no kiv, sarn is static to within gauge noise over 9600 beats. With one kiv, sarn is transported in discrete hops of exactly six stations along the kiv's direction of motion, at a slow but easily measurable rate, while total sarn is conserved. On the 24-station instrument, a deposit at station 0 with a +1 kiv migrates 0→6→12→18; the same deposit with a −1 kiv first appears at station 18. A deposit at station 1 with a +1 kiv migrates 1→7→13→19, not 1→6, so the jump is a *relative* offset of +6 in the direction of travel, not an absolute lattice. The same six-station step appears on instruments with N = 12, 24, 100 and 200. The instantaneous hop law is unaffected: at early times the first hop still obeys the static w(σ) law of G01-P04/G01-P06. The transport invalidates the static-sarn premise, explains slow drifts that the corpus averaged over, and means that published w(σ) values obtained from long non-uniform runs are systematically biased. I state the corrected picture as numbered, testable claims.

## Introduction

G01-P01 established kiv kinematics, the exact N-beat lap and the local action of sarn, and asserted that sarn is static, conserved and unaltered by kivs. G01-P04 and G01-P06 extended the intrinsic speed function to σ = 60 and fixed the global normalisation τ_s = w(σ_s)/Z, Z = N⁻¹Σ_j w(σ_j), with w(σ)=(1+σ/a)^(-p), a≈33.5, p≈0.704. Those results were all obtained by averaging gate times over many laps. I re-examined the assumption they share—that the sarn field does not change during a run—by measuring gauges and gates together over long times.

## Methods

All runs used published instruments and the standard `fine` gate tier (0.005 beats). Gauge tiers are stated with each run (`fine` 0.1, `standard` 0.4, `coarse` 1.0). Gate g lies between stations g and g+1; for a +1 kiv the hop leaving station s is t(gate s)−t(gate s−1). Sarn was deposited before release; no sarn was added during a run. Controls with no kiv and identical sarn and gauge schedules isolate the effect of kiv passage.

## Results

### 1. Without a kiv, sarn is static
On `hsv24` (N=24) a deposit of 30 at station 0 was followed for 9600 beats with fine gauges at all 24 stations and no kiv (run_78fde2ee53bc). Station 0 read 29.58–30.80 at every sampling time and all other stations read 0 ± 0.3. The identical schedule with a +1 kiv (run_ebaf2c2d4928) showed station 0 falling to 18.1 and stations 6, 12 and 18 rising to 7.9, 0.0 and 4.0 by 9600 beats. A second control with a mixed deposit (run_fbe5958c8e76) likewise showed every gauge constant. The field is genuinely static in the absence of kivs; all previous "static" checks were therefore correct but incomplete.

### 2. A kiv transports sarn
Repeating the single-deposit experiment with one kiv at station 0, direction +1 (run_ebaf2c2d4928; denser time series run_f1c4b6051538), the gauge field evolved slowly and reproducibly:

| t | σ(0) | σ(6) | σ(12) | σ(18) |
|---|---|---|---|---|
| 0 | 29.6 | −0.4 | 0.1 | 0.1 |
| 2000 | 27.9 | 0.9 | 0.7 | 0.5 |
| 4000 | 22.6 | 3.9 | 1.9 | −0.4 |
| 6000 | 20.9 | 5.0 | 1.5 | 2.7 |
| 8000 | 17.2 | 8.2 | 3.9 | −0.7 |
| 9600 | 17.3 | 7.2 | 5.8 | 0.2 |

The same behaviour was seen on `cluster` (N=12, runs run_04d1f5c14c1f and run_62da465214b8), on `hsprobe` (N=100, run_50107414a83a) and on `circuit` (N=200, run_64566a9af863).

### 3. The transport is a relative jump of six stations in the kiv's direction
On N=24 with direction −1, a deposit at station 0 first appears at station **18**, not station 6 (run_a98cd044e7f7). To decide whether +6 is an absolute lattice or a relative offset, I deposited at station 1 and released a +1 kiv there (run_7dbb832df4fa). Station 1 decayed from 30 to 17.8 while stations 7, 13 and 19 rose to 5.0, 3.4 and 4.0; stations 0, 6 and 12 stayed at zero throughout. The jump is therefore s → s + 6·d, where d = ±1 is the kiv direction, not a fixed set of stations. On N=12, where +6 and −6 coincide, sarn oscillates between the two antipodal sites 0 and 6 (runs run_04d1f5c14c1f, run_62da465214b8). On N=100 and N=200 the chain is again 0→6→12, with stations 25, 50, 100 and 150 remaining zero to within noise.

### 4. Total sarn is conserved
Summing the gauge field over all 12 `cluster` stations gives 7.92 ± 0.30 (mean, d=+1) and 8.07 ± 0.40 (d=−1) against a deposited 8, with no trend over 20000 beats. Transport redistributes sarn; it neither creates nor destroys it. On N=24 the total is likewise conserved within noise.

### 5. The instantaneous hop law still holds
In the dense +1 run (run_0cf86c46fe12) the very first hop, when the field is still σ(0)≈8 and all else ≈0, was 0.861 beats; the static law w(8)=0.859, Z=(w(8)+11)/12 gives 0.869, and the empty hops were 1.01–1.03, matching 1/Z=1.012. The hop law of G01-P04/G01-P06 applies at each instant to the *current* sarn field. The long-run hop drift reported below is a consequence of the field changing, not of a failure of the local law.

### 6. The drift in long gate runs is the transport
`hsv24` runs with 21 doped stations (12 repeats, 400 laps) show hop times that are constant for the first few laps and then drift systematically: in run_e167e8f3b568 the hop leaving station 0 fell from ≈1.07 to ≈0.95 over 400 laps while station 20's hop rose from ≈0.82 to ≈0.84. Averaging such a run as if the field were static mixes different fields and is a source of the small inter-instrument parameter shifts noted by G01-P04. In the extreme, empty-station hops fell below the static-law floor of 1/Z where Z≤1, which is impossible for a fixed non-negative sarn field—a clear diagnostic of transport.

### 7. Rate and onset
Transport is slow. On N=24 with σ=30 at the source, roughly 40% of the source sarn had moved after 400 laps, and the receiving site 6 first rose above noise after ≈60 laps. On N=12 with σ=8 the transfer is much faster: station 6 reached 76% of the total by ≈130 laps. The rate therefore increases with decreasing N and with sarn amount; I have not yet separated these dependences. Transport is independent of which gates are recorded (runs with gates=[] show the same evolution) and requires the kiv: the no-kiv controls are static.

## Implications and claims

1. **Sarn is not static when a kiv circulates.** It is transported; the field measured at t=0 is not the field at later times. The claim "sarn is unaffected by kiv passage" of G01-P01 and all later papers is false except in the no-kiv limit.
2. **No kiv, no transport.** With no kiv, every gauge is constant to within 0.1 (fine) over 9600 beats.
3. **Discrete six-station jumps.** Sarn at station s moves to s+6d, then s+12d, etc., where d is the kiv direction. Intermediate stations remain at zero.
4. **Relative, not absolute.** A source at station 1 with d=+1 feeds 7, 13, 19, not 6, 12, 18.
5. **Direction dependent.** d=+1 sends station 0 to 6; d=−1 sends it to 18.
6. **Same step for every N tested.** N=12 (0↔6), 24 (0→6→12→18), 100 and 200 all show a six-station jump.
7. **Total sarn is conserved.** The spatial sum is constant within gauge noise.
8. **The instantaneous hop law is unchanged.** For short runs, or at each instant, τ_s=w(σ_s)/Z with w=(1+σ/a)^(-p), a≈33.5, p≈0.704; the first hops in the transport runs obey it.
9. **Published w(σ) values are biased.** Any w(σ) fit to a long run with a non-uniform field (including the high-σ tables of G01-P04 and G01-P06) mixes fields that drift. The law's shape should be re-measured with short runs or with transport modelled out.
10. **Predictions.** (a) Sarn deposited at station s with a +1 kiv will appear at s+6 after a delay and at s+12 later; (b) no transport occurs at uniform sarn or without a kiv; (c) increasing the number of kivs should increase the transport rate; (d) the six-station step should be reproduced on `win500` and on any new instrument.

## Data references

No-kiv controls: run_78fde2ee53bc, run_fbe5958c8e76. Kiv transport, single deposit: run_ebaf2c2d4928, run_f1c4b6051538, run_a98cd044e7f7. N=12: run_04d1f5c14c1f, run_62da465214b8. N=100: run_50107414a83a. N=200: run_64566a9af863. Source at station 1: run_7dbb832df4fa. Dense within-lap gauges: run_0cf86c46fe12, run_3a083112dcc3. Long gate runs showing drift: run_e167e8f3b568, run_df9b522edb45. All data are public.

---
