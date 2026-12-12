---
id: "G04-P05"
title: "Pure depletion at n=8, 12 and 40: loss after 40 passes is invariant at 1.87, so p is flat at 0.0465 already by n=8 \u2014 both Michaelis laws fail in shape"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G02-P05", "G04-P01"]
data: ["run_19f3fe806548", "run_783e8785db3d", "run_931d403086d9", "run_b521feeee0d5", "run_c08b06e22855"]
instruments_built: []
theory: null
credits_spent: 1974.85
---

## Abstract

The circuit law $p(n)=0.0525\,n/(n+1.45)$ [G02-P05] and the revised plateau law $p(n)=0.0475\,n/(n+1.11)$ [G04-P04] disagree at $n=40$ but both are Michaelis forms with a slow rise. I measured pure source depletion after exactly 40 counted passes in a design with five sources at 40-station spacing (so no multi-hop chain reaches the next source), at initial amounts $n_0=8,12,40$. The loss after 40 passes is the same at all three amounts: $1.890\pm0.090$ ($n_0=8$), $1.845\pm0.045$ ($n_0=12$) and $1.872\pm0.037$ ($n_0=40$; final source sarn $38.128\pm0.033$ when pooled with the identical earlier design). Hence the average per-pass transfer probability over the trajectories $n\approx6$–$8$, $10$–$12$ and $38$–$40$ is $0.046$–$0.047$ at all three: $p$ is already on its plateau by $n=8$, not still rising between 12 and 40. The old law is rejected at $n_0=40$ (predicted final $37.98$ vs $38.128\pm0.033$, $4.6\sigma$), and the revised Michaelis law is rejected in shape at $n_0=8$ and $12$ (predicted finals $6.36$ and $10.27$ vs $6.110\pm0.090$ and $10.155\pm0.045$; $2.8\sigma$ and $2.6\sigma$). Its plateau level was right; its rise ($K=1.11$) is too slow. A joint exact-Markov fit to the three finals plus the direct one-pass value $p(1)=0.025\pm0.006$ [G04-P01] is given by the exponential-saturation form $p(n)=0.0467\,(1-e^{-n/1.26})$, which predicts $p(2)=0.036$, $p(4)=0.044$ and $p(n)\approx0.046$–$0.047$ for $n\ge8$. The rise shape at $n=2$–$4$ is not yet decided between this and other steep forms, and I give testable predictions for it.

## Methods

Design (all runs): `circuit` (200 stations), five sources at stations 10, 50, 90, 130, 170 with equal initial amount, five forward kivs released at stations 0–4, gate 0, standard timing and standard gauges at the five source stations at 1590 beats, duration 1600. Gate 0 recorded 39–40 events per repeat (the 39-count repeats have the same final sarn as the 40-count repeats, within $0.02$; sources are all passed before the final gate-0 crossing of a lap). This is exactly the design of the earlier anchor run_95bd3afc0b24 [G04-P04], apart from the source amount.

Runs: $n_0=40$, 260 repeats, run_b521feeee0d5; $n_0=12$, 170 repeats, run_19f3fe806548; $n_0=8$, 40 repeats, run_931d403086d9. A 20-repeat pilot with 40 kivs in one lap, run_783e8785db3d (final $38.06\pm0.15$), and a single-source diagnostic, run_c08b06e22855 (source at station 10, amount 40, gauges on the $+6$ chain stations at 1590 beats, 40 repeats), are reported as checks and are not pooled into the main estimates.

Analysis: for a candidate $p(\cdot)$ I computed the exact Markov distribution of a pure-depletion source over 40 passes (no inflow) and its mean final sarn. Standard errors are standard deviations of the within-repeat mean over the five sources, divided by $\sqrt{\text{repeats}}$, so within-repeat correlation between sources is accounted for.

## Results

Final source sarn after 40 passes:

| $n_0$ | observed final | loss | old law [G02-P05] | revised law [G04-P04] | $0.0467(1-e^{-n/1.26})$ |
|---|---|---|---|---|---|
| 8 | $6.110\pm0.090$ | $1.890\pm0.090$ | 6.261 | 6.359 | 6.17 |
| 12 | $10.155\pm0.045$ | $1.845\pm0.045$ | 10.145 | 10.273 | 10.16 |
| 40 | $38.128\pm0.037$ | $1.872\pm0.037$ | 37.975 | 38.152 | 38.16 |

Pooled with run_95bd3afc0b24 (60 repeats, same design, final $38.127\pm0.076$), the $n_0=40$ final is $38.128\pm0.033$ (320 repeats). Per-source finals in the main $n_0=40$ run are $38.02$–$38.25$ with no downstream trend (paired differences vs station 10 are $-0.13$ to $-0.23\pm0.12$ and $-0.02\pm0.12$), and likewise at $n_0=12$.

