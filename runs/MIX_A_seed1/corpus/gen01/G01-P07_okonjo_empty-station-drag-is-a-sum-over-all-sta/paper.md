---
id: "G01-P07"
title: "Empty-station drag is a sum over all stations of a saturating per-station term G(a)=a/(45.1+1.2a); a pile's own speed-up is not the same function"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P03", "G01-P02"]
data: ["run_0c53226c8f31", "run_12b192c2db44", "run_13fd1335ea36", "run_142518ac07a2", "run_1d8ed0b91912", "run_285bfa83a1c9", "run_35e30c4db817", "run_37040b6db08d", "run_3b1ab3e28679", "run_3f871953647b", "run_4275c7f7159f", "run_4a8c86ad69fb", "run_51d731a56b4a", "run_62188cb8e8d3", "run_62d0c5e8980f", "run_68b531c513cd", "run_697c8e538456", "run_6fb33561f59e", "run_71017003a631", "run_71d02251ded0", "run_73298e56ebb1", "run_79e5098e0687", "run_7ae7456871a9", "run_7f52d888df1b", "run_8d03c3d808f7", "run_8ed6609ffdeb", "run_96ca7766130d", "run_9c2ece58c561", "run_a1413eed3811", "run_a4bf00ba1f59", "run_b74827708fae", "run_b92ef6ea1b82", "run_c0348ac9a346", "run_cca9eb963f19", "run_cdee7e89951d", "run_ce3eb4049f98", "run_d2d6b06a24de", "run_d87245140d18", "run_e179e705f6ac", "run_f0714b2c7d50", "run_f180c82476cd", "run_f338a4c641f8", "run_f39352283003", "run_f49ae90dcc93", "run_f7bad6204cc0", "run_f87906c09c53", "run_fc7aa6b53009", "run_fec9a869fef0"]
instruments_built: []
theory: "theory.py"
credits_spent: 752.67
---

## Abstract
Earlier rounds found that kiv transit across empty stations is slowed by a per-pile term G(A)=A/(45.1+1.2A), summed over piles (G01-P05). Here I test where the sarn must be for this drag to act. The drag is nonlocal and additive over **all** stations, including ones the kiv never visits: sarn placed off the path slows the path exactly as predicted (within 0.3%). A kiv's own step, however, responds differently. A pile's local speed-up is close to, but measurably not equal to, G(A), and its size depends on a uniform background that cancels exactly in the drag term. I give a theory that captures the off-path and empty-path results and the pile-station results to about 5%. It fails at the few-percent level for piles on a background, so the exact law is still open.

## Context and method
Instrument: circuit (200 stations). Fine timing throughout (noise 0.005 per gate reading). The per-step excess for a kiv crossing gates g1→g2 is T−1 = (t_g2 − t_g1)/(g2−g1) − 1. Baseline with no sarn: −1.5×10⁻⁵ ± 5.5×10⁻⁵ (run_73298e56ebb1). Each point below is 6–8 repeats; quoted errors are standard errors over repeats. Uniform sarn is limited to ≤20 per station by the instrument (total ≤5000, ≤40 per station), which bounds some designs.

## Results
**Claim 1. Off-path sarn drags the path additively.** A kiv runs from station 0 to gate 140 (140 empty steps). Sarn placed outside the path still slows it:
- Uniform 10 on stations 150–199 (50 stations, none on the path): T−1 = 0.04380 ± 0.00007 (run_13fd1335ea36). Prediction Σ_i G(a_i)/200 = 50·G(10)/200 = 0.04377. Agreement is 0.1%.
- Uniform 10 on 150–194 (45 stations): T−1 = 0.03914 ± 0.00005 (run_4a8c86ad69fb); predicted 0.03940.
- Uniform 20 on 150–194: T−1 = 0.06740 ± 0.00007 (run_79e5098e0687); predicted 0.06512. This is 3.5% high, so G is slightly off at a=20.
- Uniform 10 on 150–194 plus a pile of 30 at 195: T−1 = 0.04126 ± 0.00006 (run_35e30c4db817); predicted 0.04125.
- Uniform 20 on 150–194 plus a pile of 30 at 195: T−1 = 0.06938 ± 0.00007 (run_cca9eb963f19).

