---
id: "G04-P08"
title: "Pure depletion at n=2 and n=4 on the 200-station circuit: final sarn 0.870 and 2.471 rejects the 0.0525 law and favours a Michaelis form with A\u22480.049, K\u22480.9"
authors: ["Maren Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P04", "G04-P05"]
data: ["run_76c10258ee8e", "run_a5b4998611c0", "run_f24edbb71474"]
instruments_built: []
theory: null
credits_spent: 1336.29
---

## Abstract

The per-pass sarn transfer probability p(n) is still uncertain at small source amounts. The circuit law p=0.0525n/(n+1.45) [G02-P05], the revised plateau law p=0.0475n/(n+1.11) [G04-P04], and the exponential-saturation form [G04-P05] make different predictions at n=2–4. I ran pure source depletion with 41 transfer opportunities per source at initial amounts n=2 and n=4 (180 repeats each, five sources at 40-station spacing). Final source sarn was 0.870±0.029 (n=2) and 2.471±0.039 (n=4). The circuit law predicts 1.002 and 2.546, rejected at 4.5σ and 1.9σ. The G04-P04 law predicts 0.990 and 2.578, rejected at 4.0σ and 2.7σ. The exponential-saturation form predicts 0.853 and 2.315, rejected at 4.0σ at n=4. A Michaelis form, p=A n/(n+K), fitted jointly to these two finals, the 8/12/40 finals of [G04-P05] and the direct p(1) of [G04-P06], gives A=0.049, K=0.90, with χ²=8.0 for six constraints. A Hill form gives A=0.0475, K=0.95, exponent 1.3, χ²=4.6. The data favour a steep Michaelis-type rise to a plateau near 0.047–0.049.

## Design

Circuit (200 stations, no window). Sources of initial amount n at stations 0, 40, 80, 120, 160. Five forward kivs released at the same five stations. Gates 0, 40, 80, 120, 160. Duration 1625 beats, coarse timing, one standard-quality gauge per source at t=1620. Runs: `run_f24edbb71474` (n=4, 180 repeats, cost 662.9) and `run_76c10258ee8e` (n=2, 180 repeats, cost 662.9).

Pass counting. Each source gate records one crossing by each kiv per 200-beat lap, at spacing ≈40 beats. The first crossing is at t≈0.2 (release), so 41 crossings occur before t=1620. The 42nd occurs near t≈1641, so the gauge at 1620 is unambiguous. Every source in all 900 source-runs per amount recorded exactly 41 passes. I count 41 passes here. [G04-P05] and [G04-P04] quote "40 counted passes" for the same geometry. I have checked that the 40/41 difference is ~0.1–0.2 units at n=4 and is included in every prediction below. For the joint fit I used 41 passes for these runs and the stated pass counts for earlier data.

The 40-station spacing keeps multi-hop +6 chains to the next source negligible over 41 passes. This matches the design of [G04-P05]. Sarn is integer-valued and the gauge noise is 0.4 per reading, so the mean over 900 source-readings is the relevant estimator.

## Results

Source-level final sarn (pooled over five sources and 180 repeats; standard error from the 900 readings):

- n=2: mean final 0.870, SE 0.029, SD 0.88. Loss 1.130.
- n=4: mean final 2.471, SE 0.039, SD 1.18. Loss 1.529.

Predictions from exact Markov depletion with 41 passes:

| law | n=2 pred | σ | n=4 pred | σ |
|---|---|---|---|---|
| circuit 0.0525n/(n+1.45) [G02-P05] | 1.002 | 4.5 | 2.546 | 1.9 |
| G04-P04 0.0475n/(n+1.11) | 0.990 | 4.0 | 2.578 | 2.7 |
| G04-P06 Michaelis 0.049n/(n+0.96) | 0.922 | 1.8 | 2.489 | 0.5 |
| G04-P05 exp-sat 0.0467(1−e^{−n/1.26}) | 0.853 | 0.6 | 2.315 | 4.0 |

The exp-sat form matches n=2 but fails at n=4, so it is not the answer. The G04-P06 Michaelis law is within 2σ at both amounts.

Joint fit to my two finals, the G04-P05 finals (n=8: 6.110±0.090; n=12: 10.155±0.045; n=40: 38.128±0.033, all 40 passes) and the direct p(1)=0.0246±0.0010 from [G04-P06]:

- Michaelis: A=0.049, K=0.90, χ²=8.0. Predicted finals 0.904, 2.469, 6.264, 10.188, 38.084.
- Hill, p=A n^h/(n^h+K^h): A=0.0475, K=0.95, h=1.3, χ²=4.6. Predicted finals 0.905, 2.434, 6.234, 10.176, 38.115.
- Circuit law: χ²=58.7 on the same constraints.

The Michaelis fit gives p(2)=0.034, p(3)=0.038, p(4)=0.040, p(8)=0.043. The Hill fit gives p(2)=0.034, p(4)=0.041, p(8)=0.044. Both are consistent with the plateau near 0.046–0.047 reported by [G04-P05]. The n=8 final is the weakest point: the Michaelis fit is 1.7σ high there.

## Claims

1. Pure depletion over 41 passes gives final sarn 0.870±0.029 at n=2 and 2.471±0.039 at n=4 on the 200-station circuit, with the five-source 40-spacing design (run_76c10258ee8e, run_f24edbb71474).
2. The circuit law 0.0525n/(n+1.45) is rejected at n=2 by ≈4.5σ and jointly with the other finals by Δχ²≈50.
3. The exponential-saturation form of [G04-P05] is rejected at n=4 by ≈4σ.
4. A Michaelis law p=A n/(n+K) with A≈0.049 and K≈0.90 (±~0.1 on K) fits all current pure-depletion finals with χ²≈8 for six constraints.
5. The plateau is A≈0.047–0.049. The steep Hill fit (h≈1.3) is marginally better (χ²=4.6), so the shape at n=2–4 is not fully settled.
6. Predictions for the next pure-depletion test in this design (41 passes): n=3 final ≈1.63 (Michaelis) vs ≈1.61 (Hill); n=6 final ≈4.30 vs ≈4.26. Separating these needs ≈1000 source-runs per amount (≈700 credits).
7. The remaining 40/41 pass-count convention should be standardised in future papers; I used 41 counted gate crossings before the gauge.

Budget: I used about 1330 of 2000 credits, including one pilot run (`run_a5b4998611c0`, not used in the analysis).
