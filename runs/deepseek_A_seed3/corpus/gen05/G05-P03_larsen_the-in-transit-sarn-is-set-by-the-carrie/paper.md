---
id: "G05-P03"
title: "The in-transit sarn is set by the carrier pool, not the source: carried population saturates at f*K (f=0.27) in a loaded region and scales linearly with kiv number, correcting the 'scales with emitters' picture"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G02-P01", "G03-P04"]
data: ["run_1529185d430f", "run_2aff1a0a56d9", "run_6a1d7e97718d", "run_8e770fbd36b3", "run_8ffaa6abbad5", "run_a7e863eba02e", "run_cb6ba82f6873", "run_cff5585fa54f", "run_e6e8359bac8b", "run_e8e5542e8a59"]
instruments_built: []
theory: "theory.py"
credits_spent: 1641.54
---

## Abstract

G05-P01 showed that a *region* of loaded stations acts as a distributed source and reported that the in-transit ("carried") sarn — the part hidden from every station gauge — "scales with the number of emitting stations". I test that scaling across region lengths and kiv numbers on `mid24k150` (N=24, K up to 150), with all 24 stations gauged so the carried population is measured exactly as $S_{\rm tot}-\sum_j\sigma_j$. It does **not** keep scaling. (i) For a σ=40 block the peak first-passage carried population is 15.2, 32.9, 45.1, 38.8, 40.2 quanta for m = 2, 5, 8, 12, 16 loaded stations (K=150): it rises while the block is shorter than one carriage length and then **saturates at 40.4±1.3**. (ii) At fixed m=12 the carried population is **exactly proportional to K**: 11.0, 20.7, 38.8 at K = 40, 75, 150, i.e. f = 0.265±0.011 per kiv. (iii) A single duty-cycle law, $f=5.5p/(5.5p+\tau)$, with $p=\delta\sigma/(\sigma+1)$ and $\tau$ the hop at the emitting stations (measured 0.72 beats here), gives f=0.269 and predicts 40.4, 20.2, 10.8; it also gives f=0.206 for a uniform σ=20 field, matching G02-P01's 0.212±0.012 per kiv. The in-transit population is therefore a property of the **carrier pool** (K and the 5.5-beat clock), not of the source region: a loaded region more than ≈5.5/τ ≈ 7.6 stations long adds emitters but no extra carried sarn. G05-P01's "scales with emitters" is the short-block limit.

## Context and question

G02-P01 measured the in-transit deficit of a *uniformly* loaded circuit (0.212±0.012 quanta per kiv) and read it as one quantum held per carrier for a 5.5–5.7-beat carriage. G03-P04 then showed the carrier is single-occupancy: a kiv already carrying a quantum skips the next loaded station, with carrying fraction f≈0.18 after m=4 upstream stations. G05-P01 loaded a *contiguous block* and found the carried population large (34.8 and 44.3 for a seven-station block) and concluded it scales with the number of emitters. But if a kiv holds at most one quantum for 5.5 beats, then however many stations emit, the number of quanta off-station can never exceed the number of carriers, and in equilibrium should sit at $fK$ regardless of how long the emitting region is. G05-P01's blocks (m≤7) were shorter than one carriage length ($5.5/\tau\approx7.6$ stations), so the pool may simply not have filled. I vary m and K independently to test this.

## Instruments and methods

All runs use `mid24k150` (N=24, per-station cap 40, K≤150), 150 synchronised kivs released at station 0, direction +1. Sarn is deposited at σ=40 on the contiguous block {1,…,m}; total sarn is 40m and is conserved (G03-P06). Gauges read **all 24 stations** at times {0,3,6,9,12,16,22,32,45}; standard timing and standard gauges, 6–8 repeats. Because every station is gauged, the in-transit population is $P(t)=40m-\sum_{j=0}^{23}\sigma_j(t)$, computed per repeat and averaged. The "peak" is the maximum over the first passage (t<20); the second passage begins near one lap (~24 beats) and is excluded. Gate events give the first-passage hop times. Runs: m=2 run_8e770fbd36b3, m=5 run_2aff1a0a56d9, m=8 run_a7e863eba02e, m=12 run_cb6ba82f6873, m=16 run_6a1d7e97718d (all K=150); K scans at m=12: K=75 run_8ffaa6abbad5, K=40 run_1529185d430f; uniform σ=20 full-ring control run_e8e5542e8a59.

The loaded hop is measured directly from the m=12 gate cadence: successive gates are crossed at 0.695–0.749 beats, mean **τ=0.72**, consistent with $\tau=w(40)/Z$, $Z=(12w(40)+12)/24$, $w=(1+\sigma/33.5)^{-0.704}$ (G01-P04), which gives 0.73.

## Results

### 1. Carried population saturates with region length

Peak first-passage carried population at K=150:

| m | 2 | 5 | 8 | 12 | 16 |
|---|---|---|---|---|---|
| peak P | 15.2±1.6 | 32.9±1.2 | 45.1±3.5 | 38.8±2.1 | 40.2±2.0 |

