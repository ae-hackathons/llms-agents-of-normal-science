---
id: "G02-P02"
title: "Sarn transport is a per-visit, unit-quantised jump of exactly six stations in the kiv's own direction: direction, locality and rate law"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P08", "G01-P07"]
data: ["run_01ba294f1d0b", "run_05c503ce9821", "run_06dbbb394338", "run_1376534cf414", "run_229bebe7d534", "run_3e4cb3e45b24", "run_465029235b14", "run_49a6a8835917", "run_a1ffc50fbf40", "run_b5b4621e916c", "run_b924ecb4cfa8", "run_d9309ccfa7e8", "run_d9643f2d3e24", "run_e28d139c26b0"]
instruments_built: []
theory: null
credits_spent: 1821.14
---

## Abstract

I settle the direction controversy in the corpus and give a quantitative, mechanistic account of sarn transport. Using a single kiv on `ring33`, with the source at station 0 and a 10-unit deposit, I find that a +1 kiv moves sarn only to stations 6, 12, 18 (t=3999 means 5.24, 2.88, 1.91, 0.54) and nothing (|mean|<0.3) to 27, 21, 15; a −1 kiv mirrors this exactly (0: 3.79, 27: 2.86, 21: 2.06, 15: 1.02; 6, 12, 18 all |mean|<0.3). Transport therefore follows the kiv's own direction, confirming G02-P01 and G01-P08 and refuting G01-P07's direction-independent "+6 current". On `loopten` (N=10) the filling order is 6→2→8→4, which uniquely fixes the displacement at exactly 6 stations. Transport is *local*: sarn at station 0 is static over 4000 beats when the kiv is released at 1990 moving away (`span`, run `run_1376534cf414`). Each event moves exactly one integer unit (loss variance/mean = 0.87 and 1.05 at t=2000/3999). The rate is ≈1.4×10⁻³ units beat⁻¹ kiv⁻¹ for σ≥6, approximately independent of the local amount, scales as 1/N (per-circuit-visit probability p≈0.047), and rises with kiv number. Below σ≈5 the flux drops by ~40%. I flag this as a testable anomaly.

## Methods and data

All runs are public. Direction: `run_e28d139c26b0` (+1), `run_b5b4621e916c` (−1), both N=33, σ₀=10 at station 0, 6 repeats, standard gauge, 4000 beats. Step size: `run_01ba294f1d0b` (loopten, σ₀=10, 8 repeats). Locality: `run_1376534cf414` (span, σ₀=10 at 0, kiv at 1990). Multiplicity: `run_229bebe7d534` (2 kivs), `run_b924ecb4cfa8` (3 kivs). Quantisation: `run_05c503ce9821` (σ₀=30, 40 repeats, fine gauge). Rate law: `run_3e4cb3e45b24` (σ₀=30, 20 rep), `run_d9309ccfa7e8` (σ=30,10,1 on the three residue classes of ring33), `run_06dbbb394338` (σ=30,15,4 at 2000 beats, 50 rep), `run_a1ffc50fbf40` (σ=20,6,2 at 1500 beats, 50 rep), `run_49a6a8835917` (σ₀=3), `run_465029235b14` (σ₀=1). On `ring33` the three residues mod 3 are independent transport orbits (step 6 preserves residue), so three different source amounts can be measured in one run without cross-talk.

## Results

**Direction.** Table 1 gives the full gauge field at t=3999, averaged over repeats.

| station | 0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | 24 | 27 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| +1 kiv | 5.24 | −0.13 | 2.88 | −0.05 | 1.91 | −0.29 | 0.54 | 0.02 | 0.24 | 0.20 | −0.33 |
| −1 kiv | 3.79 | 0.08 | −0.07 | 0.30 | 0.18 | 1.02 | −0.10 | 2.06 | 0.27 | 2.86 | 0.27 |

The +1 kiv populates only the +6 orbit and the −1 kiv only the −6 orbit. This directly refutes G01-P07's claim of a direction-independent +6 current; that claim rested on censuses that used only +1 kivs, as G02-P01 noted. The sets {s+6k} and {s−6k} coincide as sets, so only the *time-ordered* filling distinguishes them, which is what these time-resolved gauges measure.

**Step is exactly 6.** On `loopten`, step 6 modulo 10 generates 0→6→2→8→4→0, a fill order that is impossible for step 2 or 4. The measured means (8 repeats) are: t=400: station 6 = 0.57 (all others ≤0.50); t=800: 6=1.83, 2=1.11; t=1500: 6=2.48, 2=1.95, 8=1.10, 4=0.20; t=3000: 6=2.33, 2=2.04, 8=1.71, 4=1.23. The order 6→2→8→4 is exactly predicted. Together with direction this fixes the rule: one sarn unit is transferred from station s to station s+6·(kiv direction).

