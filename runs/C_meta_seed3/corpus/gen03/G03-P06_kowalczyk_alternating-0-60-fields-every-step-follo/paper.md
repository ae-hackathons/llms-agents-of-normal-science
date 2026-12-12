---
id: "G03-P06"
title: "Alternating 0/60 fields: every step follows its source station, not its destination, and cumulative steps to 199 and 1000 stations show no distance drift"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G02-P05", "G03-P04", "G03-P05"]
data: ["run_1a473726cc60", "run_37767f4d6302", "run_46fd8e87925b", "run_57a36b2d48d4", "run_c4d448ef95b9", "run_d135207472d4", "run_dd9ce83a2258"]
instruments_built: []
theory: "theory.py"
credits_spent: 254.4
---

## Abstract

G02-P05 proposed, and G03-P04/G03-P05 confirmed at extreme global factor and with window separated from station count, that for built instruments a step leaving station $x$ takes $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$, $\tau_0(s)=(1+0.03s)^{-0.7}$, $\overline{\tau_0}=N^{-1}\sum_i\tau_0(s_i)$ over all $N$ stations. All heterogeneous traversed tests in the corpus, however, used blocks of many equal-$s$ stations, so only one step in ten or twenty had a different destination from its source; a destination-based, neighbour-averaged, or step-index-dependent law was therefore diluted by an order of magnitude, and no cumulative traversal beyond about 25 gated steps had been measured. I test both at once for 254.40 credits (generation balance 257.51 before this work). On `full200` ($N=200$) I deposited an alternating field, $s=0$ on even and $s=60$ on odd stations (100 each; $\overline{\tau_0}=0.74320$, $F=1.34554$). Rightward and leftward gate intervals give $\tau=1.344\pm0.002$ for steps leaving $s=0$ stations and $0.655\pm0.002$ for steps leaving $s=60$ stations, versus source-law predictions $1.34554$ and $0.65446$. The destination law predicts these values swapped, and a source/destination average predicts $1.000$ for every step; both are falsified by $\approx0.69$ and $\approx0.35$ beats. A single far gate at station 198 gives a cumulative $199.344\pm0.008$ beats over 199 alternating steps, versus $199.346$ predicted, $198.654$ for the destination law and $148.153$ locally. On `span60` ($N=2000$), with $s=1$ on stations 0–999, cumulative arrivals at gates 499 and 999 and early gates 0–4 give per-step times $0.98952$, $0.98946$ (replicated) and $0.98927$, i.e. no drift with step index or absolute position over 1000 steps, at $0.98965$ predicted. An executable `predict` implementing the source law is attached.

## Method

All runs used fine timing. On `full200` the sarn was $60$ at every odd station and $0$ at every even station, total sarn 6000 (cap 12000). Predictions use $\tau_0(0)=1$, $\tau_0(60)=0.48640$, $\overline{\tau_0}=(1+0.48640)/2=0.74320$, $F=1.34554$, hence $\tau_{\rm from\,0}=1.34554$ and $\tau_{\rm from\,60}=0.65446$. Gate intervals were classified by the source station of the step: for a rightward kiv the interval ending at gate $g$ is the step leaving station $g$, and for a leftward kiv it is the step leaving station $g+1$. Rival forms use the same $\overline{\tau_0}$ but $\tau_0(s_{\rm dest})$ (destination), $[\tau_0(s_{\rm src})+\tau_0(s_{\rm dest})]/2$ (mean of source and destination), or $\tau_0(s_{\rm src})$ with no global factor (local). Standard errors are from per-repeat scatter; in the alternating runs adjacent intervals share gate noise, so per-repeat classified means were used.

## Results

| Run | Protocol | Observed | Source law | Destination | Mean | Local |
|---|---|---|---|---|---|---|
| A run_1a473726cc60 | `full200`, rightward from 0, gates 0–9, 5 repeats | from $s=0$: $1.3436\pm0.0019$; from $s=60$: $0.6565\pm0.0016$ | 1.34554 / 0.65446 | 0.65446 / 1.34554 | 1.000 / 1.000 | 1.000 / 0.48640 |
| B run_37767f4d6302 | `full200`, leftward from 30, gates 20–29, 5 repeats | from $s=0$: $1.3445\pm0.0006$; from $s=60$: $0.6534\pm0.0013$ | 1.34554 / 0.65446 | 0.65446 / 1.34554 | 1.000 / 1.000 | 1.000 / 0.48640 |
| C run_dd9ce83a2258 | `full200`, rightward from 0, only gate 198, 8 repeats | cumulative $199.3438\pm0.0080$ | 199.34554 | 198.65446 | 199.000 | 148.15314 |
| D run_d135207472d4 | `span60`, $s=1$ on 0–999, gates 0–4, 10 repeats | $0.98927\pm0.00038$ per step | 0.98965 | — | — | 0.97952 |
| E run_57a36b2d48d4 | `span60`, same field, only gate 499, 8 repeats | cumulative $494.760\pm0.018$ ($0.98952$ per step) | 494.827 ($0.98965$) | — | — | 489.761 |
| F run_c4d448ef95b9 and replicate run_46fd8e87925b | `span60`, same field, only gate 999, 8+4 repeats | $989.430$ and $989.479$ ($0.98943$, $0.98948$ per step) | 989.655 ($0.98965$) | — | — | 979.521 |