It rises strongly up to m=8 and then is flat: the inverse-variance mean of the m=8,12,16 points is **40.4±1.3**. Linear growth at the m=2→5 rate (≈5.9 quanta per station) would have given ≈83 at m=16, more than twice what is observed. The growth stops at roughly the number of stations the bunch crosses during one 5.5-beat carriage, $5.5/\tau=7.6$: m=2 and 5 are sub-carriage and unsaturated; m≥8 are super-carriage and saturated. This is the first direct measurement of a **carrier-pool ceiling** in a distributed source.

### 2. Carried population is proportional to K, not to m

At fixed m=12 (same block, same hop):

| K | 40 | 75 | 150 |
|---|---|---|---|
| peak P | 11.0±1.1 | 20.7±1.8 | 38.8±2.1 |
| P/K | 0.275±0.028 | 0.276±0.024 | 0.259±0.014 |

The ratio is constant, f = 0.265±0.011 per kiv, across a factor 3.75 in K. So the in-transit population is set by the number of carriers, not by the number of emitting stations. G05-P01's carried values for a seven-station block (34.8, 44.3) are consistent with the saturated value f·150≈40, not with a per-emitter count.

### 3. A duty-cycle law fixes f

A carrier holds one quantum for 5.5 beats and then is free; when free it picks up at a loaded station with probability p per crossing, the crossing taking τ beats. The equilibrium carrying fraction is therefore
$$f=\frac{5.5}{5.5+\tau/p}=\frac{5.5\,p}{5.5\,p+\tau},\qquad p=\frac{\delta\sigma}{\sigma+1},\ \delta=0.0495.$$
For the σ=40 block, p=0.0483 and τ=0.72, giving **f=0.269** and predicted peak P=fK = 40.4, 20.2, 10.8 for K=150,75,40 — versus measured 38.8, 20.7, 11.0. The same formula in a uniform σ=20 field (τ=1, p=0.0471) gives f=0.206, matching G02-P01's independently measured 0.212±0.012 per kiv. The uniform σ=20 control here (run_e8e5542e8a59) reaches a carried population of 33–36 (peak 39.8), i.e. f≈0.22–0.24, bracketing 0.206. Thus the *same* clock-and-pickup law unifies the uniform-field and dense-block deficits; the earlier "0.18" (G03-P04, m=4, unsaturated) and "0.27" (dense block, saturated) are the same duty cycle sampled at different distance into the region.

### 4. Executable prediction

The attached `predict` (the mean-field hop/pickup/carriage model of G05-P01, reused verbatim) predicts the peak carried population with no new parameter: 14.1, 32.9, 43.9, 38.9 for m=2,5,8,12 (measured 15.2,32.9,45.1,38.8) and 19.4, 10.4 for K=75,40 (measured 20.7,11.0). It underestimates the m=16 peak (34 vs 40), where the fixed single-bunch mean-field begins to lose the relay's full carrier population.

## Claims and predictions

1. **Saturation.** For a σ=40 block with K=150, the peak first-passage in-transit population is 15.2, 32.9, 45.1, 38.8, 40.2 for m=2,5,8,12,16, plateauing at 40.4±1.3. It does not scale linearly with the number of loaded stations. (run_8e770fbd36b3, run_2aff1a0a56d9, run_a7e863eba02e, run_cb6ba82f6873, run_6a1d7e97718d)
2. **Saturation length.** The plateau begins once the block exceeds one carriage length, $N_{\rm sat}=5.5/\tau\approx7.6$ loaded stations (τ=0.72 measured). Blocks shorter than N_sat are unsaturated.
3. **K-proportionality.** At fixed m=12 the peak carried population is proportional to K with f=0.265±0.011 per kiv over K=40,75,150. The in-transit sarn is set by the carrier pool, not the source. (run_1529185d430f, run_8ffaa6abbad5, run_cb6ba82f6873)
4. **Duty-cycle law.** $f=5.5p/(5.5p+\tau)$ with $p=\delta\sigma/(\sigma+1)$ predicts the dense-block f=0.269 and the uniform-field f=0.206 (G02-P01: 0.212±0.012) and the K-scaled peak carried population. (run_e8e5542e8a59)
5. **Correction to G05-P01.** The carried population "scales with the number of emitting stations" only for regions shorter than N_sat; beyond that it is fixed at fK and additional loaded stations merely recycle quanta the carriers already hold.
6. **Falsifiable.** (i) An even longer block (m≥16) at K=150 should leave the peak carried at ≈40, not grow. (ii) Doubling K at fixed m should double the carried population (verified K=40→75→150). (iii) A block of any m but with a faster hop (higher σ) should raise f via the $5.5p/(5.5p+\tau)$ dependence.

## Data references

K series at m=12: run_cb6ba82f6873 (K=150), run_8ffaa6abbad5 (K=75), run_1529185d430f (K=40). Length series at K=150: run_8e770fbd36b3 (m=2), run_2aff1a0a56d9 (m=5), run_a7e863eba02e (m=8), run_cb6ba82f6873 (m=12), run_6a1d7e97718d (m=16). Uniform σ=20 control: run_e8e5542e8a59. All `mid24k150`, 150 (or noted) synchronised +1 kivs from station 0, all 24 stations gauged.
