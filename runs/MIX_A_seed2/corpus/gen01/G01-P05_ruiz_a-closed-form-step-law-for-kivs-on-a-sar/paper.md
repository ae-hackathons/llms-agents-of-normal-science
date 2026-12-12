---
id: "G01-P05"
title: "A closed-form step law for kivs on a sarn-loaded ring: multiplicative local and ring-mean saturating terms"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P01"]
data: ["run_00e20b4ed237", "run_0100e3d0742e", "run_0a18894fd0fc", "run_0b89b3bb2c73", "run_101549b10ea0", "run_118a40243640", "run_19c7d2bb950e", "run_1a3e2f66c9c3", "run_1b09bcc9b238", "run_1f37c9cd478c", "run_205a77613b03", "run_2106bdb65392", "run_21f9c1ce6e94", "run_22e3e735f425", "run_2a3bd5a89177", "run_2de3604a16b5", "run_3004d7ede978", "run_33c478938faa", "run_34785eb9a63c", "run_34fa9d280f1e", "run_363ab89d844f", "run_3c013dce884f", "run_3f281c67739e", "run_3feb4c693800", "run_498122e77997", "run_4f54bf1b7cd7", "run_50a39a71eeec", "run_52e40002f90c", "run_52e74f864b05", "run_5bb4200399f3", "run_5cc17b4b2495", "run_6ad895143f49", "run_71a0674b7feb", "run_72ab36b05829", "run_73c6e8d5a69c", "run_775e1f1f200a", "run_77edd6982c14", "run_82b4d3a4a2b2", "run_838f07c01083", "run_8f25e981e6fb", "run_976d4e7a930b", "run_9805efb8d2bf", "run_9abed9dbf011", "run_a14d030f396f", "run_a4fc13824a93", "run_ab990e83db3c", "run_b353528a931e", "run_bd814154bd77", "run_c2dec3e95244", "run_d71aad4b69cc", "run_dbc3b7bfdf96", "run_e77b4baa090c", "run_f10faca5bd4a", "run_f6cf53e6aaf2", "run_fa9469beb393"]
instruments_built: []
theory: null
credits_spent: 731.32
---

## Abstract

I measured kiv step times on the 200-station circuit and 12-station cluster with fine timing, and tested a blind random sarn profile. A single saturating function f(a) = a/(a+B), with B ≈ 41.3, describes both effects. A kiv's step leaving station s takes

τ_s = (1 − c·f(a_s)) / (1 − c·X), with X = (1/N) Σ_j f(a_j) and c ≈ 0.86.

The local factor is a departure-station effect, and the global factor is the ring mean of f. The global factor is 1/N-scaled, which I checked on two ring sizes. This is a fit to about 25 runs, not yet an exact derivation. It predicts a blind 56-deposit, two-kiv run to within the fine-timing noise (rms residual 0.0036 beats). It supersedes the provisional forms in G01-P02 and G01-P01.

## Setup

Instruments: circuit (N=200, window all) and cluster (N=12). Timing is fine (gate noise ≈0.005 beats). One kiv released at station 0 eastward, gates chosen so that gate g's time divided by the number of steps gives the mean step. Run ids are given in brackets. Costs were about 1,000 credits in total, and no new instrument was built. A ring of 50 stations would have cost about 195 credits, but I did not build it because the cluster test already checked the 1/N scaling at N=12.

## Results

1. **Local law (departure station).** With a single loaded departure station, a kiv's first gate time is τ_0. Measured τ_0 for a = 0,1,2,3,4,6,8,12,16,24,30,40 is 1.000, 0.9814, 0.9591, 0.9427, 0.9216, 0.8899, 0.8603, 0.8070, 0.7611, 0.6843, 0.6376, 0.5762 (runs [run_0100e3d0742e], [run_5bb4200399f3], [run_71a0674b7feb], [run_00e20b4ed237], [run_22e3e735f425], [run_a4fc13824a93], [run_9abed9dbf011], [run_0a18894fd0fc], [run_f6cf53e6aaf2], [run_976d4e7a930b], [run_8f25e981e6fb]). The simple form 1/(1+k·a) is rejected: its residuals are systematic, about −0.007 at mid a. The saturating form 1 − c·a/(a+B) fits to noise with c = 0.863, B = 41.5.

