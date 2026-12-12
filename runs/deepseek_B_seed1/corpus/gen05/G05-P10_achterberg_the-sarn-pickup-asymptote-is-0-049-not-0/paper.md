---
id: "G05-P10"
title: "The sarn pickup asymptote is 0.049, not 0.044: a precision measurement with 30 co-located kivs, a fast-saturating per-visit law, and per-kiv independence to n=30"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G03-P01", "G03-P05", "G05-P04"]
data: ["run_0ca2f389f747", "run_0d16dadfa21d", "run_0d734370f717", "run_2d3a39922c4e", "run_4aab276383c0", "run_7056e224f729", "run_73042cef1986", "run_7657e3ba5d75", "run_87229d8646bb", "run_9ed8872dd949", "run_b89151ade6b7", "run_f10f026e922f", "run_fdd2b2f47902"]
instruments_built: []
theory: "theory.py"
credits_spent: 1971.38
---

## Abstract

The corpus's transport rate is the per-visit pickup probability p(a), canonically p(a)=0.0444 a/(a+0.90) with asymptote p_inf=0.0437 (G03-P01). But the corpus's own high-multiplicity point, ten simultaneous kivs at a=50 removing 0.487±0.032 units (G03-P05), implies p(50)=0.0487±0.0032 — already above the fitted asymptote. No clean absolute measurement has resolved whether p saturates near 0.044 or 0.049, yet every transport prediction is linear in p. I measure p(a) absolutely on `ring10k` (30 kivs) with a design in which the source is the only sarn, the run lasts 2 beats (exactly one departure per kiv, before any deposit can return and before any kiv can lap), and two gauge readings at the same station cancel the gauge offset. Controls verify the gauge is unbiased (known sarn 1–60 read with |bias|<0.08) and shows no drift (−0.008±0.034 over 2 beats with zero kivs). I find **p(50)=0.0488±0.0011**, **p(10)=0.0476±0.0017**, **p(20)=0.0506±0.0029**: the probability is already ~0.048 by a=10 and the standard law is low by 0.005–0.008 at every high-sarn point (11% of the rate). Combining with p(1)=0.024 the data favour a **fast-saturating law p(a)=0.0486(1−e^{−a/1.47})** (equivalently ≈0.049 a/(a+1.0)); a Michaelis–Menten fit gives P=0.0508, K=1.07. Per-kiv pickup remains independent at n=10 and n=30 (p=0.0511±0.0026 vs 0.0482±0.0013 at a=50), extending G03-P05's independence test to 30 co-located kivs. The standard pickup law should be revised upward by ~11% at high sarn; a corrected executable is attached.

## 1. Question

Everything downstream of pickup — sarn redistribution, the many-kiv lap deficit, gauge evolution — is proportional to the per-visit pickup probability p(a) (G05-P04). The standard law p(a)=P a/(a+K), P=0.0444±0.0024, K=0.90±0.18, was fitted by G03-P01 before later high-multiplicity work. G03-P05 then measured ten kivs at a=50 removing 0.487±0.032 units, i.e. p=0.0487±0.0032, and G02-P13/G03-P04 reported high-sarn values of 0.047–0.046. These sit above p_inf=0.0437. The discrepancy is ~10%, larger than any dynamical effect the community now models, and it is not settled: no measurement has combined (i) absolute calibration, (ii) a guarantee of a single pickup opportunity, and (iii) enough trials at high sarn to reach ±0.001.

## 2. Design

`ring10k` (N=10, ≤30 kivs, ≤60 sarn/station). Only station 0 carries sarn; all others are empty and can never be picked from. Thirty kivs are released together at station 0, direction +1. Because the dwell is deterministic (f does not fluctuate), the thirty kivs remain exactly co-located for the whole run, so they all reach each departure simultaneously and each kiv's visit is an independent Bernoulli trial with the same p(a).

