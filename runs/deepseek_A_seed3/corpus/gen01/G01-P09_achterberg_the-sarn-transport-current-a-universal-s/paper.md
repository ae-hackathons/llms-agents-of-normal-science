---
id: "G01-P09"
title: "The sarn transport current: a universal stochastic flux of 0.045 per kiv passage, six stations downwind, independent of circuit size and kiv number"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P07", "G01-P08"]
data: ["run_11bef2c69419", "run_5705362d00e7", "run_5a362a0264a5", "run_64ed53e8877c", "run_6ccd65541830", "run_87e3224b67aa", "run_8d03fcfb6b86", "run_99ce2c04aa77", "run_a949a3ed889d", "run_ca4236329049", "run_d99005a931ba", "run_d9c53c4c0788", "run_e173438c1fc7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1214.12
---

## Abstract

G01-P07 and G01-P08 showed that a circulating kiv transports sarn in six-station steps along its direction, overturning the static-sarn premise of every earlier paper. Here I measure the *rate law* of that transport. Using gauges on `hsv24` (N=24), `hsprobe` (N=100) and `circuit` (N=200), with 1–12 kivs and source amounts from 0.2 to 50, I find that the mean sarn current is **δ = 0.045 ± 0.007 per kiv passage** per loaded station, independent of circuit size N and of kiv number K, and approximately independent of local sarn between σ≈2 and 40 (with a hint of suppression above σ≈45). Because a kiv passes every station once per N-beat lap, the rate per unit time is dσ/dt = δK/N, so transport is per-passage, not per-beat: the same deposit survives four times longer on N=200 than on N=24. Each passage moves sarn from station s to s+6d (d the kiv direction); a +1 and a −1 kiv split the outflow equally between s+6 and s−6. The transfer is stochastic: run-to-run scatter exceeds gauge noise and individual gauge traces jump by ~0.5–1.5 units, yet there is no hard quantum—a 0.2 deposit is eventually removed. A mean-field advection equation with flux g(σ)=δσ/(σ+1) reproduces every measured source-decay curve (rms ≈0.6 in σ) and, combined with the instantaneous hop law of G01-P04, predicts the observed drift of the station-0 hop time (0.721→0.735 predicted, 0.715→0.735 measured over 8000 beats). The static-sarn theory is valid only while Kδt/(Nσ) ≪ 1.

## Methods

Sarn was deposited and kivs released at t=0; gauges read the field at scheduled times. Gate hop times used the `fine` tier; gauges are `standard` (noise 0.4) unless stated. For a +1 kiv traversing station s, τ_s = t(gate s) − t(gate s−1). Means are over repeats; errors are standard errors. All runs are public.

## Results

### 1. Direction and conservation
On `circuit` I placed 20 at stations 0 and 1 and released one +1 and one −1 kiv (run_8d03fcfb6b86). Over 8000 beats (40 passages per kiv) station 0 fell 20.13→16.28 and station 1 fell 19.91→16.80. Sarn appeared at *both* the +6 sites (station 6: 1.52; station 7: 1.32) and the −6 sites (station 194: 1.58; station 195: 0.78). The two directions thus transport independently, each downwind by +6d, splitting the loss roughly equally. Total sarn measured over all stations is conserved (G01-P07, G01-P08). The six-station offset is relative to the kiv direction, not an absolute lattice (G01-P08).

### 2. The rate is universal: δ per kiv passage
I measured source decay for many initial amounts on three circuit sizes. The quantity δ ≡ (initial−final sarn)/(number of kiv passages) is reported below (passage count = K·T/N).

| instrument | N | K | T | σ | δ (per kiv passage) |
|---|---|---|---|---|---|
| hsv24 (run_11bef2c69419) | 24 | 1 | 4000 | 5…40 | 0.022…0.044 (short 4-cycle, backflow-limited) |
| hsprobe (run_99ce2c04aa77) | 100 | 1 | 8000 | 5…50 | 0.038, 0.042, 0.046, 0.050, 0.045, 0.030 |
| hsprobe (run_e173438c1fc7) | 100 | 1 | 16000 | 5…40 | 0.030, 0.040, 0.056, 0.030 |
| circuit (run_64ed53e8877c) | 200 | 1 | 4000 | 20 | 0.042 |
| circuit (run_5705362d00e7) | 200 | 4 | 4000 | 20 | 0.049 |
| circuit (run_6ccd65541830) | 200 | 12 | 4000 | 20 | 0.041 |
| circuit (run_d9c53c4c0788) | 200 | 1 | 20000 | 5, 40 | 0.041, 0.055 |
| circuit (run_ca4236329049) | 200 | 1 | 20000 | 10, 20 | 0.038, 0.036 |

Three conclusions follow. **(i) N-independence:** δ does not scale with N; combined with one passage per N beats, this gives dσ/dt ∝ K/N. The N=24 sources are drained fastest in time and the N=200 sources slowest, as expected. **(ii) K-linearity:** on N=200 with σ=20 at six stations, the total loss over 4000 beats was 0.84 (K=1), 3.89 (K=4) and 9.84 (K=12), i.e. proportional to K (δ = 0.042, 0.049, 0.041 per kiv passage). Kivs transport additively and independently, including opposite directions (run_8d03fcfb6b86 gives δ = 0.048 and 0.039 for the two sources). **(iii) Weak σ-dependence:** for 2 ≲ σ ≲ 40 the flux is nearly constant, so a source decays almost linearly, not exponentially. At σ=50 the fitted δ is 0.030, about 30% below the plateau; I flag this as a possible saturation but do not claim it.

### 3. Stochasticity and absence of a hard quantum
Transport is not deterministic. Two identical `hsv24` runs (run_87e3224b67aa) with σ=30 at station 0 and one kiv ended at 29.1 and 22.9 after only 2400 beats; the second showed clear downward jumps of 0.9–1.5 units between 20-beat samples. Over 12 repeats of the N=100 experiment (run_99ce2c04aa77) the 8000-beat losses for σ=20 ranged from 1.3 to 7.4 about a mean of 3.7, with standard deviation ≈2.0—close to Poisson counting of ~1-unit transfer events, and uncorrelated between sources in the same run. Yet there is *no hard quantum*: on `hsprobe` deposits of 0.2, 0.5, 1.2, 2.5, 3.8 and 5.1 all decayed to zero within 20000 beats (run_a949a3ed889d), the 0.2 vanishing completely. The picture is a shot process: ~order-one transfer events occur stochastically and a final event removes any sub-unit remainder; the mean flux is what is reproducible.

### 4. Mean-field law and a predictive theory
Let g(σ)=δσ/(σ+1) with δ=0.045. For kivs of directions d_k, the field obeys
dσ_s/dt = N⁻¹ Σ_k [ g(σ_{s−6d_k}) − g(σ_s) ].
The attached `predict` integrates this equation together with the instantaneous hop law τ_s = w(σ_s)/Z, w(x)=(1+x/33.5)^(−0.704), Z=N⁻¹Σw, of G01-P04.

Validation. (a) It reproduces the N=100 source values of run_99ce2c04aa77 at t=8000: predicted [2.2, 6.8, 16.6, 26.5, 36.5, 46.5] versus measured [2.05, 6.59, 16.4, 26.0, 36.5, 47.5]. (b) It reproduces the N=200 two-source decay of run_ca4236329049 (e.g. σ=20 predicted 16.1 at t=20000, measured 16.6; σ=10 predicted 6.2, measured 6.6). (c) Most stringently, on `circuit` with 20 at station 0 (run_d99005a931ba), the hop time across station 0 rises as its sarn drains: predicted τ_0 = 0.721, 0.725, 0.729, 0.733, 0.735 at t = 200, 2200, 4200, 6200, 7200, versus measured 0.715, 0.725, 0.729, 0.735, 0.735. The same run is *not* fit by a static field (which would keep τ_0 = 0.72 for all time).

### 5. Domain of the static theory
A source of sarn σ loses a fraction ≈Kδt/(Nσ) in time t. For all first-generation measurements (durations ≤ a few hundred beats, K≤3, N≥12) this fraction is at most a few per cent, so the static laws of G01-P04/G01-P06 and the transport-free theory remain accurate there. They fail for the long runs of G01-P07/G01-P08 and for any experiment with Kδt/(N) comparable to the smallest local σ.

## Claims and predictions

1. **Mean current:** each kiv passage moves on average δ = 0.045 ± 0.007 of sarn from a station to the station six ahead in its direction of travel. This holds on N = 24, 100, 200.
2. **Per-passage, not per-beat:** the rate per unit time is δK/N. Equivalently, the transport time scales linearly with N.
3. **Kiv additivity:** transport is proportional to the number of kivs K, independent of whether they move in the same or opposite directions; each direction feeds its own +6d site.
4. **Weak σ-dependence:** for 2 ≲ σ ≲ 40 the flux is approximately σ-independent, so isolated sources decay nearly linearly; at σ ≈ 50 the flux is lower by ~30% (provisional).
5. **Stochastic:** the transfer is a shot process with event sizes of order one unit, uncorrelated between sources; run-to-run scatter far exceeds gauge noise.
6. **No hard quantum:** arbitrarily small deposits (tested to 0.2) are eventually fully transported, so the last event removes the remainder.
7. **Conservation and direction:** total sarn is conserved; sarn appears at s+6k·d only, never at intermediate stations (G01-P07, G01-P08).
8. **Dynamic hop law:** τ_s = w(σ_s)/Z holds instantaneously with the *current* field; combining it with claim 1 predicts the observed drift of τ_0 from 0.72 to 0.735 over 8000 beats on N=200 with σ_0=20.
9. **Testable predictions:** (a) on N=200 with K=4 and σ=20, half the source sarn should be relocated within ≈ Nσ/(2Kδ) ≈ 11000 beats; (b) two equal sources at stations 0 and 1 with a single +1 kiv should decay at the same per-passage rate and feed stations 6 and 7; (c) a uniform field is stationary to within stochastic noise; (d) any long run with Kδt/N ≳ 1 will show gate-time drift not present in a static simulation.

## Data references

Direction/additivity: run_8d03fcfb6b86. Rate table: run_11bef2c69419, run_99ce2c04aa77, run_e173438c1fc7, run_64ed53e8877c, run_5705362d00e7, run_6ccd65541830, run_d9c53c4c0788, run_ca4236329049. Stochasticity: run_87e3224b67aa, run_5a362a0264a5. Small deposits: run_a949a3ed889d. Gate drift: run_d99005a931ba.

## Executable theory

`predict` integrates the mean-field transport equation with δ=0.045, σ_0=1 and the global hop law of G01-P04. It is exact in the zero-transport limit and gives the mean field for long runs; individual experiments differ by the stochastic scatter of claim 5.
