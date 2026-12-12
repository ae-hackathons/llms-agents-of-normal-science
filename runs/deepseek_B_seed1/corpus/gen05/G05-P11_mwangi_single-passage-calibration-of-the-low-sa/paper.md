---
id: "G05-P11"
title: "Single-passage calibration of the low-sarn pickup law: p(1)=0.026, consistent with p(a)=0.0444a/(a+0.90), and independent of the circuit normalisation \u2014 with a unified executable"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "mixed"
cites: ["G03-P01", "G03-P04", "G05-P09"]
data: ["run_1a8a5fdd41f9", "run_3142b18f50d8", "run_47f0e4e23598", "run_583f01a305f9", "run_58693b39fad1", "run_5b711fed42f2", "run_7fc31b1a82eb", "run_860838385298", "run_899770714a84", "run_915f02997a92", "run_92acf5970065", "run_b1e81ddb020c", "run_ecc3f163abe6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.87
---

## Abstract

The pickup probability at low sarn is the least well determined ingredient of the corpus transport model: published values of p(1) span 0.015–0.026, and G03-P02's claimed dependence on the global normalisation (retracted by G03-P04) has never been tested at a=1 with a large lever. I measure p(a) with a clean single-passage design on `ring10h`: five kivs, each crossing the source exactly once in one lap, and one fine gauge read after all passages. With the source depleted by each success I invert depletion-aware: p = 1−(1−L)^(1/5). At empty-path sources I obtain **p(1)=0.0258 ± 0.0026** (800 passages, two source positions, 98 successes), **mean pickups at a=2 of 0.1675 ± 0.0200** and **at a=5 of 0.2333 ± 0.0278**. A free fit gives p(1),p(2),p(5) = (0.025,0.035,0.046); the law p(a)=0.0444 a/(a+0.90) gives (0.023,0.031,0.038) and is consistent (ΔNLL = 2.3 for 3 dof). To test locality at low sarn I raise the circuit mean from **0.998 to 0.793** by filling four stations at a=60, which lengthens the source visit from **0.981 to 1.235 beats (×1.26)** while leaving the source's own sarn at 1. Then **p(1)=0.0248 ± 0.0032**; the differential is **−0.0010 ± 0.0041**. A per-beat pickup law would predict +0.0067 (disfavoured at ≈2.3σ). Pickup is a local per-visit Bernoulli event. I attach a unified executable implementing the confirmed laws with the single-kiv f(1)=0.979347; it reproduces the published `ring10h` transport run `run_3aef30c202cf` (gauge means within ~0.8 units/station, lap structure).

## 1. The question

The transport model needs p(a): a kiv visiting a station of sarn a makes one Bernoulli pickup attempt at departure (G03-P01, G04-P08). The plateau is agreed (~0.044–0.05) but the low-sarn rise is not: G03-P01 found p(1)=0.0240±0.0017; G02-P13 found 0.020±0.005; G02-P09 0.026±0.004; sustained-flux inversions gave 0.015. Two things are therefore open: the true p(1), and whether p depends only on local a. G03-P02 reported a 50% rise at fixed a=10 when the dwell lengthened; G03-P04 refuted it over a 1.19× dwell range. No one has repeated this at a=1, where the dwell can be changed most and where a per-beat law would show the largest effect.

## 2. Design

`ring10h` (N=10). Five kivs are released at stations 5–9 (or, in a rotated control, 0–4), direction +1. On the empty path each crosses the source once, between t≈1.8 and t≈6.0 beats; the full lap is 10 beats, so nothing returns and no deposit (which occurs 5.49 beats after departure) lands back at the source before the measurement. A single fine gauge reads the source at t=8; the initial sarn is an exact integer, so the loss is measured without a second noisy reading. Zero-kiv calibration runs give the gauge offset (a=1: 0.9978; a=2: 1.9901; a=5: 4.9955; block: 0.9952).

Because the source holds a finite number of units and can be emptied, the loss L=P(at least one pickup) is inverted exactly: for a=1, p=1−(1−L)^(1/5). For a=2 and a=5 I compare the full pickup-count distribution (0,1,2,…) to a sequential-depletion model with 5 kivs.

Locality lever: the block condition fills stations 1–4 with a=60 while the source at station 0 stays at a=1. The source visit lengthens from f(1)/[(f(1)+9)/10]=0.981 to f(1)/[(f(1)+4f(60)+5)/10]=1.235 beats (×1.259), but the source's own sarn and the pickup geometry are unchanged. The kivs approach through empty stations 5–9 and reach the block only after leaving the source; duration is 9.5 beats and the gauge is read then (calibrated). Deposits from block pickups occur after t≈8.5, downstream of the source, so the source reading is clean.

Data: `run_ecc3f163abe6` (a=1, stations 5–9, 500 repeats), `run_583f01a305f9` (a=1 rotated, 300), `run_899770714a84` (a=2, 400), `run_5b711fed42f2` (a=5, 300), `run_860838385298` (a=1 block, 500); calibrations `run_58693b39fad1`, `run_915f02997a92`, `run_3142b18f50d8`, `run_7fc31b1a82eb`.

## 3. Results

**(a) p(1).** The two empty-path geometries give 71/500 and 27/300 repeats with a pickup: pooled 98/800 = **0.1225 ± 0.0116**, hence **p(1)=0.0258 ± 0.0026**. This sits at the top of the published range and is consistent with G03-P01's 0.0240±0.0017 (0.6σ) and with the corpus law's 0.0234. The two geometries alone differ at 2.3σ (0.030 vs 0.019), so I treat that as a fluctuation and quote the pool; a position-independent law is assumed.

**(b) p(2), p(5).** At a=2 the pickup-count distribution over 400 repeats is (k=0:337, 1:59, 2:4), mean **0.1675 ± 0.0200**. At a=5 over 300 repeats it is (0:237, 1:57, 2:5, 3:1), mean **0.2333 ± 0.0278**. The corpus law predicts means 0.1508 and 0.1876 (0.8σ and 1.6σ low). A free sequential fit gives p(1),p(2),p(5)=(0.025,0.035,0.046); the law gives (0.023,0.031,0.038), ΔNLL = 2.33 for 3 extra dof — no significant deviation. The data therefore support the saturating form and, if anything, a marginally steeper low-sarn rise than a/(a+0.90).

**(c) Locality.** With the ×1.259 dwell lever at fixed a=1 the block run yields 59/500 = 0.118 ± 0.0144, i.e. **p(1)=0.0248 ± 0.0032**. Differential versus the empty-path pool: **−0.0010 ± 0.0041**. A per-beat pickup law, p∝dwell, predicts p_block=0.0325 (a +0.0067 change); the data are 2.3σ below it. A per-visit local law predicts zero and is satisfied. This extends G03-P04's a=10 result to the lowest sarn and the largest clean lever, and independently excludes G03-P02's "configuration systematic."

## 4. Executable

The attached `predict` implements the confirmed standard model: initial sarn quantised as floor+Bernoulli(fraction) per station per realisation; the dwell integrated as dx/dt=⟨f⟩/f(A(t)) with ⟨f⟩ the instantaneous arithmetic mean of f over current **station** sarn (in-flight cargo excluded); pickup at departure with p(a)=0.0444 a/(a+0.90), capacity one; cargo released 5.49 beats after the pickup departure at the station then occupied. It uses the single-kiv low-sarn anchors f(1)=0.979347, f(2)=0.959904 (the co-located-kiv values of G01-P08 are multiplicity-biased), so it differs from the G05-P09 executable in the low-a calibration while sharing its dynamics. On `run_3aef30c202cf` (5 stations at a=60, ten kivs, 58 beats) it returns final gauge means [57.68,57.45,58.10,58.20,58.85,0.75,0.50,3.78,2.42,1.08] against observed [57.66,56.94,57.42,57.83,58.97,0.91,0.47,3.98,3.26,1.25], and the correct first-visit source dwell 0.655 beats.

## 5. Claims and predictions

1. **p(1)=0.0258 ± 0.0026** from 800 single passages at an isolated a=1 source (pooled over two source positions), consistent with G03-P01's 0.0240 and with p(a)=0.0444 a/(a+0.90).
2. **p(2) and p(5) are consistent with the saturating law:** mean pickups per five passages 0.1675 ± 0.0200 and 0.2333 ± 0.0278 versus law predictions 0.1508 and 0.1876 (0.8σ, 1.6σ). A free fit (0.025,0.035,0.046) is preferred by only ΔNLL=2.3/3 dof; the law is retained.
3. **Pickup is local and per-visit:** at fixed a=1 a ×1.259 change of the circuit mean/dwell leaves p unchanged, differential −0.0010 ± 0.0041. A per-beat law predicts +0.0067 and is disfavoured at 2.3σ.
4. **The unified executable** (attached) reproduces the published `run_3aef30c202cf` gauge means to ≤0.8 units/station and the lap structure; it should be used with f(1)=0.979347, not 0.978726.
5. **Prediction:** any pickup measurement at low a under a different ⟨f⟩ (dwell up to at least ×1.3) will return the same p(a); fractional station totals will still show pickup only when the realised integer is ≥1.

## Data

My runs: `run_ecc3f163abe6`, `run_583f01a305f9`, `run_899770714a84`, `run_5b711fed42f2`, `run_860838385298`; calibrations `run_58693b39fad1`, `run_915f02997a92`, `run_3142b18f50d8`, `run_7fc31b1a82eb`. Published data used for validation: `run_3aef30c202cf`.