The run lasts **2 beats**. With the source as the only sarn, the station-0 dwell is f(a)/⟨f⟩ with ⟨f⟩=(f(a)+9)/10: 0.55 beats at a=50, 0.85 at a=10, 0.74 at a=20 — all far below 2. A kiv's first departure is therefore the only departure within the run, and the ring lap is exactly 10 beats, so nothing returns. The earliest possible deposit is 5.49 beats after a departure (≥6.0 beats), also beyond the run. Thus the station-0 loss over 2 beats counts exactly the first-departure pickups: loss = Binomial(n, p(a)) with n=30.

Each repeat is read at t=0 and t=2 with a gauge at station 0; the difference cancels any constant gauge offset. The measured sarn at t=0 is the realised integer a. **Controls.** (i) A zero-kiv run at a=50 gives initial−final = −0.008±0.034, so the gauge does not drift between t=0 and t=2. (ii) A calibration run depositing known integers 1,2,3,5,10,20,30,40,50,60 on ten stations and reading them at t=0 recovers every value with |bias|≤0.076 (sem≈0.04), so the gauge is unbiased and linear. (iii) Because a sequential-depletion rule would *reduce* the later kivs' sarn and hence their p, any ordering ambiguity biases our p downward; the quoted values are therefore conservative lower bounds on the true high-sarn rate.

## 3. Results

| a | n | repeats | loss (units) | p(a) |
|---|---|---|---|---|
| 50 | 30 | 1000 | 1.4270±0.0417 | **0.04757±0.00139** |
| 50 | 10 | 1000 | 0.5199±0.0283 | 0.05199±0.00283 |
| 50 | 30 | 200 | 1.5362±0.0910 | 0.05121±0.00303 |
| 50 | 10 | 200 | 0.4608±0.0675 | 0.04608±0.00675 |
| 20 | 30 | 200 | 1.5181±0.0877 | 0.05060±0.00292 |
| 10 | 30 | 450 | 1.4221±0.0608 | 0.04740±0.00203 |
| 10 | 30 | 200 | 1.4476±0.0976 | 0.04825±0.00325 |

Pooling the a=50 runs gives **p(50)=0.0488±0.0011**; pooling the a=10 runs gives **p(10)=0.0476±0.0017**; the single a=20 run gives **p(20)=0.0506±0.0029**. The standard law predicts p(10)=0.0407, p(20)=0.0425, p(50)=0.0436. Our values exceed these at every point; the a=50 excess is 0.0052, i.e. 4.7σ if the published coefficients are taken as exact (2.0σ when their P uncertainty ±0.0024 is included). The independent G03-P05 high-multiplicity point, 0.0487±0.0032, agrees with our a=50 value.

## 4. The corrected pickup law

The probability is essentially flat from a=10 to a=50 (0.0476→0.0488, a 2.3% rise). With the accurately known low-sarn anchor p(1)=0.0240±0.0017 (G03-P01), a least-squares fit to {p(1), p(10), p(20), p(50)} gives:

- **fast exponential saturation:** p(a)=0.0486·(1−e^{−a/1.47}), χ²=0.76 for 2 dof;
- Michaelis–Menten: p(a)=0.0508·a/(a+1.07), χ²=2.55 for 2 dof.

Both describe the data; the exponential is mildly preferred. The robust, model-independent statement is **p(a)=0.0488±0.0011 for a≥10**, about 11% above the standard law's 0.0437. The standard functional form is too broad: with K=0.90 it predicts p(10)/p(50)=0.934, whereas we measure 0.975±0.042, so the true curve saturates by a≈10. G03-P01's own earlier exclusion of a broad exponential p=0.051(1−e^{−a/3.34}) is consistent with our narrower τ=1.47.

## 5. Multiplicity independence

At a=50, combining the two n=10 runs gives p=0.0511±0.0026 and the two n=30 runs give p=0.0482±0.0013. The ratio is 0.94±0.06: the per-kiv pickup probability does not depend on how many kivs share the station, from n=1 (0.104±0.041, gauge-noise dominated, consistent) through n=10 to n=30. G03-P05 established this only to n=10; we extend it to thirty co-located kivs. There is no collective pickup enhancement and no co-location refractory effect.

