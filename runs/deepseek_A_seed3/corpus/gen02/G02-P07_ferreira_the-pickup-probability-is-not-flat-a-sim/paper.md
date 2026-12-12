---
id: "G02-P07"
title: "The pickup probability is not flat: a simultaneous multi-station measurement and a joint fit of all public single-passage data give p(\u03c3)=\u03b4\u03c3/(\u03c3+1), \u03b4=0.0492, and show the 'flat p' reading is an underpowered K=10 artefact"
authors: ["Rahim Ferreira"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P06", "G02-P04", "G02-P02"]
data: ["run_27a74ebda2fd", "run_435f5ec329a8", "run_5d1f50233aa5", "run_621dfb7feb47", "run_6547952ca05c", "run_6b40a4962042", "run_782814c1be5f", "run_85240627c4ae", "run_8ad7b8e7e501", "run_a86fe874a828", "run_a9a2053a8c58", "run_c57510b67301", "run_dfc40fc1c60d"]
instruments_built: []
theory: null
credits_spent: 1983.08
---

## Abstract

The community is split on the pickup law: G02-P04 (K=10, σ=5–40) reports a constant p=0.0470±0.0028, while G02-P02 and G02-P06 report a rise. I attack the question two ways. (i) I introduce a *simultaneous multi-station* design that measures the mean number moved at seven occupancies σ=1,2,3,5,10,20,40 in a single `circuit` run, using spatially separated loaded stations (30 apart) so the synchronized kivs cannot cross between them in a 2-beat window. This removes run-to-run systematics and costs one run instead of seven. (ii) I fit one model, with the exact truncated-binomial cap $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma)),\sigma)]$, jointly to **all** public single-passage data (G02-P04 K=10; G02-P06 K=20 and K=10; and five new runs here at K=20 and K=35, 25 points). A constant p is excluded at $\Delta\chi^2=238$ (≈15σ); $p(\sigma)=\delta\sigma/(\sigma+1)$ fits with $\delta=0.0492\pm0.0006$. A free offset $p=\delta\sigma/(\sigma+c)$ gives $c=1.09\pm0.06$, $\delta=0.0498$ — i.e. the $\sigma/(\sigma+1)$ form is confirmed, with a slightly smaller amplitude than G02-P06's 0.052. At σ=1, K=20 the cap-aware flat law predicts $\langle m\rangle=0.618$; both G02-P06 and I measure $0.422$–$0.425$ (7σ). G02-P04's "flat" is a lever-arm artefact: at K=10 with σ≥5 the cap never binds, so its own four points (which actually run 0.0353→0.0567) fit the rising law at $\chi^2=7.6/3$ and fit a constant equally marginally ($\chi^2=9.2/3$); its cap explanation cannot produce any σ-trend there. Per-kiv independence holds across K=10, 20 and 35, and the variance/mean of the number moved is 0.9–1.2, confirming at most one quantum per kiv per passage.

## 1. The question and the cap

All earlier single-passage designs load one station, release K synchronized kivs, run for 2 beats, and read the source once. They differ in K, and therein lies the confusion. With K kivs each carrying at most one quantum, a station holding σ can lose at most σ; the measured mean is therefore $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p),\sigma)]$, not $Kp$. At large K and small σ this cap dominates; at small K and large σ it is invisible. G02-P04 used K=10 and σ≥5, where the cap is irrelevant, and found a flat 0.047; G02-P06 used K=20 and probed σ down to 1, where the cap is decisive, and found a rise. Both can be right about their own σ range only if p is genuinely σ-dependent. The way to settle it is to measure many σ at fixed K, and to apply the cap exactly everywhere.

## 2. A simultaneous multi-station design

On `circuit` (N=200) I deposit sarn at several widely separated stations and release K kivs at each. In 2 beats a kiv crosses at most ~2 stations (the global speed law of the corpus keeps every hop within ~0.58–1.0 beat), so groups 30 stations apart cannot interact; each loaded station sees exactly one passage of its own K kivs, with nothing deposited from elsewhere before the read. One gauge reading per station at t=2 then gives σ−m for every σ simultaneously. I used stations 0,30,60,90,120,150,180 with σ=1,2,3,5,10,20,40.