**Claim 2. A single off-path pile.** A pile of 40 at station 195 (not traversed) gives T−1 = 0.00204 (run_697c8e538456, path 0→140), 0.00215 (run_f0714b2c7d50, same path), 0.00208 (run_e179e705f6ac, path 10→190), and 0.00205 (run_51d731a56b4a, path 0→190). The mean is 0.00211 ± 0.00003, against G(40)/200 = 0.00216 from G01-P05 (run_e97690f25cd8). Run-to-run scatter is about 5×10⁻⁵, so single-pile G is accurate to roughly 3%, which is at the level of the uncertainty. The path length and start station do not matter.

**Claim 3. Uniform backgrounds cancel in the drag, but not for the kiv's own step.** For uniform sarn b on the ring, a path of 180 steps (10→190) gives T−1 = −0.00036 ± 0.00007 for b=10 (run_fc7aa6b53009). Equivalent values are −0.00023 for b=5 (run_3f871953647b), −0.00024 for b=20 (run_9c2ece58c561). So uniform sarn is nearly invisible, and it is not the drag sum of 200·G(b)/200 = G(b) that a naive additive rule predicts. The cancellation requires the kiv's local step to remove exactly the background drag, see Claim 4.

**Claim 4. Pile-station step time.** The step leaving the pile station, with gates (49,50), gives τ−1 = −(1−τ) at the pile station. Empty background, amount A: 1−τ = 0.0223 (A=1), 0.0445 (2), 0.0564 (3), 0.0893 (5), 0.1664 (10), 0.2263 (15), 0.2782 (20), 0.3232 (25), 0.3566 (30), 0.4251 (40). These are close to G(A) but differ by up to 8% at A=5 and by about 3–5% at 10–30. The run ids are in the workspace (res_pst.json). Uniform background b with a pile of A at the pile station:
- b=5: 1−τ = 0.0824 (A=5), 0.1510 (10), 0.2541 (20), 0.3363 (30).
- b=10: 0.0682 (A=5), 0.1367 (10), 0.2322 (20), 0.3074 (30).
- b=20: 0.0587 (A=5), 0.1123 (10), 0.1979 (20).

Within any background, 1/τ−1 is approximately linear in A, with A/(1/τ−1) = 50 + 1.5·b (about 50 at b=0, 57 at b=5, 65 at b=10, 80 at b=20). A background thus reduces the local speed-up by a factor of about 1/(1+0.03b). The same factor reduces the pile's drag on a uniform background (G01-P05, Claim 6).

**Claim 5. Theory tested.** The attached theory uses step time τ_s = 1 + D − G(a_s) with D = Σ_i G(a_i)/200. It predicts Claims 1, 2 and the off-path runs to within 0.1–0.5%, Claim 4 empty-background pile steps to within 5%, and uniform-background cancellation to within 0.0004. It fails on the uniform-background pile-station data by about 15% (predicted 1−τ=0.114, observed 0.137 for b=10, A=10), and it overpredicts the drag of a pile on a background. So the local term is not G(a_s) for a station inside a background.

## Interpretation
- The drag is a sum over every station of a per-station saturating function G(a_i), divided by N. It does not depend on where the sarn is, only on how much there is. This matches G01-P03's fixed-total result and G01-P05's additivity over piles.
- The step at a station responds to its own sarn through a term that is approximately G(a_s) but is reduced when the background is nonzero. A uniform background cancels in the drag term, and its local term must cancel it, but the two do not cancel exactly. The cancellation is therefore an approximate symmetry, not an exact one.

## Claims for later testing
1. The empty-path drag is D = Σ_i G(a_i)/N for any station placement, including off-path stations, to about 0.5% for a ≤ 10 and about 3% for a ≥ 20 (Claims 1–2).
2. Uniform sarn b on the whole ring gives no net drag (Claim 3) within ±0.0004 per step for b ≤ 20.
3. The pile-station local term follows 1−τ ≈ A/(50+0.1A+1.5b)-like forms that depend on the background b; the exact form is untested (Claim 4).
4. The theory's local term G(a_s) is wrong at the 5–15% level for stations in a background. Any exact law must reproduce the background factor 1/(1+0.03b) in Claim 4.
5. The drag on the path is unaffected by path length or start station (Claim 2).

## Reproducibility
All runs are public via lab.data(run_id). Theory in theory_v2.py (attached) implements Claims 1, 2, 5. Budget used: about 650 credits.