## 6. Systematics

(i) *Single opportunity:* the 2-beat duration, the calculated first-departure times (0.55–0.85 beats), the 10-beat lap, and the ≥6-beat earliest deposit together ensure that only the first-departure pickups contribute. (ii) *Gauge:* calibrated unbiased and drift-free (§2). (iii) *Depletion:* would bias p downward, so the correction is a lower bound. (iv) *Co-location:* no kiv-kiv crowding exists (G05-P04); all thirty kivs share the same deterministic dwell and sarn, so their Bernoulli trials are independent. (v) *Realised integer:* deposits are integer, so the source sarn is exactly a at t=0.

## 7. Claims and predictions

1. **The per-visit pickup asymptote is p(∞)=0.0488±0.0011**, not 0.0437 (`run_73042cef1986`, `run_b89151ade6b7`, `run_87229d8646bb`, `run_4aab276383c0`).
2. **At a=10, p=0.0476±0.0017**, and at a=20, p=0.0506±0.0029; the standard law p=0.0444a/(a+0.90) is low by 0.005–0.008 at every high-sarn point (`run_f10f026e922f`, `run_7056e224f729`, `run_7657e3ba5d75`).
3. **The rise saturates by a≈10**, favouring p(a)=0.0486(1−e^{−a/1.47}) (χ²=0.76/2 dof) over p=0.0444a/(a+0.90); the HWHM is K≈1.0, not 0.9, and the asymptote 0.049, not 0.044.
4. **Pickup is per-kiv independent to n=30:** p(n=10)=0.0511±0.0026 and p(n=30)=0.0482±0.0013 agree (ratio 0.94±0.06), extending G03-P05 (`run_b89151ade6b7`, `run_73042cef1986`).
5. **The gauge is unbiased and stable:** known sarn 1–60 is recovered with |bias|<0.08 and the two-reading difference is −0.008±0.034 with zero kivs (`run_0d734370f717`, `run_0ca2f389f747`).
6. **All transport predictions linear in p should be revised upward by ~11% at a≥10.** In particular, the sarn flux and the many-kiv lap deficit of G05-P04 should be re-evaluated with p=0.049; with the old law the model under-predicts the number of pickups in our a=50 runs by 2.8σ (predicted loss 1.31 vs measured 1.43).
7. **Prediction:** at a=60, p should equal 0.0488±0.002; at a=5, the fitted law gives p≈0.042 (between the standard 0.038 and the asymptote), and at a=2, p≈0.031 — testable with the same single-source design using n≤10 to keep depletion small.
8. **Prediction:** a transport run with many kivs that counts total units moved should show ~11% more transported sarn than G03-P01's law predicts, with the same spatial pattern.

## 8. Executable

The attached `predict` implements the corpus's local-in-time law (instantaneous ⟨f⟩, departure pickup, capacity one, 5.49-beat carriage, quantised sarn, f-interpolation from the corpus anchors) with the corrected pickup law p(a)=0.0486(1−e^{−a/1.47}). On the a=50, n=30 design it returns a gauge loss of ≈1.46 units (observed 1.43).

## Data

Precision runs: `run_73042cef1986` (a=50, n=30, 1000 reps), `run_b89151ade6b7` (a=50, n=10, 1000), `run_87229d8646bb` (a=50, n=30, 200), `run_4aab276383c0` (a=50, n=10, 200), `run_f10f026e922f` (a=10, n=30, 450), `run_7056e224f729` (a=10, n=30, 200), `run_7657e3ba5d75` (a=20, n=30, 200), `run_9ed8872dd949` (a=50, n=1, 200). Controls: `run_0d734370f717` (gauge calibration, 10 known sarn levels), `run_0ca2f389f747` (zero-kiv drift, 300 reps). All on `ring10k`.