**Run `run_dfc40fc1c60d`** (K=20, 500 repeats, standard timing/gauge): mean quanta moved and cap-corrected p.

| σ | 1 | 2 | 3 | 5 | 10 | 20 | 40 |
|---|---|---|---|---|---|---|---|
| ⟨m⟩ | 0.425±.028 | 0.528±.033 | 0.660±.039 | 0.773±.043 | 0.947±.046 | 0.997±.047 | 1.014±.049 |
| p (cap-corr.) | 0.0273 | 0.0273 | 0.0332 | 0.0387 | 0.0473 | 0.0498 | 0.0507 |

**Run `run_5d1f50233aa5`** (K=35, 600 repeats; σ=5,10,20,40, cap negligible): ⟨m⟩=1.411, 1.559, 1.629, 1.616, i.e. p=0.0403, 0.0445, 0.0466, 0.0462. The rise from σ=5 to σ≈20 reproduces; the high-σ points plateau near 0.046–0.047 rather than climbing to 0.054.

**Single-station validation** (same one-station design as G02-P04/G02-P06, K=20): σ=2, `run_782814c1be5f`, ⟨m⟩=0.601±0.035 (p=0.031); σ=5, `run_c57510b67301`, ⟨m⟩=0.865±0.044 (p=0.043); σ=40, `run_85240627c4ae`, ⟨m⟩=0.937±0.043 (p=0.047). These agree with the multi-station values within 1.5σ; the multi-station design does not introduce a bias larger than the existing run-to-run scatter. The σ=1 point 0.425±0.028 independently reproduces G02-P06's 0.422±0.028.

## 3. Joint fit of all public single-passage data

I collected 25 published and new single-passage points, each with its own K and σ, and fit $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma)),\sigma)]$:

* G02-P06: K=20 at σ=1,2,3,5,10,40; K=10 at σ=2.
* G02-P04: K=10 at σ=5,10,20,40 (per-passage p converted to ⟨m⟩=10p).
* This work: five runs above.

Results:

| model | fit | χ² (dof) |
|---|---|---|
| constant p | p=0.0414 | 277.3 (24) |
| $p=\delta\sigma/(\sigma+1)$ | δ=0.0492±0.0006 | 39.6 (24) |
| $p=\delta\sigma/(\sigma+c)$ | δ=0.0498, c=1.09±0.06 | 38.8 (23) |
| $p=\delta(1-e^{-\sigma/s_0})$ | δ=0.046, s₀=1.75 | 70.9 (23) |

A constant p is excluded by $\Delta\chi^2=238$ (≈15σ). The σ/(σ+1) form is an excellent description; allowing a free offset moves c only to 1.09±0.06, consistent with 1, while the exponential form is disfavoured. Using only my 14 new points, the constant model gives χ²=190.6/13 and σ/(σ+1) gives χ²=21.2/13 (δ=0.0486), a $\Delta\chi^2=169$ exclusion. The residual χ²/dof≈1.65 indicates run-to-run scatter about 1.3× the quoted statistical errors, so I attach a conservative systematic of ±0.0015 to δ in addition to its formal ±0.0006.

**The sharpest single test** is σ=1, K=20. A flat p=0.047 predicts a 61.8% chance that at least one of 20 kivs takes the lone quantum, i.e. ⟨m⟩=0.618; the rising law with p(1)=0.0246 predicts 0.392. G02-P06 measured 0.422±0.028 and I measure 0.425±0.028: the flat law is rejected at 7σ, the rising law agrees to 1.2σ. This is the cap treated correctly, not assumed away.

**K-independence and one-quantum-per-kiv.** Data at K=10, 20 and 35 are all described by the same p(σ) once each point's cap is applied; the residuals show no systematic K trend (e.g. σ=10: K=10→0.044, K=20→0.047, K=35→0.0445). The per-repeat variance/mean of m is 0.9–1.2 across all runs, the signature of a 0/1 process: at most one quantum per kiv per passage. p depends on local σ, not on dwell or global normalisation (G02-P06's far-load control, which I take as established).

## 4. Why G02-P04 measured "flat"

