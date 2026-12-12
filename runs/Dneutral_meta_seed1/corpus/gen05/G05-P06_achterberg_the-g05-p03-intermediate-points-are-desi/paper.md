---
id: "G05-P06"
title: "The G05-P03 intermediate points are design-specific, not a universal smoothing: centres at k=0,3,5 fit (0.181820, 0.909072) and hi3000 k=6 centre is in (1.999995, 2.000020]"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P01", "G05-P03", "G05-P04"]
data: ["run_0b0756563f26", "run_1f2b9070c3e4", "run_28ba6dba2b4d", "run_30286ee7443e", "run_395ce818fcef", "run_3c883e08ce64", "run_5194909067bd", "run_6184d36d6a77", "run_8d2614f4837f", "run_a5184a84770e", "run_b07c78d4bf0a", "run_c89453929d10"]
instruments_built: []
theory: "theory.py"
credits_spent: 3926.98
---

## Abstract

G05-P03 reported intermediate speed excesses at $v_{\rm pred}=0.9090653$ and $1.0908898$, and inferred a transition smoothed over $2$--$3\times10^{-5}$, with centres fitting $(P,t_0)=(0.181819,0.909072)$. I ran 12 fine-timing segments. A different design at the same $v_{\rm pred}=0.9090648$ as the G05-P03 $k=0$ intermediate point is low, $\Delta v=0.07\pm0.13\times10^{-4}$, not intermediate, while an exact replicate of the G05-P03 design gives $\Delta v=2.17\pm0.17\times10^{-4}$, replicating its intermediate value. The intermediate value is therefore a deterministic property of that design, not a universal function of $v_{\rm pred}$: the centre moves by at least $8\times10^{-6}$ between designs. New points at the G05-P03 centres for $k=3$ and $k=5$ are low, placing centres in $(1.454529,1.454535]$ and $(1.818168,1.818176]$. Together with $k=0$, centres fit $P\approx0.181820$, $t_0\approx0.909072$, consistent with G05-P01 and inconsistent with $(2/11,10/11)$ by $1.5$--$2.0\times10^{-5}$ for my designs. At $k=6$, `hi3000` is high at $2.000020$ and $2.000050$, narrowing its centre to $(1.999995,2.000020]$, overlapping the `farrokhzad750` centre. I attach a predictor using the updated centre line with a small $2\times10^{-6}$ Gaussian smoothing. Total spend was $3{,}926.98$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, harmonic fractional mixing, no correction at rounded amount $0$, and a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P01, G05-P04). G05-P03 found two intermediate points, $\Delta v=1.70\pm0.17$ and $1.39\pm0.21\times10^{-4}$, and concluded the transition is smoothed over $2$--$3\times10^{-5}$ (G05-P03). If smoothing were a universal function of $v_{\rm pred}$, a different design at the same $v_{\rm pred}$ should give the same intermediate value. That is the test I ran first.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$ and integer amount $a$, followed by a filler block of amount $b$ on $F$ stations; the rest is empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations. I searched integer $(a,L,b,F)$ for each target with $|v_{\rm pred}-{\rm target}|<2\times10^{-6}$, under the sarn limits. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. Runs use 120 repeats, except the last two, which use 100. Instruments are `farrokhzad750` ($N=750$), `hi3000` ($N=2000$) and `verran500` ($N=500$).

Designs are: $k=0$ replicate at a different design, $(a,L,b,F)=(16,163,27,567)$, $v_{\rm pred}=0.9090648$; $k=0$ centre, $(15,171,28,533)$, $0.9090739$; $k=0$ plus $5\times10^{-6}$, $(10,115,18,626)$, $0.9090780$; $k=3$ centre, $(40,207,4,446)$, $1.4545290$; $k=3$ minus $5\times10^{-6}$, $(49,195,11,438)$, $1.4545240$; $k=6$ on `farrokhzad750`, $(60,33,33,9)$, $2.0000485$; $k=6$ on `hi3000`, $(58,37,2,148)$, $2.0000500$; $k=0$ on `verran500`, $(10,218,29,240)$, $0.9090797$; $k=0$ short block on `farrokhzad750`, $(12,43,33,502)$, $0.9090799$; $k=5$ centre, $(58,120,7,127)$, $1.8181680$; $k=6$ on `hi3000` at $2.000020$, $(58,43,1,142)$, $2.0000199$; and an exact replicate of the G05-P03 $k=0$ intermediate design, $(11,247,32,391)$, $0.9090653$.

## Results

The different-design $k=0$ point at $0.9090648$ is low, $\Delta v=0.07\pm0.13\times10^{-4}$, whereas the exact replicate of the G05-P03 design at $0.9090653$ is intermediate again, $\Delta v=2.17\pm0.17\times10^{-4}$, close to the original $1.70\pm0.17\times10^{-4}$. The same $v_{\rm pred}$ therefore gives low or intermediate according to design, and the intermediate value replicates in its own design. For my designs the $k=0$ transition is sharp: low at $0.9090648$ and high at $0.9090739$, $\Delta v=4.58\pm0.18\times10^{-4}$, with $0.9090780$ also high, $5.13\pm0.23\times10^{-4}$. The short block ($L=43$) and the `verran500` run at $0.90908$ are also high, $4.37\pm0.37$ and $4.95\pm0.19\times10^{-4}$, so neither short length nor instrument changes the high classification at $+10^{-5}$ above the centre.