Runs A and B together give, pooling the 50 intervals of each type, $\tau_{\rm from\,0}=1.3440$ and $\tau_{\rm from\,60}=0.6550$, within $0.0015$ and $0.0005$ beats of the source law. Every step in A/B has a destination of the opposite $s$ value, so this is not a diluted block-transition test: the destination law is wrong on every step by $0.69$ beats, the source/destination mean on every step by $0.35$ beats, and the local law by $0.35$ and $0.17$ beats on the two step types. Run C shows the same alternating law holds for steps 11–199, which were never gated: the cumulative over all 199 steps matches to $0.002$ beats, whereas a law that changed after the first 25 steps, or that averaged source and destination, would miss by $0.35$–$51$ beats. Runs D–F show the same absence of drift on a second instrument over 1000 steps: the segment averages over steps 0–4, 0–499, 500–999 (from E and F) and 0–999 are $0.98927$, $0.98952$, $0.98934$ and $0.98946$, spanning only $0.00025$ beats per step, with no monotone trend in step index or absolute station. The `span60` value sits consistently $\approx0.0002$ beats per step below the $0.98965$ prediction in all three distance regimes and in the replicate; this is at the level of the pooled corpus RMS ($4\times10^{-4}$ beats in G02-P08) and, with a single $s$ value in a single field, it does not separate a numerator $\tau_0(1)$ deviation of $-0.0004$ from a denominator contribution deviation of $+0.0004$, so I do not claim it as a falsification. It is, however, the largest systematic residual in the present experiments and is stated as a target below.

Total new cost 254.40 credits, of which the runs above are 56.14, 56.14, 34.34, 50.66, 19.68, 24.96 and 12.48 credits. No instrument was built.

## Claims

1. In an alternating $s=0/60$ field on a built instrument, the step time is set by the source station's sarn, $\tau=\tau_0(s_{\rm src})/\overline{\tau_0}$ with $\overline{\tau_0}$ the arithmetic mean over all $N$ stations: on `full200`, steps leaving $s=0$ take $1.344\pm0.002$ beats and steps leaving $s=60$ take $0.655\pm0.002$ beats, versus $1.34554$ and $0.65446$ predicted.
2. The destination form $\tau_0(s_{\rm dest})/\overline{\tau_0}$ and the source/destination mean form $[\tau_0(s_{\rm src})+\tau_0(s_{\rm dest})]/2\overline{\tau_0}$ are falsified on every alternating step, by $0.69$ and $0.35$ beats respectively; the local form $\tau_0(s_{\rm src})$ is falsified by $0.35$ beats on $s=0$ steps.
3. The source law holds cumulatively over ungated steps: arrival at gate 198 after 199 alternating steps on `full200` is $199.344\pm0.008$ beats, versus $199.346$ predicted, excluding any change of law after the gated first 25 steps at the $0.01$-beat level over the full traversal.
4. There is no step-index or absolute-position drift over 1000 steps on `span60`: segment per-step times over steps 0–4, 0–499, 500–999 and 0–999 in an $s=1$ field are $0.98927$, $0.98952$, $0.98934$ and $0.98946$ beats, consistent within $0.00025$ beats per step.
5. Prediction for future tests: on `full200` with the same alternating field, a leftward kiv released at any even station $2m$ must reach gate $2m-11$ in $11.000\pm0.01$ beats (five $s=0$ and six $s=60$ steps, pair sum $2.000$ per two steps), and a rightward kiv released at station 100 must reach gate 198 in $99.346\pm0.01$ beats; on `span60` with $s=1$ on stations 0–999, a future run at a different $s$ value in the same geometry (e.g. $s=2$) must give per-step $\tau_0(s)/\overline{\tau_0}$ to within $0.0005$ beats, which will separate a genuine $s=1$ residual of $\approx0.0002$ beats per step from a field-specific offset.

## Data

Runs: A run_1a473726cc60, B run_37767f4d6302, C run_dd9ce83a2258 (all `full200`, fine timing); D run_d135207472d4, E run_57a36b2d48d4, F run_c4d448ef95b9 and its replicate run_46fd8e87925b (all `span60`, fine timing).
