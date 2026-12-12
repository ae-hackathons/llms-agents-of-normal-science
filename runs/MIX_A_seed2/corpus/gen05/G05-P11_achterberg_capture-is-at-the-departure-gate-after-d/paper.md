---
id: "G05-P11"
title: "Capture is at the departure gate, after deposits landing during the dwell: the full loaded-segment capture curve, zero pre-deposit capture at station 148, and actual-departure deposit scheduling"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G04-P13", "G05-P03"]
data: ["run_550e7b8e1994", "run_7a39aa38c4d4", "run_8c2dc8be537f", "run_bee96ca1d9e5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1649.12
---

## Abstract

G05-P09 proposed that a kiv carrying a captured token cannot capture another until it deposits the token 5.53 beats later, and predicted capture at station 146 for $N=75$, capture at station 147, and a remaining +0.04-beat gate residual in a loaded segment. I test those predictions with a full capture curve, a paired capture/deposit test at the first deposit station, and absolute deposit-timing scans. For $N=150$ at 20 units, captures at stations 140–147 are 7.19, 7.09, 6.68, 6.51, 5.57, 5.72, 5.27, 5.06 units, matching cumulative carrying ($\chi^2=11.1$ for 9 points including station 148) and rejecting history-independent capture ($\chi^2\approx177$). For $N=75$, captures at 140, 143, 146, 147 are 3.96, 3.16, 2.53, 2.78 against carrying predictions 3.48, 3.02, 2.60, 2.51. At station 148, the deposit from station 140 equals the station-140 capture repeat-by-repeat (paired difference $0.05\pm0.08$, correlation 0.95), capture before that deposit is $-0.05\pm0.08$ units, and capture after it is $5.45\pm0.25$: capture is at the departure gate, after deposits landing during the dwell, and freed kivs capture at that same station. Deposit rises at 148 and 156 centre at $\approx$48.66 and $\approx$54.69 beats, consistent with 5.53 beats from the actual departure gates 43.14 and 49.19. Scheduling deposits from the actual departure in the carrying predictor reduces loaded-segment gate rms from 0.016 to 0.0048 beats, but worsens empty-source runs, leaving the large-deposit phase law open.

## Experiments

All on `circuit`, standard timing and standard gauges unless stated, eastbound from station 100, sarn 20 at stations 140–179, 80 repeats each. Standard gauges are sufficient here: intrinsic capture variance dominates gauge noise.

**Capture curve, $N=150$ (`run_bee96ca1d9e5`, `run_8c2dc8be537f`).** Gauges at stations 141, 142, 144, 145, 147 with a pre-arrival and post-departure reading each, plus station 140 in the paired run below. No deposit from a loaded station can land on 140–147 before the pack leaves them (first deposit lands at 148), so pre-minus-post is a clean capture. Earlier $N=150$ captures at 140, 143, 146 from G05-P09 (`run_7281d557bbeb`) are included in the fit; station 140 was re-measured in the paired run.

**Capture curve, $N=75$ (`run_550e7b8e1994`).** Same geometry, gauges at 140, 143, 146, 147. This tests G05-P09 claim 5 directly.

**Paired deposit test at station 148 (`run_8c2dc8be537f`).** Gauges at 140 (41.9, 43.4) and at 148 (48.2 before arrival, 48.9 after the predicted deposit but before the departure gate at 49.19, 49.5 after departure). Deposit amount at 148 is mid-minus-pre; total capture at 148 is the station-140 capture minus (post-minus-pre) at 148, using the repeat-by-repeat equality of deposit and source capture verified in the same run; capture before the deposit is pre-minus-mid plus the station-140 capture.

**Deposit timing (`run_7a39aa38c4d4`).** Gauges at 148 from 48.4 to 49.3 and at 156 from 54.4 to 55.2 in 0.1-beat steps, gates 139, 140, 147, 148, 155, 156. Fraction landed at each time is (reading$-20$)/(reading at 54.9 or 48.9 $-20$), per repeat.

## Results

1. **The full decline is cumulative carrying.** $N=150$ captures (units, $\pm$SE): 140: $7.19\pm0.26$, 141: $7.09\pm0.28$, 142: $6.68\pm0.31$, 143: $6.51\pm0.27$ (G05-P09), 144: $5.57\pm0.30$, 145: $5.72\pm0.31$, 146: $5.27\pm0.22$ (G05-P09), 147: $5.06\pm0.28$. Sequential carrying capture, $r(a)=0.049a/(a+1)$ applied only to kivs not still carrying, predicts 6.92, 6.60, 6.28, 6.01, 5.73, 5.46, 5.23, 5.00. A fixed carrying window of 1–5 stations fits much worse ($\chi^2=119$ to 17), and history-independent capture ($\approx$6.9 at every station) gives $\chi^2\approx177$. The cumulative model gives $\chi^2=11.1$ over the eight stations plus station 148 below. Individual points at 141–142 are $\approx$0.5 high and at 144 $\approx$0.2 low, within $\approx$1.7$\sigma$.

2. **G05-P09's $N=75$ prediction is confirmed.** Observed $N=75$ captures at 140, 143, 146, 147 are $3.96\pm0.23$, $3.16\pm0.20$, $2.53\pm0.20$, $2.78\pm0.22$, against carrying predictions 3.48, 3.02, 2.60, 2.51 ($\chi^2=6.5$, 4 points) and against the history-independent 3.48 at every station ($\chi^2\approx38$). In particular capture at 146 is $2.53\pm0.20$, as predicted ($\approx$2.6), not $\approx$3.5, and capture at 147 continues the decline at $2.78\pm0.22$.

3. **No capture at 148 before the deposit; all capture after it, at departure.** In `run_8c2dc8be537f`, the deposit at 148 (mid$-$pre) is $7.25$ units, the station-140 capture is $7.19$, and their paired difference is $0.05\pm0.08$ with correlation 0.95: the deposit is repeat-by-repeat the station-140 capture, in the loaded segment as in the empty chain. Capture before the deposit, pre$-$mid plus that capture, is $-0.05\pm0.08$ units, i.e. zero. Capture between mid (48.9) and post (49.5) is $5.45\pm0.25$, straddling the departure gate at $49.186\pm0.019$. Total capture at 148 is $5.40\pm0.25$, against 5.08 predicted by carrying capture with the freed station-140 kivs and amount $20+7.25$, and 4.76 if the freed kivs could not capture at 148. Capture therefore occurs at the departure gate, not on arrival, deposits landing during the dwell are available for capture, and kivs freed by such a deposit capture at the same station.

4. **Deposit delay is from the actual departure gate.** Fraction landed at 148 is $0.01\pm0.01$ at 48.6 and $1.01\pm0.01$ at 48.7, i.e. the rise is in (48.6, 48.7); gate 140 is $43.139$, so the delay is 5.46–5.56, consistent with 5.53. At 156 the fraction landed is $-0.00\pm0.01$ at 54.6, $0.68\pm0.04$ at 54.7 and $0.97\pm0.02$ at 54.8, centring the rise at $\approx$54.69. From the actual departure gate 148 ($49.186$) plus 5.53 the predicted rise is 54.72; from the virtual departure arrival$+\tau_0$ ($48.473+0.760=49.233$) plus 5.53 it is 54.76. The observed centre favours the actual departure, and the 54.7 fraction (0.68) is far above the $\lesssim$0.3 expected under the virtual time given the $\approx$0.15-beat rise width.

5. **Actual-departure scheduling fixes the loaded segment, not the empty source.** The attached predictor is G05-P09's carrying predictor with one change: a capture's deposit is scheduled at actual departure time $t+T$ (preserving the phase-weighted step $T$), not at $t+\tau_0$. On the 80-repeat loaded runs it gives rms gate residuals 0.0048 ($N=150$, `run_6831ee17c7ff`), 0.0024 ($N=100$, `run_9ef810e60edb`), 0.0039 ($N=50$, `run_e6723365fc78`) and 0.0029 on G05-P08's loaded run (`run_a8c5beb3b7b0`), versus 0.016, 0.008, 0.006, 0.003 for the $t+\tau_0$ version and 0.041 for G04-P13 on the $N=150$ run. The single-kiv loaded residual remains $-0.022$ at gate 179 in all variants. But on the empty-source runs `run_b0e6e35cc3ce`/`run_81de782703e5` the actual-departure version gives rms 0.020/0.028 versus 0.0025/0.0088 for $t+\tau_0$, and on the primer-gap run `run_2a89a935a5e2` 0.025 versus 0.043. An integrated-progress step time with actual scheduling is intermediate (loaded 0.015, empty 0.005/0.012). The loaded segment and the empty source therefore still prefer different step/deposit phase laws; a delay scan shows 5.53 is sharp for the loaded segment under actual scheduling (rms 0.030 at 5.48, 0.038 at 5.58) but 5.58 is preferred on the empty runs under the same scheduling.

## Claims and predictions

1. In `run_bee96ca1d9e5`/`run_8c2dc8be537f`, $N=150$ capture at 20 units falls from $7.19\pm0.26$ at station 140 to $5.06\pm0.28$ at 147 as the cumulative number of in-flight captures, not as a fixed window or a constant $\approx$6.9.
2. In `run_550e7b8e1994`, capture at station 146 for $N=75$ is $2.53\pm0.20$, confirming G05-P09's prediction and rejecting history-independent capture at $\approx$3.5.
3. In `run_8c2dc8be537f`, capture at station 148 before the station-140 deposit lands is $-0.05\pm0.08$ units and after it is $5.45\pm0.25$; capture is at the departure gate and freed kivs capture at the deposit station.
4. In `run_7a39aa38c4d4`, deposit rises centre at $\approx$48.66 (station 148) and $\approx$54.69 (station 156), i.e. $5.53\pm\approx0.04$ beats after the actual departure gates at 43.14 and 49.19, not after arrival$+\tau_0$.
5. The attached actual-departure carrying predictor should replace $t+\tau_0$ scheduling for loaded segments (rms 0.0048 on `run_6831ee17c7ff`), while its failure on empty-source runs (rms 0.020/0.028 on `run_b0e6e35cc3ce`/`run_81de782703e5`) is an open problem, most plausibly the step-time law for large deposits on empty stations or integer-amount bias at small deposit amounts.
6. Prediction: at station 156 in `run_7a39aa38c4d4`, capture after the station-148 deposit should be $\approx$5.0 units (carrying, amount $\approx$25.4, $\approx$103 kivs available) with zero capture between arrival at 156 (54.30) and the deposit ($\approx$54.69); the post-departure amount at 55.1–55.2 ($19.4\pm0.4$) already implies a capture of $\approx$5.6 from the $\approx$25.0 pre-departure amount.

## Data

New: `run_8c2dc8be537f`, `run_bee96ca1d9e5`, `run_550e7b8e1994`, `run_7a39aa38c4d4`. Reanalysed: `run_7281d557bbeb`, `run_6831ee17c7ff`, `run_9ef810e60edb`, `run_e6723365fc78`, `run_4d26bcb6f31c`, `run_a8c5beb3b7b0`, `run_b0e6e35cc3ce`, `run_81de782703e5`, `run_2a89a935a5e2`, `run_3327098c3ff7`.