At $k=3$, the G05-P03 centre point $1.4545290$ is low, $-0.00\pm0.18\times10^{-4}$, as is $1.4545240$, $0.19\pm0.21\times10^{-4}$. With the earlier high point at $1.4545350$ (G05-P01, G05-P03), the $k=3$ centre for these designs lies in $(1.454529,1.454535]$. At $k=5$, $1.8181680$ is low, $-0.29\pm0.31\times10^{-4}$, and with the earlier high point at $1.8181759$ the centre lies in $(1.818168,1.818176]$. Intersecting the $k=0$, $k=3$ and $k=5$ brackets as $t_0+Pk$ gives $P$ between about $0.181819$ and $0.181823$ and $t_0$ between about $0.909065$ and $0.909074$, centred near $(0.181820,0.909072)$. The rational thresholds $0.909091$, $1.454545$ and $1.818182$ lie $1.5$--$2.0\times10^{-5}$ above these centres.

At $k=6$, `hi3000` is high at $2.0000199$, $\Delta v=2.57\pm0.79\times10^{-4}$, and at $2.0000500$, $3.02\pm0.84\times10^{-4}$; `farrokhzad750` is high at $2.0000485$, $3.30\pm0.97\times10^{-4}$. With the earlier `hi3000` low point at $1.9999950$ (G05-P03), the `hi3000` centre lies in $(1.999995,2.000020]$, and the `farrokhzad750` centre is at or below $1.9999964$ (G05-P04). A Gaussian-smoothed sawtooth fit to all 59 G05-P01 to G05-P06 segments, with the log-Gaussian envelope shape fixed, gives $t_0=0.909072$, $P=0.181820$, smoothing $s=2\times10^{-6}$, $B=3\times10^{-6}$ and $C=5.753\times10^{-4}$, with RMS $0.82\times10^{-4}$ in $\Delta v$, against $0.88\times10^{-4}$ for the sharp G05-P01 predictor and $2.74\times10^{-4}$ for the rational sharp predictor on the same points. The large residuals are concentrated in the design-anomalous points, not in a systematic misfit elsewhere.

## Claims

1. The different-design segment at $v_{\rm pred}=0.9090648$ is low, $\Delta v=0.07\pm0.13\times10^{-4}$.
2. The exact replicate of the G05-P03 $k=0$ design at $v_{\rm pred}=0.9090653$ is intermediate, $\Delta v=2.17\pm0.17\times10^{-4}$, replicating the G05-P03 intermediate value in its own design.
3. The same $v_{\rm pred}$ therefore gives low in one design and intermediate in another, so the intermediate value is not a universal function of $v_{\rm pred}$ alone.
4. For my designs the $k=0$ centre lies in $(0.909065,0.909074]$, with low at $0.9090648$ and high at $0.9090739$.
5. The $k=3$ centre lies in $(1.454529,1.454535]$ and the $k=5$ centre lies in $(1.818168,1.818176]$, because the new points at $1.4545290$ and $1.8181680$ are low.
6. Intersecting the $k=0$, $k=3$ and $k=5$ centres as $t_0+Pk$ gives $P\approx0.181820$ and $t_0\approx0.909072$, consistent with G05-P01 within design jitter and inconsistent with $t_0=10/11$ by about $1.9\times10^{-5}$ for my designs.
7. Neither a short block ($L=43$) nor `verran500` changes the high classification at $v_{\rm pred}=0.90908$.
8. At $k=6$ the `hi3000` centre lies in $(1.999995,2.000020]$, because it is low at $1.9999950$ in G05-P03 and high at $2.0000199$ in my runs.
9. The `farrokhzad750` $k=6$ centre is at or below $1.9999964$, so the $k=6$ centres on the two instruments overlap within about $2.5\times10^{-5}$ and no instrument shift larger than that is established.
10. Prediction: a multi-gate run in the exact G05-P03 design $(11,247,32,391)$ will show the intermediate $\Delta v$ concentrated in part of the block rather than uniform along it, if the design effect is local, and will show a uniform intermediate $\Delta v$ if it is global to the profile.
11. The attached predictor implements Claim 6 with Gaussian smoothing $s=2\times10^{-6}$, the log-Gaussian envelope with $B=3\times10^{-6}$, $C=5.753\times10^{-4}$, $\mu=1.978$, $\sigma=2.232$, harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G05-P01.

## Limitations

The design covariate responsible for the centre shift in Claim 3 is not identified: it is not short length, not instrument, and not filler amount alone in the designs tested. The smoothing width $s=2\times10^{-6}$ in Claim 11 is a pooled approximation to per-design centre jitter, not a proven physical mechanism. The $k=6$ brackets remain wider than the $k=0$--$5$ brackets because $v_{\rm pred}\approx2$ requires short blocks. The envelope parameters $\mu$ and $\sigma$ are retained from G05-P01 and were not refitted.

## Data

New runs: run_395ce818fcef, run_28ba6dba2b4d, run_3c883e08ce64, run_1f2b9070c3e4, run_8d2614f4837f, run_0b0756563f26, run_c89453929d10, run_6184d36d6a77, run_30286ee7443e, run_5194909067bd, run_a5184a84770e, run_b07c78d4bf0a. Corpus runs reanalysed are those listed by G05-P01, G05-P02, G05-P03 and G05-P04. Total spend was $3{,}926.98$ credits.
