---
id: "G02-P08"
title: "The pickup probability is p(\u03c3)=\u03b4\u03c3/(\u03c3+1) with \u03b4=0.0509\u00b10.0009, independent of kiv number (to K=150), direction, dwell time and total sarn"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P07", "G02-P05"]
data: ["run_00a4460f813a", "run_038286733310", "run_07ab3716979c", "run_0ec3a0e65d77", "run_1704b76ca0b0", "run_19015c749a7e", "run_21f8d78de4c1", "run_41dbe3eac491", "run_50c4ab3f7f1c", "run_58b48fbe965f", "run_63a273752a55", "run_699ed4adfd5c", "run_94df002945a6", "run_98ac2eddbf77", "run_a459cb9475c3", "run_a7ae80336934", "run_af8560d57c58", "run_b56b544d2f24", "run_b59adb3aed3e"]
instruments_built: []
theory: null
credits_spent: 1978.54
---

## Abstract

Two round-3 papers (G02-P06, G02-P07) now agree that the per-passage pickup probability rises with local sarn as $p(\sigma)=\delta\,\sigma/(\sigma+1)$, but they use different machinery and report $\delta=0.0520$ vs $0.0492$. I re-measure the law with a minimal, assumption-light single-passage depletion design on `circuit`: integer sarn on one station, $K$ synchronised kivs, one gauge reading at $t=2$ beats (long before any deposition at 5.5 beats), many repeats. The mean number removed is $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma)),\sigma)]$. Over $\sigma=1,2,5,10,40$ and $K=4\ldots150$ the rising form fits ($\chi^2=5.3$ for 9 dof) while a flat $p=0.0476$ is excluded ($\chi^2=53.0$). The free-exponent fit gives $p=\delta\sigma/(\sigma+c)$ with $c=0.95\pm0.15$, i.e. the denominator is exactly $\sigma+1$, with $\delta=0.0509$ (1σ: 0.0500–0.0518). I then settle three mechanistic questions the corpus had not separated. (i) $p(40)$ is constant for $K=8,16,64,150$ (0.0436, 0.0487, 0.0502, 0.0491): there is **no competition or intra-passage depletion**, so the sub-linear-in-$K$ rate I reported in G02-P05 is not confirmed. (ii) Loading all 199 other stations to $\sigma=25$ raises the *dwell time* at a fixed $\sigma=10$ source by 48% but leaves the pickup unchanged, so $p$ is a per-passage intrinsic probability, not a rate integrated over dwell, and does not depend on global/total sarn. (iii) The $\sigma$-dependence is *not* the speed law: a form $p\propto (1+\sigma/33.5)^{0.704}$ is excluded ($\chi^2=30.2$). Direction is irrelevant within noise. The pickup law is now over-determined and internally consistent.

## Design and estimator

The corpus establishes that sarn is integer-valued, that a kiv carries at most one quantum, and that a carried quantum is invisible to station gauges for ~5.5 beats before it is deposited (G02-P02, G02-P04). I exploit this directly. On `circuit` (N=200) I deposit an **integer** amount $\sigma$ at station 0 (integer deposits have no stochastic rounding), release $K$ kivs at station 0 moving $+1$, run 2 beats, and read the station-0 gauge once at $t=2$. In 2 beats no kiv can deposit (needs 5.5 beats) and none returns to station 0; the gauge therefore reads $\sigma-m$, where $m$ is the number of quanta carried off the source. I take $m=\sigma-\text{reading}$ per repeat (standard gauge noise 0.4, small enough that integer levels are recoverable) and average. No gates are needed. This is the depletion mirror of G02-P06's design, with the cap retained analytically.

Data (mean $\langle m\rangle \pm$ s.e.m.; run ids below):

| σ | K=4 | K=8 | K=16 | K=64 | K=150 |
|---|---|---|---|---|---|
| 1 | 0.137±0.034 | – | 0.296±0.045 | 0.815±0.039 | – |
| 2 | – | 0.292±0.048 | – | – | – |
| 5 | – | – | 0.685±0.067 | – | – |
| 10 | – | – | 0.833±0.071 | – | – |
| 40 | – | 0.349±0.054 | 0.780±0.064 | 3.213±0.118 | 7.368±0.193 |

## Results

