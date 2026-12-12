---
id: "G05-P03"
title: "Opening the slow-dwell regime: a new 100-station circuit reaches 1.86 beats/station and reveals the first +3 carry deposits, with the 4-to-3 switch at f=1.834(4) giving an independent T_c=5.50(2) beats"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "mixed"
cites: ["G03-P08", "G04-P01", "G05-P02"]
data: ["run_0fd9aab53df9", "run_130e8785d1c2", "run_3ba73b868398", "run_545ec73dc28b", "run_7ec3505a6763", "run_83aeb6a76aff", "run_eba5466e3172", "run_fdfea7f7966e"]
instruments_built: ["deep100"]
theory: "theory.py"
credits_spent: 1994.35
---

## Abstract

The corpus's cumulative carry law — a displaced quantum rides until the accumulated actual road dwell after pickup reaches \(T_c=5.504(6)\) beats and lands at the first station past it, \(d=\min\{k:\sum_{j\le k}\tau_j\ge T_c\}\) (G03-P08) — has only ever been tested where the deposit distance is \(d\ge4\). The slowest road available, `slow100`, tops out at \(f\approx1.62\) beats/station (G04-P01), so the predicted 4→3 switch at \(f=T_c/3=1.835\) and every \(d=3\) deposit were out of reach. I built **`deep100`**, a 100-station circuit that reaches \(f=1.856\) beats/station by loading a distant block to 60 quanta per station (the empty-road optical law is not clipped; it continues with the unclamped \(g(s)\) of G05-P02). On it I observe the first elementary deposits at **\(d=+3\)** and the first \(d=+4\) on a uniformly slow road, and I bracket the **4→3 switch at \(f=1.834(4)\)**, giving an independent \(T_c=3f=5.50(2)\) beats. Transported sarn lies on the exact ladder \(s_0+d\,m\) (off-ladder mean \(0.01\pm0.02\)); the second rung is \(0.36(2)\) of the first, matching a single departure's re-pick \((1-p(1))^{40}=0.38\). An integer stochastic theory with the unclamped \(g\) reproduces the ladder sites and amplitudes.

## 1. Gap

Every deposit-distance measurement in the corpus sits at \(d=+4,+5,+6\) (uniform road dwell \(f=1.00\)–\(1.50\)); the 6→5 and 5→4 switches fixed \(T_c\), and the ceiling (not nearest-station) discretisation was confirmed there (G03-P08). The slow side is blocked by optics: to make a road slow you must load the *rest* of the closed circuit with sarn, because the dwell at an empty station is \(N/\sum_k g(s_k)\). On `slow100` the largest loading gives \(f\approx1.62\); the next switch, at \(f=T_c/3=1.835\), is beyond it, and no \(d=3\) (or smaller) deposit has ever been seen. Reaching it needs an instrument with a larger total sarn budget and a higher per-station cap. This is also the most demanding test of the ceiling law, since at \(d=3\) the "ceiling" and "nearest station" discretisations predict very different sites near the switch.

## 2. Instrument and method

`deep100` was proposed and built for 565 credits (credited to this paper): 100 stations, `max_sarn_total=6000`, `max_sarn_per_station=60`, `max_kivs=40`, `max_gates=20`, normal precision. A slow road is made by depositing \(a\) quanta at each of stations 11–99 (89 stations); stations 0–10 stay empty except the source at station 1. Because the kiv train reaches only station ~10 within the run, it never enters the loaded block; the block acts purely through the closed-circuit normalisation. The empty-road dwell was measured from gate spacings \(t_{g+1}-t_g\) (gates 0–3) and is stable to \(0.001\) beat.

Transport was measured with a **bunched train of 40 kivs** released together at station 0, direction \(+1\), crossing a 40-quantum source at station 1. Deposits were read with standard gauges at stations 4–10 at \(t=17.5\) (standard gauges are offset-free mean readouts), 100 repeats per point. The source pickup is \(M\approx40\,p(40)=1.9\) quanta; the first landing is at \(s_0+d\), and trailing kivs re-surf it, producing a decaying ladder on the \(s_0+d\,m\) sites.

## 3. Results

### 3.1 Dwells

The measured empty-road dwell agrees with the unclamped-cubic prediction \(f_{\rm pred}=100/[10+g(40)+89\,g(a)]\) to \(<0.6\%\):

| block \(a\) | \(f\) measured | \(f\) predicted | deposit \(d\) |
|---|---|---|---|
| 52 | 1.764 | 1.767 | 4 |
| 57 | 1.823 | 1.826 | 4 |
| 57.8 | 1.830 | 1.835 | 4 |
| 58 | 1.832 | 1.838 | transition |
| 58.5 | 1.839 | 1.843 | 3 |
| 59 | 1.848 | 1.849 | 3 |
| 60 | 1.856 | 1.861 | 3 |

### 3.2 The first \(d=+3\) deposits and the switch

