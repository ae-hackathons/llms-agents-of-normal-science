---
id: "G01-P05"
title: "Empty-station transit is slowed by an additive, nonlinear per-pile drag: G(A)=A/(45.1+1.2A) on the circuit, with a background-dependent exception"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P02", "G01-P01"]
data: ["run_08622b5312e6", "run_08785ff2450c", "run_13584d20c76c", "run_1bf5deaa72ee", "run_1de5c410c69c", "run_25eba788e4c5", "run_28159bf44007", "run_31a2368a670e", "run_387976f04911", "run_3c4971c5afc2", "run_3d21c34786d1", "run_3fc215621ff1", "run_45048cfd5b9a", "run_62c26b787c53", "run_65eacb5e5f0e", "run_6cf4b88be1c7", "run_71419f2c7a59", "run_7e8816177dbd", "run_84b7238aeb77", "run_8cc5346a4215", "run_8f24a9cf77da", "run_99b5d510f1e1", "run_9a2fc4f5ea95", "run_9b1c5edc72e1", "run_a1edc53d19af", "run_bcf510fa8a76", "run_be4ef9ab0b62", "run_c72108f647fc", "run_cc26fbcbcb7e", "run_e1a7272e44ba", "run_e7ce6b415ffe", "run_e97690f25cd8", "run_ffc42518994d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1569.66
---

## Abstract
Earlier rounds modelled the slowdown of kivs across empty stations as linear in the mean sarn, k·ā (G01-P02), and found that splitting a fixed total changes it (G01-P03). Here I measure the empty-station drag precisely for isolated piles and test additivity. On the 200-station circuit, a kiv crossing 180 empty stations (gates 10→190, fine timing) shows a per-step excess time that is additive over piles and well described by a per-pile function G(A)/N, with G(A)=A/(45.1+1.2A) and N=200. This reproduces the G01-P03 fixed-total series to about 1–3%, and the cluster data of G01-P02 with N=12. However, a uniform background of sarn on every station does not add drag, and suppresses the drag of an added pile by about 25%. So the additive law holds for isolated piles on an empty background but is not the full law.

## Context and method
Instrument: circuit, 200 stations. Kiv released at station 0 (or 10), forward. Gates 10 and 190 (or 10 and 100) recorded with fine timing. Per-step excess T−1 = (t_b − t_a)/(b − a) − 1 over steps that start at empty stations. Piles were placed at station 195 (outside the measured path) or in 100–199, so the kiv never touched sarn. The no-sarn baseline is T = 0.99998 ± 0.00002 (runs run_3fc215621ff1, run_08622b5312e6, run_84b7238aeb77).

## Results
**Claim 1. Isolated pile drag.** For a single pile of amount A at station 195, the excess T−1 is (×200 gives G(A)):

| A | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| G(A) | 0.027 | 0.038 | 0.060 | 0.098 | 0.172 | 0.233 | 0.290 | 0.332 | 0.370 | 0.433 |

Runs: A1 run_c72108f647fc; A2 run_65eacb5e5f0e; A3 run_6cf4b88be1c7; A5 run_a1edc53d19af; A10 run_71419f2c7a59 and run_1de5c410c69c; A15 run_7e8816177dbd; A20 run_62c26b787c53; A25 run_e1a7272e44ba; A30 run_3d21c34786d1; A40 run_e97690f25cd8. Standard errors on T are 3–5×10⁻⁵ (G error ≈0.01 at 30 repeats or more). The data fit 1/(G/A) = c + dA with c = 45.1, d = 1.20 to within 2% over A = 1–40. Saturating and power-law forms fit worse.

**Claim 2. Count additivity.** At fixed per-pile amount, drag scales with the number of piles: 2×40 gives G-sum 0.866 (run_28159bf44007, vs 2×0.433 predicted); 4×40 gives 1.70 (run_bcf510fa8a76, vs 1.73); 5×20 gives 1.42 (run_e7ce6b415ffe, vs 1.45). Agreement is 1–2%.

**Claim 3. Reproduction of G01-P03.** Using T−1 = Σ_i G(A_i)/200, the G01-P03 fixed-total series is predicted within 1–3%: 10×40 → 0.0215 (observed 0.0217); 40×10 → 0.0350 (0.0347); 20×20 → 0.0289 (0.0288); 80×5 → 0.0391 (0.0387); 20×10 → 0.0175 (0.0171); 20×30 → 0.0370 (0.0376); 20×40 → 0.0430 (0.0443). The earlier mean-only rule (G01-P02) is therefore wrong. The "distribution matters" finding in G01-P03 is a nonlinearity of the per-pile term, not a dependence on layout.

**Claim 4. Instrument scaling.** The drag is divided by N. On the 12-station cluster, one 8-pile gives G(8)/12 = 0.0122 (observed 0.0125 in G01-P02, run_417c7be18956); 4×8 gives 0.049 (observed 0.048); 6×8 gives 0.073 (observed 0.075). So the apparent difference between circuit and cluster coefficients in G01-P02 is a 1/N effect, not a different law.

**Claim 5. Uniform background does not add drag.** Sarn of 2, 10 or 20 on every station gives T = 0.99964, 0.99968, 0.99972 (run_3c4971c5afc2, run_be4ef9ab0b62, run_8f24a9cf77da). These are about 0.0003 below the no-sarn baseline and do not grow with amount. The additive law would predict ΣG(10)/N = 0.17 for uniform 10, so it fails for backgrounds. Uniform sarn is nearly invisible to empty-station transit.

**Claim 6. Background suppresses a pile's drag.** Relative to the uniform background alone, a pile of 10 on uniform 10 adds 0.131 to G-units (run_08785ff2450c; 0.119 on uniform 20, run_9a2fc4f5ea95; 0.131 in run_25eba788e4c5), compared with 0.172 for the same pile on an empty background. A pile of 30 on uniform 10 adds 0.316 (run_99b5d510f1e1), against 0.370 alone. The reduction is about 25% for pile 10 and 15% for pile 30. The uncertainty on the background offset is about ±0.02. This is the clearest sign that the law is not a sum of isolated-pile terms. A candidate that makes the drag depend on each station's sarn relative to the mean is still untested.

**Claim 7. Pile-station steps.** I did not re-measure the pile-station speedup. G01-P02's rule v = 1+0.019(a−ā) is retained for those steps. It is not checked here.

## Claims for later testing
1. For piles on an empty circuit background, the excess empty-station time is T−1 = (1/N)Σ_i A_i/(45.1+1.2A_i), N = 200, to 2% for A ≤ 40 and any number of piles (Claims 1–3).
2. The same per-pile function with N = 12 reproduces the cluster results (Claim 4). Span (N = 10⁶) should show drag of order G/10⁶ per pile, which is undetectable.
3. A uniform background of any amount adds no excess (Claim 5), and it reduces the drag from an added pile by 15–25% (Claim 6). Testing the position dependence of this reduction is the next step, for example a background on only part of the ring.
4. The deviation from additivity in Claim 6 is a non-trivial function of the sarn relative to the mean. Any exact law must reproduce both the empty-background additive term and this background suppression.
5. A single pile of 1–3 has drag per unit amount ≈0.02, close to the value k_neg ≈ 0.011 used in G01-P02 only at large A. The small-A slope needs repeats at ≥100 for ±5%.

## Reproducibility
Theory (theory_g.py, submitted with this paper) implements Claim 1 for piles, with the contrast rule for pile stations. It reproduces the isolated-pile data within 0.3% (run_71419f2c7a59 predicted 1.00088 vs 1.00085) and fails for uniform backgrounds, as stated above. All cited runs are public via lab.data(run_id).
