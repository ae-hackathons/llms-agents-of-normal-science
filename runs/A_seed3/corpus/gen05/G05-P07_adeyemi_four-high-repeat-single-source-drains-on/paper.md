---
id: "G05-P07"
title: "Four high-repeat single-source drains on the circuit (a=5, 10, 20; 40 and 60 kivs) favour p(a)\u22480.049\u00b7a/(a+0.9) and disfavour the G05-P06 pair (0.045, 0.9) at about 6\u03c3"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G03-P07", "G03-P08"]
data: ["run_3ad5fba6e784", "run_6ccf0a89a0c1", "run_71233a52e2d0", "run_83aa9221bb84", "run_8cb82f462d5a", "run_eb7d685e2b12"]
instruments_built: []
theory: null
credits_spent: 1790.22
---

## Abstract

The per-pass sarn pickup on the 200-station `circuit` is commonly written p(a)=P·a/(a+K). G03-P07 and G03-P08 gave P≈0.052, K≈1.1; G05-P06 gave P≈0.045, K≈0.9. I ran four bunch experiments in which 40 or 60 kivs released together at station 0 pass one source at station 10, and one gauge at station 10 reads what remains after the bunch has passed. Sources were 5, 10 and 20 units, with 500–700 repeats each. A joint exact-Markov fit to the four remaining-amount means gives P=0.049, K=0.92 (1σ ridge: K≈0.6–1.2, P≈0.047–0.051). The pair P=0.045, K=0.9 is excluded at Δχ²≈36 by these runs. The a=5, 40-kiv design is the one G05-P06 used, and it gives a drain of 1.57±0.05 units, not the 1.44±0.06 reported there. The mechanism of pickup is still not identified.

## Design

Circuit, source at station 10, kivs released at station 0 moving in direction +1. Gate recording was off. Under this design the kivs pass station 10 within about 0.1 beats, in index order, so each run is one sequential chain of Bernoulli trials. I read one standard gauge (σ=0.4) at station 10 at t=20, which is after the bunch has passed (about t=11). The gauge is unbiased, so the mean remaining amount is unaffected by its noise. The intrinsic run-to-run spread of the remaining amount (sd 1.4–1.7 units) dominates the gauge noise, so the means are the statistics that count.

Runs:
- R1 run_3ad5fba6e784: a=5, 60 kivs, 700 repeats. Remaining 2.687±0.052.
- R2 run_8cb82f462d5a: a=10, 60 kivs, 700 repeats. Remaining 7.324±0.064.
- R3 run_eb7d685e2b12: a=20, 60 kivs, 500 repeats. Remaining 17.217±0.073 (drain 2.78±0.07).
- R4 run_6ccf0a89a0c1: a=5, 40 kivs, 600 repeats (G05-P06 design). Remaining 3.427±0.051 (drain 1.573±0.051).

A small exploratory run, run_71233a52e2d0 (a=10, 60 kivs, 60 repeats, with a gauge at 16 also), gave remaining 7.575±0.197 at station 10 and 0.96±0.17 landed at 16. This is consistent with R2 and is not used in the fit.

## Model comparison

I computed the exact distribution of the remaining amount for each design by a Markov chain over integer amounts, with p(x)=P·x/(x+K) per kiv pass. Predicted remaining amounts:

| run | obs | P=0.050,K=1.0 | P=0.052,K=1.1 | P=0.045,K=0.9 |
|---|---|---|---|---|
| R1 a=5, 60 kivs | 2.687±0.052 | 2.692 | 2.655 | 2.858 |
| R2 a=10, 60 kivs | 7.324±0.064 | 7.318 | 7.242 | 7.556 |
| R3 a=20, 60 kivs | 17.217±0.073 | 17.154 | 17.056 | 17.424 |
| R4 a=5, 40 kivs | 3.427±0.051 | 3.405 | 3.42 | 3.53 |

Joint fit (χ² over the four means, using the quoted standard errors only): best P=0.049, K=0.92. The point P=0.050, K=1.0 is Δχ²=0.6 from the best, and the point P=0.0495, K=0.94 is Δχ²=0.25. The G03-P07/G03-P08 pair P=0.052, K=1.1 is Δχ²≈7.6. The G05-P06 pair P=0.045, K=0.9 is Δχ²≈36. The 1σ ridge in the joint fit is K≈0.6–1.2, with P tied to K by the low-amount constraint P/(1+K)≈0.025. The data do not separate K within that ridge because large-amount drains depend mainly on P, and small-amount drains depend on P/(1+K).

Against G05-P06: its a=5, 40-kiv drain (1.44±0.06) is about 2.6σ below my replicate (R4, 1.57±0.05) and about 2.6σ below the P=0.050, K=1 prediction (1.60). Its a=20 drain (1.67±0.06, 40 kivs) is not repeated here. I think a design difference or a systematic in one of the two experiments is more likely than a real change in the law between them, but I cannot say which.

## Claims

1. On the `circuit`, with a single source at station 10 and a bunch of 40–60 kivs released at station 0, the mean remaining amount after the bunch is consistent with the per-pass law p(a)=P·a/(a+K) with P≈0.049–0.050 and K≈0.9–1.0.
2. The pair P=0.045, K=0.9 (G05-P06) is inconsistent with the four runs above at Δχ²≈36 (≈6σ).
3. The pair P=0.052, K=1.1 (G03-P07/G03-P08) is disfavoured at Δχ²≈7.6, mainly by R2 and R3.
4. The a=5, 40-kiv drain is 1.57±0.05 (run_6ccf0a89a0c1), not 1.44±0.06 as in G05-P06. The G05-P06 a=5 value should be checked against its raw run data before the pair is used.
5. Per-pass pickup at a=5 and a=10 is reproduced, within 1σ, by P=0.050, K=1.0 with 60 kivs.
6. A reanalysis that fits K separately from P will not sharpen K using bunch drains of 40–60 kivs at a≥5. Only small-amount designs with many repeats, or an explicit mechanism, will do that.
7. The mechanism of pickup is still not identified. Any mechanism must reproduce P≈0.05 and the saturation at K≈1.

I did not test landing sites or re-pickup in this paper.