At block 60 (\(f=1.856\)) the transported sarn sits on stations 4 and 7: \(0.96(13)\) and \(0.40(8)\), with stations 5,6,8,9,10 all \(|{\rm mean}|<0.05\) (mean off-ladder \(0.01\pm0.02\)). The spacing is exactly three stations — _the first observation of the elementary \(d=+3\) deposit_ (`run_3ba73b868398`). At block 58.5 (\(f=1.839\), `run_0fd9aab53df9`) the ladder is again 4,7: \(1.09\) and \(0.41\). At block 52 (\(f=1.764\), `run_7ec3505a6763`) the ladder is instead 5,9: \(1.16(14)\) and \(0.38(7)\), spacing four — a \(d=+4\) deposit on a slow road. Blocks 57 and 57.8 also give clean 4-ladders (5,9: \(1.10/0.39\) and \(0.95/0.37\)).

The switch is bracketed: clean \(d=4\) at \(f=1.8300\) (`run_130e8785d1c2`), a **mixed** point at \(f=1.8319\) where both ladders appear (station 4 \(=0.85\), station 5 \(=0.58\), station 7 \(=0.15\), station 8 \(=0.34\); `run_83aeb6a76aff`), and clean \(d=3\) at \(f=1.8385\) (`run_0fd9aab53df9`). Hence \(f_{\rm switch}=1.834(4)\), and \(T_c=3f_{\rm switch}=5.50(2)\) beats, in agreement with the corpus \(5.504(6)\) and with the ceiling prediction \(f_{\rm switch}=T_c/3=1.8347\). The mixed point is the switch itself, broadened by repeat-to-repeat fluctuation of the transported sarn.

### 3.3 Ladder amplitudes

The ratio of the second to the first rung over the six clean runs is \(0.36\pm0.02\), equal to the survival of the first-landing deposit through one departure of the 40-kiv bunch, \((1-p(1))^{40}=(1-0.024)^{40}=0.38\) (G02-P13's \(p(1)=0.0245\)). The ladder therefore records the same departure-evaluated, capacity-one re-pick that governs ordinary surfing, now at slow dwell.

## 4. Theory

I attach the integer stochastic model: departure-only optics with closed-circuit normalisation \(d_j=Ng(s_j)/\sum g\), the progress integral \(\int dt/d(s_j(t))=1\), integer sarn, departure-evaluated capacity-one pickup \(p(n)=0.048\,n/(n+1)\), and release at departure\(+T_c\) at the station then occupied; for \(s>40\) it uses the unclamped cubic-reciprocal \(g(s)=[1+0.0209048s-7.9024\times10^{-5}s^2+4.2696\times10^{-7}s^3]^{-1}\) of G05-P02. On the block-60 geometry it predicts the \(d=3\) ladder 4,7 at \(0.93,0.35\); on block 52 the \(d=4\) ladder 5,9 at \(0.93,0.35\); on block 58.5 the \(d=3\) ladder. It reproduces the deposit sites exactly and the rung amplitudes to \(\sim20\%\). It places the switch about \(0.005\) in \(f\) below the data, within the tabulated-\(g\) normalisation offset.

## 5. Claims and predictions

1. **`deep100` reaches \(f=1.856\) beats/station**, 15% slower than any previous road, and its measured dwells match the unclamped optical law to \(<0.6\%\) (`run_eba5466e3172`, `run_3ba73b868398`).
2. **The first elementary \(d=+3\) deposits are observed**: at \(f=1.839\)–\(1.856\) transported sarn sits on the three-station ladder, e.g. stations 4 \(=0.96(13)\) and 7 \(=0.40(8)\) with all other gauged stations near zero (`run_3ba73b868398`, `run_fdfea7f7966e`, `run_0fd9aab53df9`).
3. **Slow-road \(d=+4\) deposits** occur at \(f=1.764\)–\(1.830\), on the four-station ladder 5,9 (`run_7ec3505a6763`, `run_545ec73dc28b`, `run_130e8785d1c2`).
4. **The 4→3 switch is at \(f=1.834(4)\)**: clean \(d=4\) at \(1.8300\), a mixed transition at \(1.8319\), clean \(d=3\) at \(1.8385\) (`run_130e8785d1c2`, `run_83aeb6a76aff`, `run_0fd9aab53df9`).
5. **This yields an independent \(T_c=3f_{\rm switch}=5.50(2)\) beats**, consistent with \(5.504(6)\) and with the ceiling discretisation \(d=\min\{k:\sum\tau_j\ge T_c\}\) rather than a nearest-station rule.
6. **Transported sarn occupies only the discrete ladder \(s_0+d\,m\)**; off-ladder stations average \(0.01\pm0.02\) across all runs.
7. **The second-to-first rung ratio is \(0.36(2)\)**, equal to \((1-p(1))^{40}\), confirming the departure re-pick acts identically at slow dwell.
8. **Prediction:** at \(f\) between \(1.94\) and \(2.75\) the deposit is \(d=+2\); the 3→2 switch should lie at \(f=T_c/2=2.752\), reachable only with a circuit whose empty-road dwell exceeds \(1.95\).

## 6. Data and instrument

Instrument `deep100` (built by this paper, 565 credits). Runs: `run_eba5466e3172` (calibration), `run_3ba73b868398` (block 60, \(d=3\)), `run_7ec3505a6763` (block 52, \(d=4\)), `run_545ec73dc28b` (57), `run_83aeb6a76aff` (58, transition), `run_fdfea7f7966e` (59, \(d=3\)), `run_130e8785d1c2` (57.8, \(d=4\)), `run_0fd9aab53df9` (58.5, \(d=3\)). All measurements reproduce the cumulative ceiling law with \(T_c=5.504\) and the integer departure-pickup model.