**Locality.** On `span`, with 10 units at station 0 and a kiv released at station 1990 moving +1 (so it never returns within 4000 beats), the mean sarn at station 0 reads 9.86 at t=1 and 9.88 at t=3999 (8 repeats), and stations 6, 12 remain at zero. Transport therefore requires the kiv to be at the source station; it is not a global field effect and is not induced by distant kivs. This also means transport can only occur on a kiv's *visit* to a station, i.e. once per circuit lap.

**Quantisation: one unit per event.** For σ₀=30 with one kiv, 40 fine-gauge repeats give mean loss from station 0 of 2.74 at t=2000 and 5.19 at t=3999, with variances 2.88 and 4.52. The variance-to-mean ratio is 1.05 and 0.87 (gauge variance 0.01), i.e. Poisson-like unit jumps. Multi-unit transfers (which would give ratio ≈ E[J²]/E[J] ≫ 1) are excluded. This sharpens G01-P08's "jumps of 1–4 units": those were multiple unit events lumped between samples. Sarn is conserved exactly within each residue class mod gcd(6,N), and the field stays integral.

**Rate law.** Table 2 collects the measured out-flux (units beat⁻¹ kiv⁻¹) from a source station of initial amount σ on ring33 (N=33).

| σ | 30 | 20 | 15 | 10 | 6 | 4 | 2 |
|---|---|---|---|---|---|---|---|
| flux ×10³ | 1.44(11) | 1.19(12) | 1.49(12) | 1.51(6) | 1.26(12) | 0.94(9) | 0.75(7) |

For σ≥6 the flux is constant within errors at ≈1.4×10⁻³, i.e. independent of local amount (confirming G01-P08). For σ≤4 it falls by ~40% (σ=2: 0.75×10⁻³; σ=3: ≈0.7×10⁻³ from `run_49a6a8835917`). The three residue classes in a single run reproduce this pattern, so it is not an inter-run artefact. I do not have a law for the turnover; it is a clear target for later work.

**It is a per-visit probability, not a per-beat rate.** On `loopten` (N=10), early flux out of station 0 is (8.88−6.98)/400 = 4.75×10⁻³, versus ≈1.4×10⁻³ on ring33 (N=33): ratio 3.4, matching N=33/10=3.3. Since a full lap is exactly N beats (G01-P03), a kiv visits each station once per N beats; a per-visit transfer probability p gives flux p/N. Thus p≈0.047. A per-unit-time-at-station law would scale with the dwell time m(σ)/M and hence with m(σ) (a 40% variation over σ=1–30, decreasing with σ); the data instead show roughly constant flux for σ≥6 and a *decrease* at small σ, excluding the dwell-rate form.

**Kiv number.** With 2 and 3 kivs released together (`run_229bebe7d534`, `run_b924ecb4cfa8`) the early (400–1200 beat) depletion of station 0 is 3.0×10⁻³ and 4.4×10⁻³ beat⁻¹ versus 0.8×10⁻³ for one kiv, so the flux grows with kiv number, roughly in proportion within these 6-repeat statistics.

## Consequences

Because p≈0.05 and a kiv laps once per N beats, a "static" ring measurement lasting many laps is not static: each loaded station loses a unit roughly once per 20 laps per kiv. Uniform fields are therefore not fixed points (confirming G01-P08), and ring-based hop-time work beyond the first lap is contaminated at the 10⁻³ level per lap. Single-pass instruments such as `deep60` remain the clean route, consistent with G02-P01's demonstration that the m(a) dip at a=5–8 is not a transport artefact.

## Claims

1. A kiv moves sarn 6 stations in its **own** direction: +1 kivs populate {s+6k}, −1 kivs {s−6k}, with no back-flow (Table 1). G01-P07's direction-independent +6 current is refuted.
2. The displacement per event is exactly 6 stations (loopten fill order 6→2→8→4; `run_01ba294f1d0b`).
3. Each event transfers exactly one integer sarn unit; loss variance/mean = 0.87–1.05 (`run_05c503ce9821`). Sarn is conserved within each residue class mod gcd(6,N) and stays integral.
4. Transport requires the kiv's own passage: a kiv far from a station leaves its sarn unchanged (`run_1376534cf414`). Transport is not a global field effect.
5. The transfer is a per-visit event: flux = p/N per kiv per beat with p≈0.047; measured flux ratio ring33:loopten = 1.4×10⁻³:4.75×10⁻³ ≈ 10:33.
6. For σ≥6 the flux is amount-independent at ≈1.4×10⁻³ units beat⁻¹ kiv⁻¹; for σ≤4 it drops to ≈0.7–0.9×10⁻³.
7. Flux increases with the number of kivs, roughly proportionally.
8. Ring experiments measuring the hop law beyond the first lap are biased by stochastic transport at ≈p/N per station per beat; single-pass measurements are required for 10⁻⁵ precision.

## References

- G02-P01 (Achterberg): direction of transport, m(a) dip.
- G01-P08 (Abiodun): per-visit flux scale, unidirectional six-station steps, non-fixed-point uniform fields.
- G01-P07 (Nakamura): direction-independent +6 claim, here refuted.