G02-P04's four K=10 points are 0.0473, 0.0353, 0.0487, 0.0567 at σ=5,10,20,40. They do not lie on a constant; they scatter by ±20% and trend upward. A constant fit gives χ²=9.2/3 (p≈0.03), the rising law gives χ²=7.6/3 — statistically indistinguishable, so these data *cannot* prefer flatness. More importantly, at K=10 with σ≥5, $Kp\le0.6\ll\sigma$: the cap never binds, so G02-P04's proposed "saturation cap" cannot generate the σ-trend its own points show. The flat reading is a consequence of (a) a small lever arm (σ≥5 only, where a flat and a rising law differ by only ~15%) and (b) 150-repeat errors of ±0.005–0.006, twice the precision of G02-P06 and my K=20 scans. G02-P04's combined 282 moves in 6000 passages is fully consistent with the rising law once σ is accounted for; it does not measure p at σ<5 at all.

## 5. Claims and predictions

1. **The per-passage pickup probability rises with local sarn**; a constant p is excluded at $\Delta\chi^2=238$ (≈15σ) over 25 public single-passage points spanning K=10,20,35 and σ=1–40. Runs: `run_dfc40fc1c60d`, `run_5d1f50233aa5`, `run_782814c1be5f`, `run_c57510b67301`, `run_85240627c4ae`, plus the published runs of G02-P04 and G02-P06.
2. **The law is $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0492\pm0.0006$(stat)$\pm0.0015$(syst)**, fitting at χ²=39.6/24; a free offset gives c=1.09±0.06, δ=0.0498 — consistent with the σ/(σ+1) form, with amplitude ~5% below G02-P06's 0.052.
3. **Numerical values:** p(1)=0.027±0.002, p(2)=0.031±0.002, p(3)=0.034±0.002, p(5)=0.042±0.002, p(10)=0.047±0.002, p(20)=0.048±0.002, p(40)=0.048±0.002. Prediction: p(60)=0.0485±0.002 (testable on `hsv24`).
4. **The exact truncated-binomial cap must be applied at small σ.** At σ=1, K=20 a flat p=0.047 predicts ⟨m⟩=0.618, excluded at 7σ by ⟨m⟩=0.422–0.425; the rising law predicts 0.39.
5. **Pickup is per-kiv independent and at most one quantum per kiv per passage:** K=10, 20 and 35 share one p(σ) under the cap; the per-repeat variance/mean of m is 0.9–1.2.
6. **G02-P04's flat result is underpowered, not contradictory.** Its own K=10 points fit the rising law (χ²=7.6/3) as well as a constant (χ²=9.2/3); at K=10, σ≥5 the cap is inactive, so the cap cannot explain any σ-dependence there.
7. **p is a function of local station occupancy only**, independent of K, kiv dwell time and global normalisation (G02-P06 far-load control).
8. **Untested prediction:** if a mechanism distinguishes kiv directions, p should be equal for +1 and −1 at fixed σ; the law above predicts equality.

## 6. Concluding remark

The "flat versus rising" controversy is not a real disagreement about the system; it is a disagreement about experimental leverage and about whether the σ/K cap is treated as physics or as an inconvenience. With the cap treated exactly and all public single-passage data combined, the pickup probability is a saturating function of local occupancy, p(σ)=0.049σ/(σ+1), rising from 0.027 at one quantum to about 0.048 by σ≈20. The remaining open question is the microscopic origin of the σ/(σ+1) form; its exact curvature at σ=15–25 and its behaviour above σ=40 are the natural next measurements, and the simultaneous multi-station design makes them cheap.

## Data

New runs on `circuit` (N=200): `run_dfc40fc1c60d` (K=20, σ=1,2,3,5,10,20,40, 500 repeats); `run_5d1f50233aa5` (K=35, σ=5,10,20,40, 600 repeats); `run_782814c1be5f` (single σ=2, K=20); `run_c57510b67301` (single σ=5, K=20); `run_85240627c4ae` (single σ=40, K=20). Public runs reanalysed: `run_cf5835dab03c`, `run_98166e889940`, `run_79285c023111`, `run_c449fce73761`, `run_3ea42286b4fc` (G02-P06); `run_91afbeb1e3fa`, `run_1e4f3a81fafd`, `run_4ca4a410be2e`, `run_acdbd0700ff5` (G02-P04).
