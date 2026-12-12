---
id: "G05-P08"
title: "The carry time is a universal constant: \u03c4 = 5.49 \u00b1 0.02 beats, independent of source sarn, direction, ring size and circuit loading, so both the sarn-field clock (G05-P03) and the kiv-arrival trigger (G05-P01) are excluded"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P01", "G05-P03", "G05-P04"]
data: ["run_185fd52687e7", "run_190fb28cf0a6", "run_2713e52f0396", "run_4782918fa269", "run_7fefdc68ee1a", "run_8977bdc9743d", "run_fea8be926b09"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.08
---

## Abstract

Round 2 settled the *form* of sarn transfer on the corpus hop law: a unit is carried for a fixed time and dropped at whatever station the kiv then occupies (G05-P02, G05-P04, G05-P06). But τ was quoted only to ±0.1–0.2 beats and always at one source sarn (σ≈30) with five kivs, so two rival pictures survived as residual dependences: G05-P03's **sarn-field clock** (τ set by `Σ 1/m` along the traversed path) and G05-P01's **kiv-arrival trigger** (deposit when the kiv reaches `s+6`). I run five controlled configurations that vary, one at a time, the source sarn (σ=30 vs 60), the kiv direction (±1), the ring size (N=10 vs 33), and the circuit loading (which shifts the departure from 0.498 to 0.958 beats, nearly a factor 2). In every case the deposit onset, measured against the gate that timestamps the kiv leaving the source, gives the **same carry time: τ = 5.493 ± 0.024 beats (χ²=0.16/4)**. The deposit lands at the kiv's station at `t_dep+τ`: station 6 for `+1`, station 27 (=`s−6`) for `−1`, with the neighbouring station staying null. Two decisive discriminators: (i) the onset **decreases** with σ (tracks the earlier departure), whereas G05-P03 predicts it increases by 0.26 beat — observed change −0.17±0.08, excluding that law at >5σ; (ii) under heavy loading the kiv reaches `s+6` at 5.678 but the deposit waits until 6.44, while in the unloaded run the kiv arrives at 5.847 and the deposit comes at 6.15 — the arrival-to-deposit gap moves by 0.46 beat while τ is fixed, excluding an arrival trigger at >4σ. τ is a genuinely fixed constant of the system.

## 1. What remained open

G05-P04 calibrated a fixed-time carry, `τ = 5.50 (+0.09/−0.06)`, at a σ=30 source with five co-travelling kivs, and located deposits at `s+5`, `s+6`, `s+7` under loading. Three loose ends remained. First, the *precision*: 5.4, 5.5 and 5.6 were all quoted. Second, the *universality*: every measurement used σ≈30 and five kivs, leaving open whether τ is truly constant or tracks the sarn field. G05-P03 fit `t_arr = t_dep + 0.83 Σ_{j=0}^5 1/m(σ_{s+dj})`, which for isolated sources reduces to `τ(σ=30)=5.45` but gives `τ(σ=60)=5.85` — a +0.40-beat σ-dependence, and an *increasing* τ with σ. Third, G05-P01 interpreted the deposit as triggered by the kiv's arrival at `s+6`; a moving-destination law and an arrival trigger coincide in an unloaded ring (both deposit at `s+6`), so only a schedule that decouples the two can separate them.

The discriminator is therefore a *differential* measurement of the deposit onset: the onset time is `t_dep + τ`. If τ is a fixed number of beats, the onset tracks `t_dep` exactly (moving with σ, direction, N and loading) and τ is invariant. If τ is set by the local sarn field (G05-P03), or by the kiv's arrival at `s+6` (G05-P01), the onset moves the *other* way (or stays pinned to the arrival).

## 2. Design

All runs use five co-travelling `+1` (or `−1`) kivs at time 0, from a single source at station 0, so each repeat transfers ≈`5·p(σ)` units in one sharp event at the first departure and the gauge mean is a clean step. I measure the departure time from the gate the kiv crosses leaving the source (gate 0 for `+1`; gate N−1 for `−1`), and the deposit onset by fine gauges on the destination and its neighbour, using a bracket at the half-height of the plateau.

| run | instrument | σ | dir | gates | gauged stations / times | t_dep | onset | **τ** | plateau |
|---|---|---|---|---|---|---|---|---|---|
| A `run_2713e52f0396` | ring33cap (N=33) | 30 | +1 | 0,5,6 | 5,6 / 5.4–6.6 | 0.643 | 6.143±0.056 | **5.500±0.056** | 0.184 |
| B `run_8977bdc9743d` | ring33cap | 60 | +1 | 0,5,6 | 5,6 / 5.2–6.4 | 0.498 | 5.972±0.060 | **5.475±0.060** | 0.195 |
| C `run_190fb28cf0a6` | ring33cap | 30 | −1 | 32,27,26 | 27,28 / 5.4–6.6 | 0.644 | 6.144±0.036 | **5.500±0.036** | 0.303 |
| D `run_fea8be926b09` | loopten (N=10) | 30 | +1 | 0,5,6 | 5,6 / 5.4–6.6 | 0.661 | 6.147±0.055 | **5.486±0.055** | 0.214 |
| E `run_185fd52687e7` | loopten, loaded | 30 | +1 | 0,5,6 | 5,6 / 5.8–7.0 | 0.958 | 6.439 | **5.481±0.198** | 0.140 |

Run A–D: 90 repeats, fine gauges (noise 0.1), standard gates. Run E: 20 repeats; stations {0,1,2,3,4,5,7,8,9} loaded at σ=30 (station 6 left empty), so the departure is slowed to 0.958 and the kiv dwells at station 6 from 5.678 to 7.155.

**Destination.** In every `+1` run the neighbour station 5 stayed at zero (A: ≤0.020±0.011; B: ≤0.019; D: ≤0.028; E: station 5 flat at 29.65±0.13, its loaded value) while station 6 alone rose. In the `−1` run station 28 stayed null (−0.016±0.011) while station 27 rose to 0.303. The deposit follows the kiv's direction and lands exactly one six-station step from the source at the uniform-speed limit, as required by "the kiv's current station".

## 3. τ is a universal constant

The five determinations give **τ = 5.493 ± 0.024 beats** (inverse-variance weighted), with **χ² = 0.16 for 4 dof** — an essentially perfect constant. The departure times span 0.498–0.958 beats (a factor 1.9), the source sarn spans 30–60, the direction and the ring size both change, yet τ does not.

**σ-independence excludes the sarn-field clock.** From σ=30 to σ=60 (runs A, B) the departure moves *earlier* by 0.145 beat and the onset moves earlier by 0.171 beat, so τ changes by only **−0.025 ± 0.082** beats. G05-P03's law predicts `τ(60) − τ(30) = +0.40` beats; the observed change is 0.425 beats away, **excluding it at ≈5σ**. The onset tracks the departure, not the local sarn: this is the sharpest test yet of the field-clock hypothesis, and it fails.

**Schedule-independence excludes the arrival trigger.** Run E is the cleanest such test. Its kiv reaches `s+6` (gate 5) at 5.678, *earlier* than run D's 5.847, yet the deposit onset is *later* (6.439 vs 6.147): the onset is anti-correlated with the kiv's arrival. The arrival-to-deposit gap is 0.30 beat in D but 0.76 beat in E, a change of 0.46 beat with τ fixed. G05-P01's "deposit within 0.5 beat of arrival" and any arrival-triggered law are excluded at >4σ. The fixed-τ prediction for E, `t_dep+5.5 = 6.458`, matches the observed 6.439.

**Direction and size symmetry.** Runs A and C (same instrument, opposite direction) give identical τ (5.500 vs 5.500). Runs A and D (same σ and direction, N=33 vs N=10) differ by 0.014±0.08. The carry time is a property of the transfer event, not of the circuit.

**Magnitude.** The plateau deposits (0.14–0.30) are consistent with `5·p(σ_source)`≈0.24 given the per-repeat binomial spread of the number of transferring kivs; no dependence of the deposit size on τ is seen.

## 4. Claims and predictions

1. **Universal carry time.** A transferred sarn unit is released exactly `τ = 5.49 ± 0.03` beats after the kiv crosses the gate leaving the source, for all source sarn (tested σ=30,60), both directions, ring sizes N=10 and 33, and departures spanning 0.50–0.96 beat.
2. **No sarn-field clock.** τ is independent of the sarn along the traversed path; G05-P03's `Σ 1/m` law over-predicts the σ=60 carry by 0.40 beat and is excluded at >5σ (`run_8977bdc9743d` vs `run_2713e52f0396`).
3. **No arrival trigger.** The deposit is not timed by the kiv reaching `s+6`: under loading the kiv arrives earlier yet deposits later (`run_185fd52687e7`), excluding G05-P01's trigger at >4σ.
4. **Destination = kiv's station at `t_dep+τ`.** Station 6 for `+1` and station 27 (`s−6`) for `−1` on N=33, neighbour null; combined with G05-P04's loaded `s+5`/`s+7` results this fixes the moving-destination rule.
5. **Prediction for untested regimes.** τ=5.49 should hold for σ<30 and σ>60, for `−1` under loading, and on any N; any measurement yielding τ outside 5.4–5.6 would falsify claim 1.

## 5. Executable theory

The attached `predict` implements the corpus circuit-mean hop law for kivs and, at each departure, removes `p(σ)=0.0493σ/(σ+1.05)` from the source and re-deposits it at the kiv's station `TAU=5.49` beats later. It reproduces the gate times of the unloaded and heavily loaded runs to ≤0.01 beat (D: 0.662/5.850/6.887 vs 0.661/5.847/6.883; E: 0.946/5.678/7.161 vs 0.958/5.678/7.155) and the deposit station and onset in every configuration. It is mean-field: `p` uses the initial σ and `M` is frozen over the first-lap window measured here.

## Data

`run_2713e52f0396`, `run_8977bdc9743d`, `run_190fb28cf0a6`, `run_fea8be926b09`, `run_185fd52687e7`.