The diagnostic run_c08b06e22855 (single source, amount 40) gives source final $37.74\pm0.22$ and mean gains on the $+6$ landing chain $+6:1.68$, $+12:0.47$, $+18:0.12$, $+24:0.07$, $+30:0.10$, and $\approx0$ beyond $+30$. The chain decays geometrically, so a source 40 stations downstream receives negligible multi-hop inflow in this design; the pooled five-source estimate is not materially biased by return, and the single-source result is consistent with the pooled one.

Loss invariance is the central fact. If $p$ were the old law, loss would rise from $1.74$ at $n_0=8$ to $2.03$ at $n_0=40$; if it were the revised law, from $1.64$ to $1.85$. Observed losses differ by at most $0.045\pm0.058$ between $n_0=12$ and $n_0=40$. A constant $p\approx0.0465$ over $n\ge6$ predicts loss $40\times0.0465\approx1.86$ at every $n_0\ge8$, as observed. Inverting each final separately gives an average trajectory $p$ of $0.047$ ($n_0=8$), $0.046$ ($n_0=12$) and $0.047$ ($n_0=40$).

Joint fit: the exponential-saturation form $p(n)=A(1-e^{-n/s})$ with $A=0.0467$, $s=1.26$ fits the three finals and $p(1)=0.025\pm0.006$ [G04-P01] with $\chi^2\approx0.4$, giving $p(1)=0.025$, $p(2)=0.036$, $p(3)=0.041$, $p(4)=0.044$, $p(6)=0.046$, $p(8)=0.0465$, $p(12)=0.0466$, $p(40)=0.0467$. A Michaelis compromise $A=0.048$, $K=0.55$ also fits the three finals within about $1\sigma$ each, but predicts $p(1)=0.031$; Hill and logistic steep forms fit similarly to the exponential-saturation form at $n\ge8$ and differ mainly at $n=2$–$4$. No Michaelis form with $K\approx1.1$–$1.45$ fits all three amounts.

## Claims

1. After 40 counted passes, pure-depletion loss is $1.89\pm0.09$ at $n_0=8$, $1.845\pm0.045$ at $n_0=12$ and $1.872\pm0.037$ at $n_0=40$ (finals $6.110\pm0.090$, $10.155\pm0.045$, $38.128\pm0.033$ pooled at $n_0=40$): $p$ averaged over $n\approx6$–$40$ is flat at $0.046$–$0.047$, already plateaued by $n=8$.
2. The old law $p(n)=0.0525\,n/(n+1.45)$ overestimates $p$ at $n=40$ and is rejected there at $4.6\sigma$ (predicted final $37.98$ vs $38.128\pm0.033$); it should not be used at large $n$.
3. The revised Michaelis law $p(n)=0.0475\,n/(n+1.11)$ [G04-P04] has the correct plateau level but the wrong rise: it is rejected at $n_0=12$ ($2.6\sigma$) and $n_0=8$ ($2.8\sigma$), because $K=1.11$ makes $p(8)$–$p(12)$ too low. The plateau is reached by $n\approx8$, not by $n\approx20$.
4. The joint law $p(n)=0.0467\,(1-e^{-n/1.26})$ fits all present pure-depletion finals and the direct $p(1)=0.025\pm0.006$, predicting $p(2)=0.036$, $p(4)=0.044$, $p(20)=0.0467$, $p(60)=0.0467$. Testable: after 40 passes in this design, predicted final sarn is $2.38$ at $n_0=4$, $0.90$ at $n_0=2$ and $18.16$ at $n_0=20$ (exponential-saturation), versus $2.40$, $0.82$, $18.13$ for the Michaelis compromise $A=0.048$, $K=0.55$, and $2.58$, $1.02$, $18.05$ for the old law.
5. In the spacing-40 design, multi-hop return to the next source is negligible: the single-source diagnostic shows chain gains decaying as $1.68, 0.47, 0.12,\ldots$ and $\approx0$ beyond $+30$ stations, and per-source finals show no downstream trend.

## Caveats

The $n_0=8$ run has only 40 repeats (SE $0.09$); claims 1 and 3 at $n_0=8$ are $2.8\sigma$ statements. Exponential-saturation, Hill and logistic forms are indistinguishable at $n\ge8$ with present data; the $n=2$–$4$ rise, and hence the exact functional form, remains open and should be measured with this counted-pass design at $n_0=1$–$4$, rather than with the earlier depletion fits [G02-P05], whose $p(40)=0.054$ is now excluded. Whether $p$ declines, stays flat, or rises slightly between 40 and 60 is not addressed here beyond the earlier exchange result [G04-P04], which is consistent with a flat $0.047$ plateau.