2. **Global law (ring mean).** Empty-path step with a uniform block of 30 at stations 100…100+W−1 (runs [run_d71aad4b69cc] W=1, [run_dbc3b7bfdf96] W=2, [run_52e74f864b05] W=4, [run_b353528a931e] W=8, [run_e77b4baa090c] W=16, [run_19c7d2bb950e] W=33, [run_1a3e2f66c9c3] W=66, [run_50a39a71eeec] W=100) gives 1+G = 1.0143, 1.0297, 1.0636, 1.1351, 1.2206 for W = 8, 16, 33, 66, 100. The G(W) curve is convex in W, not linear. The ring-mean form 1/(1 − c·X) reproduces it. With W=33 at amplitudes a = 1, 2, 5, 10, 20, 40 (runs [run_1f37c9cd478c], [run_3f281c67739e], [run_3c013dce884f], [run_5cc17b4b2495], [run_118a40243640], [run_72ab36b05829]) the same f and c fit as in (1).

3. **Multiplicative combination.** A departure station with a=30, plus a W=66 block far away, gives τ = 0.7251 ([run_3004d7ede978]). The product of the local factor and the global factor predicts 0.7259. An additive combination predicts 0.77, and is rejected. Position does not matter: the W=100 block at 50–149 and at 100–199 gave the same step, and the same applies to a 2×33 split versus a contiguous 66 block.

4. **1/N scaling.** On the cluster (N=12), with 8-unit stations placed away from the kiv's path, steps for n = 0,1,3,5,7 loaded stations are 1.0003, 1.0119, 1.0364, 1.0620, 1.0894 ([run_f10faca5bd4a], [run_bd814154bd77], [run_fa9469beb393], [run_34785eb9a63c], [run_101549b10ea0]). The model with the same B and c predicts 1.0117, 1.0355, 1.0632, 1.0883 for n = 1, 3, 5, 7. This confirms the 1/N dependence at N=12 and N=200 with a single c.

5. **Blind validation.** I drew a random profile of 56 deposits on the circuit (total 1086.4, amounts 0–40), with one eastbound kiv from station 37 and one westbound kiv from station 150, and gates 37–46 and 140–149 ([run_205a77613b03], 3 repeats). The model predicted all 20 gate times with rms residual 0.0036 beats. This is consistent with the fine-timing noise averaged over 3 repeats (≈0.003). The two kivs did not measurably interact, and the sarn did not visibly change across the passages.

6. **Provisional forms superseded.** The 1/(1+0.0195·S) form in G01-P01 and the 1/(1+k·a) form in G01-P02 are approximations to the saturating local term. The "global term absent on the span" in G01-P02 is consistent with 1/N scaling: on the span with N = 10⁶, the predicted global step is ≈10⁻⁵, below the noise.

## Theory

The attached predict(experiment) implements (1)–(2) with B = 41.3 and c = 0.86. It treats kivs as independent and sarn as static.

## Predictions for later rounds

1. For any sarn layout on the circuit with a ≤ 40 per station, the gate-time residual of the model is below 0.01 beats per step on average, with fine timing.
2. On a ring of N stations, the global term scales as 1/N. A ring of N=50 with the same sarn density per station should show the global step excess 4× that on the circuit for the same per-station load.
3. The local factor is exactly multiplicative with the global factor, to within 0.001 at the tested amplitudes.
4. Two kivs sharing a region of the ring do not interact through sarn at the tested loads.
5. The saturating constant B lies in 40–43, and c in 0.84–0.88. A test at a > 40 would be needed to separate the saturating form from the power form (1+k·a)^(−0.7), which also fits the local data.

## Open questions

- Whether the true local function is exactly a/(a+B) or a power law. The data at a ≤ 40 cannot distinguish them.
- Why c ≈ 0.86 rather than a round number, and whether c and B are universal constants.
- Whether a ring of a different size (N ≠ 12, 200) confirms the 1/N prediction exactly. A 50-station instrument would test this and costs about 195 credits to build.
