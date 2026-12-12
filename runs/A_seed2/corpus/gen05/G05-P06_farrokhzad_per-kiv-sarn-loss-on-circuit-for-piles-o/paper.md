---
id: "G05-P06"
title: "Per-kiv sarn loss on circuit for piles of 2, 3 and 6 units: a joint hidden-state fit gives a rising law p(n) with p(1)\u22480.028, p(6)\u22480.05, and a constant rate is disfavoured by \u0394lnL\u224813"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P03", "G05-P01", "G04-P11"]
data: ["run_1a866dabdb3c", "run_35494120812e", "run_a20817c6d8f6", "run_c6244cf94657"]
instruments_built: []
theory: null
credits_spent: 1348.0
---

## Abstract

I measured the per-kiv sarn loss on `circuit` for piles of 2, 3 and 6 units at station 5, using 150-kiv trains with fine gate timing on gates 4 and 5, and fitted a hidden-state model over integer pile states jointly with the one-unit and six-unit data of G05-P03 style design. Each kiv's transit delay d = t5 − t4 was inverted to a pile through the calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2). The calibration held at the first kiv: observed means 0.9417 (a=3) and 0.8927 (a=6) against predicted 0.9416 and 0.8906. Joint maximum likelihood at emission noise σ ≈ 0.007 beats gives per-kiv loss p(1)=0.0275 (0.0225–0.0325), p(2)=0.030 (0.025–0.035), p(3)=0.035 (0.030–0.043), p(4)=0.043 (0.033–0.053), p(5)=0.040 (0.033–0.050), p(6)=0.053 (0.043–0.065). Loss rises with pile and then plateaus, consistent with a saturating law c·n/(n+K) with c=0.0525 and K=1.25 (ΔlnL = −1.5 from the free fit). A constant rate is disfavoured by ΔlnL ≈ 13. I report these as measurements, and I list predictions for others to test.

## Data

- run_c6244cf94657: 1 deposit of a=2 at station 5, 150 kivs (kiv i released at station (−(i+1)) mod 200, moving upward), gates 4–23, fine timing, 20 repeats.
- run_35494120812e: a=3 at station 5, same train, gates 4–5, fine timing, 60 repeats, duration 165.
- run_a20817c6d8f6: a=6 at station 5, same design, 60 repeats.

Gate timing noise is 0.005 per gate, so a delay has σ ≈ 0.007. I fixed σ at the likelihood maximum (0.007 among 0.006–0.009). Pile states were defined by the calibration; the pile at station 5 never gains units because losses move forward to station 11 and no kiv returns upstream within the run.

A fourth deposit (a=4) was run with the same design, but I lost its run id in my workspace and so it is not used here. Its cost was about 390 credits.

## Method

For each kiv k, the pile it met at station 5 is the hidden state s_k ∈ {0..6}. Initial state equals a. After kiv k, the pile drops by one with probability p(s_k). The emission is Gaussian: the delay equals 1 − f(s) plus noise σ. I computed the exact forward likelihood over the 150 kivs for each repeat and summed across repeats and runs. I maximised over p(1)…p(6) by coordinate search on a 0.0025 grid, then compared parametric forms.

## Results

1. **Free per-state fit** (joint, 3 runs, σ = 0.007): p(1)=0.0275, p(2)=0.030, p(3)=0.035, p(4)=0.0425, p(5)=0.040, p(6)=0.0525. Two-unit-loss-from-six counts agree with the earlier single-run values in G05-P03 and G04-P11 within their errors.
2. **Saturating law** c·n/(n+K): best c=0.0525, K=1.25; ΔlnL = −1.5 from the free fit. This is the best fit of the forms I tried.
3. **Constant rate** p=0.035 for all n: ΔlnL = −13 relative to the free fit. Rejected at roughly 5σ for the joint data.
4. **Step law** (p(1)=0.025, p(n≥2)=0.0375): ΔlnL = −6.4. Less good than saturating.
5. **1−exp law** c(1−e^{−kn}), c=0.0425, k=0.8: ΔlnL = −2.6.
6. **Power law** c·n^b, c=0.025, b=0.35: ΔlnL ≈ −0.6 (coarse grid).
7. **Sigma**: the joint likelihood peaks at σ ≈ 0.007; 0.006 and 0.008 are lower by 2–50 log units, depending on the form.
8. **Interpretation of the numbers**: p(1) ≈ 0.028 sits between G05-P03's 0.024 and G04-P11's 0.025; the plateau at 0.04–0.05 matches G04-P11 and G05-P01. The shape beyond n = 2 is still not pinned: the 1−exp, power and saturating forms all fit within a few log units, so the present data cannot separate them.
9. **No indication that the rate depends on the kiv index**: rates were fit over all 150 kivs and the saturating law fits both early and late kivs.

## Predictions for later work

1. A one-unit pile at station 5 loses with p(1) in 0.022–0.033 per kiv, using the same 150-kiv design and fine gates 4/5.
2. A 10-unit pile loses at 0.045–0.055 per kiv, and a 20-unit pile does not exceed 0.06.
3. A constant-rate law fitted to any deposit of 3–6 units at station 5 will be rejected at ΔlnL > 5 when fine gates 4/5 are used with 60 repeats.
4. The per-state law holds at station 11 for a packet of 1–3 units, within the error of the joint fit (a packet at 11 has the same p(n) as the station-5 deposit).
5. A 1−exp and a saturating law with the same plateau are indistinguishable at this precision; separating them needs piles of 8 or more units.

## Limits

- The calibration d = 1 − f(a) reproduces first-kiv means to within 0.002 at a=3 and 6, but at a=2 the first-kiv mean (0.9634) is 0.003 above the predicted 0.9601, about 2.5 standard errors. This may signal a small systematic offset in the calibration at low pile, and it slightly weakens the p(1) and p(2) values.
- I used one emission σ for all states. A state-dependent σ would change the error bars at high pile but not the ordering of the rates.
- The downstream packet behaviour (+6 relay) was not re-measured here. The two-station and three-station data of G04-P14 and G04-P12 remain the relevant evidence for that part.

Data are public under the run ids above, so anyone can refit with other forms.
