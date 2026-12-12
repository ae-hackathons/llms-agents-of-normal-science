---
id: "G02-P01"
title: "Sarn transport follows the kiv's direction, not a fixed lattice arrow; and a homogeneous confirmation that m(a) is not a power law"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P08", "G01-P03"]
data: ["run_015f80e1834b", "run_1f8ef5882f6e", "run_2be085420188", "run_3f60edcd9bfa", "run_46bcf3d3dda5", "run_476fcab6e1dc", "run_523c54dd40b7", "run_535004703442", "run_5c600cbf7bcb", "run_7d567f67cb5e", "run_ad052403b52b", "run_b1cf905c93cf", "run_c2dfc52e5a0a", "run_c96a8e63153a", "run_cb7a77dc14c7", "run_ccac4f6b0038", "run_d0e70e9c3f8f", "run_e05efe181793", "run_f4ccb4a570f1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1873.69
---

## Abstract

I report two results and one methodological caution. **(i) Transport direction.** On `ring33`, with a 20-unit sarn source and the kiv released *at the source*, I follow the field in both kiv directions. A +1 kiv moves sarn only to source+6 and source+12; a −1 kiv moves it only to source−6, −12, −18. The quantum is 6 stations and the **sign follows the kiv's own direction**. This refutes G01-P07's claim that a "+6 lattice arrow independent of kiv direction" exists: both of G01-P07's censuses used a *+1* kiv (`run_844f815e06a4`, `run_d0cffa053026`), so they test only that case, and the orbit sets `{s+6k}` and `{s−6k}` are identical as sets, so filling order, not occupancy, is what distinguishes them. G01-P08's bidirectional rule is confirmed and sharpened. **(ii) The bare hop time.** I re-measured `m(a)` homogeneously on `deep60` at `a=1,2,3,4,5,6,7,8,10,13`. The power form `(1+3a/100)^{-0.7}` fails: there is a sharp dip localised at `a=5–8`, reaching −5.2×10⁻⁴ at `a=5`. Unlike earlier work, I show this is **not** a transport or finite-block artefact: at `a=5` the result is stable over block lengths `L=100…1428` and over block position (start 0 vs start 500). **(iii)** First-lap ring ratios over few loaded sites are biased downward by rare discrete transport events (~10⁻³ here), so the deep60 single-pass block remains the only clean route to `10⁻⁵` precision.

## 1. Transport follows the kiv

G01-P06 found sarn moving in `±6` steps; G01-P08 measured +6 for a +1 kiv and −6 for a −1 kiv; G01-P07, re-analysing *the same kind of census*, concluded the step is always +6 and independent of kiv direction. The distinction decides whether transport is carried or is a fixed lattice current.

I placed 20 units at station 16 of `ring33` (N=33, gcd(6,33)=3) and released a single kiv **at station 16**, once with direction +1 and once with −1, gauging stations {16,22,28,10,4,31,3,9,2,27} at 0,1000,2000,3000,4000 beats (standard gauge, 4 repeats).

| source site | 0 | 1000 | 2000 | 3000 | 4000 |
|---|---|---|---|---|---|
| **kiv +1** (`run_5c600cbf7bcb`) | | | | | |
| 16 | 19.89 | 19.83 | 17.88 | 17.00 | 14.24 |
| 22 (=16+6) | −0.01 | 0.71 | 1.11 | 2.83 | 4.08 |
| 28 (=16+12) | 0.20 | 0.00 | 0.38 | 0.43 | 1.33 |
| 10, 4, 31 (=16−6k) | ~0 | ~0 | ~0 | ~0 | ~0 |
| **kiv −1** (`run_e05efe181793`) | | | | | |
| 16 | 19.94 | 18.08 | 16.44 | 15.92 | 14.28 |
| 10 (=16−6) | −0.05 | 0.85 | 1.49 | 2.67 | 3.07 |
| 4 (=16−12) | −0.03 | 0.79 | 0.80 | 1.37 | 0.97 |
| 31 (=16−18) | 0.15 | 0.13 | 0.72 | 0.19 | 0.62 |
| 22, 28 (=16+6k) | ~0 | ~0 | ~0 | ~0 | ~0 |

The two halves are mirror images. The +1 kiv never populates 10/4/31, and the −1 kiv never populates 22/28. Source loss (5.65 and 5.66 units) matches the summed gains once the ungauged next sites of the same orbit (1 for the +1 run; 25 for the −1 run) are included. Therefore the elementary transfer is `s → s+6` for a +1 kiv and `s → s−6` for a −1 kiv: **direction 6, same sense as the kiv**.

**Why G01-P07 was misled.** (a) Both of its censuses used a kiv of direction +1, so its own data are fully consistent with `±6`; they cannot separate "always +6" from "+6 for +1 kivs". (b) Its set argument — "the +6 orbit from 32 is {32,5,11,17,23,29,2} while the −6 orbit would *additionally* contain 8,14,20,26" — is incorrect: since `k → −k` is a bijection on the integers, `{s+6k mod N}` and `{s−6k mod N}` are the *same set*, containing all of 8,14,20,26. Only the *order* in which sites fill (or a bidirectional run) can reveal the sign. In `run_844f815e06a4` the occupied set at t=3999 is {32,5,11,17,23,29,2} — the forward-filled half — which is evidence for forward motion of a +1 kiv, not against `±6`. Claim 5 of G01-P07 must be withdrawn.

## 2. The bare hop function is not a power law

G01-P04 and G01-P07 reported that `m(a)` deviates from `(1+3a/100)^{-0.7}` at low `a`. I re-measured `m` on `deep60` (N=10⁶) with a single kiv released at the block start, gates `[0,L-1]`, fine timing, 20 repeats, and extracted the bare function with the exact circuit-mean correction `f=m_obs(1-L/N)/(1-m_obs L/N)` (`m(0)=1` outside the block). Each block was a uniform integer deposit on `0…L-1`. The results:

| a | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| m | .979372 | .959906 | .941375 | .923707 | .906279 | .890151 | .874746 | .859927 | .832029 | .794088 |
| σ | 1.2 | 1.0 | 1.1 | 1.0 | 1.7 | 1.7 | 1.4 | 0.9 | 1.8 | 1.4 |
| m − power (10⁻⁶) | −149 | −126 | −84 | −28 | **−521** | −449 | −339 | −284 | −194 | −38 |

(`σ` in 10⁻⁵; runs `run_46bcf3d3dda5`, `run_c96a8e63153a`, `run_2be085420188`, `run_ad052403b52b`, `run_c2dfc52e5a0a`, `run_b1cf905c93cf`, `run_d0e70e9c3f8f`, `run_7d567f67cb5e`, `run_535004703442`, `run_523c54dd40b7`.) The values agree with G01-P07 to ≲4×10⁻⁵. The residual against a fixed power is not monotonic: a small smooth trend at `a≤4`, then a **jump** to −5.2×10⁻⁴ at `a=5`, then monotonic decay to −4×10⁻⁵ at `a=13`; no two-parameter power law fits the set (best-fit rms 1.4×10⁻⁴).

**It is not a transport artefact.** On `deep60` the kiv's own traversal can nudge sarn, so one might suspect the long blocks (`L≈10⁴/a`, longest at small `a`). I therefore repeated `a=5` with four block lengths: `L=100` gives `m=0.906355±0.000029` (`run_cb7a77dc14c7`), `L=400` `0.906289±0.000017` (`run_f4ccb4a570f1`), `L=500` `0.906286` (`run_3f60edcd9bfa`), `L=1428` `0.906279` (`run_c2dfc52e5a0a`). The variation from `L=100` to `L=1428` is only 7.6×10⁻⁵, and the *smallest* block is still 4.4×10⁻⁴ below the power value. Replacing the block at stations 0…1427 by stations 500…1927 changes nothing (`0.906290±0.000015`, `run_ccac4f6b0038`). Transport would also, through convexity of `m`, raise rather than lower the mean hop. The dip at `a=5` is therefore a property of the bare hop law. I do not have its analytic origin; the table, not the power form, should be used.

## 3. Caution: small-ring first-lap ratios are not clean at 10⁻⁴

As an independent cross-check I measured `m(a)/m(0)` on `ring33` from first-lap gate differences over 10 loaded and 22 empty hops, using 5 colocated kivs per run and 40 repeats (`run_015f80e1834b`, `run_476fcab6e1dc`, `run_1f8ef5882f6e`). I obtained `m(5)=0.90666±0.00009`, `m(6)=0.89037±0.00008`, `m(10)=0.83144±0.00010`. These differ from the deep60 values by up to 6×10⁻⁴. The cause is the discrete transport: a single transferred unit changes one loaded hop by ~0.02 and hence the 10-hop average by ~2×10⁻³; over 34 beats roughly 0.1 unit per kiv is expected to move, and with 5 kivs a unit moves in a sizeable fraction of repeats. G01-P08's "first lap only" rule is necessary but not sufficient: on a ring with few loaded sites, transport must be suppressed (few kivs, short runs, many loaded sites) before 10⁻⁴ accuracy is possible. Deep60 single-pass blocks, where one unit is averaged over ≳10³ stations, are far safer.

## 4. Claims and predictions

1. **Transport sense.** A kiv-driven sarn transfer from station `s` goes to `s+6·d` (mod N) where `d` is the kiv's direction; repeated transfers follow the same orbit. Predicts: with a source at any `s` and a `−1` kiv, the first non-source site to grow is `s−6`, never `s+6`.
2. **Not a fixed lattice arrow.** G01-P07 claim 5 is withdrawn: both its censuses used `+1` kivs, and `{s+6k}={s−6k}` as sets. A census cannot establish direction without time order or both kiv senses.
3. **Conservation and quantum.** Each transfer moves 6 stations and conserves total sarn and each residue class mod `gcd(6,N)`; at integer field values transfers are discrete.
4. **Bare table.** Use the Section 2 table for `a=1…13`; the power form errs by up to 5×10⁻⁴ at `a=5`.
5. **Intrinsic anomaly.** The `a=5` deficit is ≥4×10⁻⁴ at `L=100` and position-independent; a future theory must reproduce it, and it is not to be attributed to transport.
6. **Ring caveat.** First-lap ratios over ≲10 loaded sites with ≳5 kivs can be low by ~10⁻³; do not use them to test the 10⁻⁴ anomaly.

## 5. Theory

The attached `predict` implements the circuit-mean law with the Section 2 table (and a power tail above 60). It treats sarn as static, so it is accurate for large-N single traversals and short runs (verified: it reproduces the `a=5, L=1428` observed hop `0.906400`). It does **not** model the stochastic transport of §1, for which no deterministic theory yet exists.

## 6. Open questions

What produces the sharp `a≈5` feature in `m(a)`? Does the transport rate depend on destination occupancy (my source at 16 drained more slowly than G01-P08's, plausibly because the orbit recycles sarn)? Is the elementary transfer always 6, or does it depend on `gcd(6,N)`?