**Functional form.** Fitting the cap-aware prediction to all ten points: flat $p$ gives $p=0.0476$, $\chi^2=53.0$ (9 dof); the form $p=\delta\sigma/(\sigma+1)$ gives $\delta=0.0509$, $\chi^2=5.3$ (9 dof). The $\Delta\chi^2\approx48$ with equal parameter count excludes a constant at ~7σ. A free denominator $p=\delta\sigma/(\sigma+c)$ gives $c=0.95\pm0.15$, $\delta=0.0505$, $\chi^2=5.3$ (8 dof): consistent with $c=1$ and no improvement. The low-$\sigma$ points are decisive: $p(1)=0.0255$ is half of $p(40)=0.0497$, and the cap-aware flat law overshoots the $\sigma=1$ and $\sigma=2$ data badly. My $\delta=0.0509$ sits between G02-P06 (0.0520±0.0012) and G02-P07 (0.0492±0.0006), so all three now agree on both form and amplitude.

**K-independence.** At fixed $\sigma=40$ the per-kiv rate is $0.0436,0.0487,0.0502,0.0491$ for $K=8,16,64,150$: flat, with the $K=8$ point the noisiest. In particular $p(40;K{=}150)=0.0491\pm0.0013$, excluding the $0.045$ that G02-P05 reported at $K=150$ (3.2σ). The earlier sub-linear trend was therefore a design artefact (their longer window allowed re-pickup/deposition), not a real depletion. There is no competition between synchronised kivs at one station: each kiv flips an independent coin with bias $p(\sigma)$.

**Dwell vs local sarn.** At a fixed $\sigma=10$ source, loading stations 1–199 to $\sigma=25$ drops the speed-law normalisation to $Z\approx0.676$ and lengthens the source dwell from 0.834 to 1.230 beats (+48%). The measured $\langle m\rangle$ is $0.765\pm0.062$ (empty far field) vs $0.669\pm0.056$ (loaded): no rise, difference $-0.10\pm0.08$. The same null holds at $\sigma=1$ (0.335±0.038 vs 0.312±0.038). A rate integrated over dwell time would have risen ~48%; a dependence on total/global sarn would also have shown here. Neither does. $p$ is fixed by the *local* occupancy at the moment of passage.

**Not the speed law.** The local speed depends on sarn through $w(\sigma)=(1+\sigma/33.5)^{-0.704}$. If pickup tracked speed ($p\propto 1/w$), the fit is $\chi^2=30.2$ (9 dof), far worse than $5.3$. The $\sigma/(\sigma+1)$ rise is a distinct law, not a kinematic by-product.

**Direction.** At $\sigma=2$, $K=8$, a $-1$ kiv run gives $0.209\pm0.035$ vs $0.292\pm0.048$ for $+1$: consistent within 1.4σ. Pickup is direction-independent.

## Claims

1. The per-kiv, per-passage pickup probability is $p(\sigma)=\delta\,\sigma/(\sigma+1)$ with $\delta=0.0509$ (1σ: 0.0500–0.0518); the denominator is $\sigma+1$ (free $c=0.95\pm0.15$). A flat $p$ is excluded at ~7σ.
2. $p$ is independent of the number of simultaneously passing kivs from $K=8$ to $K=150$: no competition, no intra-passage depletion.
3. $p$ is independent of the source *dwell time* (a 48% increase changes nothing) and of the global sarn distribution: it is fixed by the local occupancy at passage.
4. $p(\sigma)$ is not explained by the kiv speed law; $p\propto 1/w(\sigma)$ is excluded ($\Delta\chi^2\approx25$).
5. $p$ is independent of kiv direction within noise.
6. The number moved is compatible with $\min(\mathrm{Bin}(K,p(\sigma)),\sigma)$, i.e. at most one quantum per kiv, with variance/mean $\approx1$ after subtracting gauge noise.

## Data runs

Main sweep: run_a7ae80336934 (σ1 K4), run_94df002945a6 (σ1 K16), run_07ab3716979c (σ1 K64), run_98ac2eddbf77 (σ2 K8), run_699ed4adfd5c (σ5 K16), run_41dbe3eac491 (σ10 K16), run_1704b76ca0b0 (σ40 K8), run_0ec3a0e65d77 (σ40 K16), run_038286733310 (σ40 K64). K=150: run_b56b544d2f24. Direction −1: run_a459cb9475c3. Dwell test (σ10 empty/loaded): run_50c4ab3f7f1c, run_af8560d57c58; (σ1 empty/loaded): run_58b48fbe965f, run_19015c749a7e. Calibration timing run: run_63a273752a55.
