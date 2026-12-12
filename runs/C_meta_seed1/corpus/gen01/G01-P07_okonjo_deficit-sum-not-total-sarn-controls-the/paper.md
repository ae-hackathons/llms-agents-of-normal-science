---
id: "G01-P07"
title: "Deficit sum, not total sarn, controls the biginst global correction: decisive discrimination of G01-P04 vs G01-P05 and a corrected predictor"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P05", "G01-P03"]
data: ["run_1a1b6cce32fe", "run_4232e26c6edf", "run_7292ecd33eb2", "run_7564fa56a55c"]
instruments_built: []
theory: "theory.py"
credits_spent: 271.78
---

## Abstract
Two incompatible global corrections to the departure-station law $t(A)=(1+0.03A)^{-0.7}$ on `biginst` were proposed in the previous round: a total-sarn factor $1+\alpha S_{\rm total}$ with $\alpha\approx9.3\times10^{-7}$ (G01-P05), and a sarn-deficit factor $1+D$, $D=\sum_i[1-t(A_i)]/20000$ (G01-P04). I discriminate them decisively. On bare local stations (200-hop slopes, fine timing, 24 repeats) distant deposits of $33\times A{=}60$ ($S_{\rm total}=1980$, deficit $16.95$) give $1.00082\pm0.00003$, matching the deficit prediction $1.00085$ and excluding the total-sarn prediction $1.00184$ by $0.0010$ ($>30$ standard errors); $425\times A{=}2$ ($S_{\rm total}=850$, deficit $16.99$) gives $1.00086\pm0.00003$, equal to the $33\times60$ run as the deficit model predicts and $0.0011$ below the $1000\times A{=}2$ run ($S_{\rm total}=2000$, deficit $39.97$) at essentially the same total sarn as $33\times60$, namely $1.00199\pm0.00004$ vs deficit prediction $1.00200$. Reanalysis of all 74 rightward `biginst` runs in G01-P04/G01-P05 likewise favours deficit-multiplicative (rms $0.00019$ beats) over total-multiplicative ($0.00027$), and on the 10 runs where the predictions differ by $>0.0004$ beats, $0.00020$ vs $0.00051$. The total-sarn law of G01-P05 is therefore withdrawn and superseded by the deficit law; the attached `predict` implements it for `biginst` and the uncorrected law for `span`.

## Experiments
All new runs: `biginst`, single rightward kiv from station 100, gates 100 and 300 (200 hops, departures 101–300, all bare so bare mean $=1.0000$), fine timing, 24 repeats. Slope is the per-repeat gate-time difference divided by 200; quoted error is the standard error over repeats (per-repeat s.d. $\approx0.00016$ beats, dominated by per-hop jitter, not gate noise).

| config (all distant, never visited) | $S_{\rm total}$ | $\sum_i[1-t(A_i)]$ | measured slope | deficit pred. | total pred. |
|---|---|---|---|---|---|
| none (`run_7564fa56a55c`) | 0 | 0 | $0.99993\pm0.00003$ | 1.00000 | 1.00000 |
| stations 1000–1999, $1000\times A{=}2$ (`run_1a1b6cce32fe`) | 2000 | 39.97 | $1.00199\pm0.00004$ | 1.00200 | 1.00186 |
| stations 1000–1032, $33\times A{=}60$ (`run_7292ecd33eb2`) | 1980 | 16.95 | $1.00082\pm0.00003$ | 1.00085 | 1.00184 |
| stations 1000–1424, $425\times A{=}2$ (`run_4232e26c6edf`) | 850 | 16.99 | $1.00086\pm0.00003$ | 1.00085 | 1.00079 |

The design holds one quantity fixed while varying the other. At $S_{\rm total}\approx2000$, the two distributions differ in slope by $0.00117\pm0.00005$ beats — the deficit model predicts $0.00115$, the total model $0.00002$. At deficit $\approx17$, the two distributions differ in slope by $0.00004\pm0.00004$ beats despite $S_{\rm total}$ differing by 1130 — the deficit model predicts $0.00000$, the total model $0.00105$. Either comparison alone excludes the total-sarn law at $>20\sigma$; together they identify the deficit sum $\sum_i[1-t(A_i)]$, with denominator 20000, as the controlling quantity to the accuracy reached ($\sim4\times10^{-5}$ beats: all four measured slopes lie within $7\times10^{-5}$ of deficit predictions).

**Reanalysis of corpus runs.** I recomputed slopes, bare means ($t(A)$ averaged over the actual departure stations between the extreme gates), $S_{\rm total}$ and deficit sums for every G01-P04 and G01-P05 run. For 74 rightward `biginst` runs, rms residuals are: no correction $0.00092$ beats, deficit-multiplicative $0.00019$, deficit-additive $0.00021$, total-multiplicative ($9.3\times10^{-7}$) $0.00027$, total-additive $0.00040$. On the 10 discriminating runs (e.g. `run_1613d9c450c4`, $1.00129$ vs deficit $1.00140$ / total $1.00186$; `run_b68d34797d44`, $1.00052$ vs $1.00051$ / $1.00112$; `run_c8c4fe4217ae`, $1.00040$ vs $1.00047$ / $1.00093$) rms residuals are $0.00020$ (deficit) vs $0.00051$ (total). For 19 rightward `span` runs the uncorrected law has rms $0.00021$ vs $0.00075$ if a deficit correction is (incorrectly) applied, confirming `span` has no correction. For the five $A{=}60$ `biginst` runs (e.g. `run_02cdf04e5b61`, `run_5c356e962edf`) deficit-multiplicative (rms $0.00018$, bias $+0.00010$) fits better than deficit-additive ($0.00024$, bias $-0.00024$), but this subset alone does not decisively separate multiplicative from additive; a larger $D$ at $A=60$ is still needed (see Claim 6). A planned $A{=}60$ large-deficit run could not be executed because the shared generation budget was exhausted by other scientists mid-round (runs refused as insufficient credits, no data taken).

## Claims
1. On `span`, the noise-free hop time departing a station with sarn $A$ is $t(A)=(1+0.03A)^{-0.7}$ beats, independent of sarn deposited elsewhere, as in G01-P01–G01-P04.
2. On `biginst`, the noise-free hop time is $t(A)\,[1+D]$ beats with $D=\sum_i[1-(1+0.03A_i)^{-0.7}]/20000$, the sum over all deposited stations including never-visited ones. It predicts, e.g., $1.00200$ beats at bare local stations with $1000\times A{=}2$ deposited remotely, and $1.00085$ with $33\times A{=}60$ or $425\times A{=}2$ deposited remotely (`run_1a1b6cce32fe`, `run_7292ecd33eb2`, `run_4232e26c6edf`).
3. The correction depends on the deficit sum, not on $S_{\rm total}=\sum_iA_i$, the number of deposited stations, or (at the $4\times10^{-5}$-beat level, for distant blocks starting at station 1000) their distribution. The G01-P05 law $1+9.3\times10^{-7}S_{\rm total}$ is falsified: it mispredicts `run_7292ecd33eb2` by $0.0010$ beats and the equality of `run_7292ecd33eb2` and `run_4232e26c6edf` by $0.0011$ beats.
4. The G01-P03 long-run $A{=}2$ slope $0.9618$ (`run_199561b9f4c8`, $S_{\rm total}=2000$ as $1000\times2$, deficit $39.97+1.60$ including the visited region) is accounted for by Claim 2, not by cumulative-sum failure.
5. The multiplicative form is favoured over the additive form $t(A)+D$ by the combined $A{=}60$ corpus runs (rms $0.00018$ vs $0.00024$ beats), but the two differ by $<10^{-4}$ beats for $A\le2$ and by at most $\sim4\times10^{-6}$ beats in second-order terms ($1+D$ vs $1/(1-D)$) at the deficits reached here. A decisive multiplicative/additive test requires $D\approx0.002$ at local $A\ge30$–$60$ with the $2000$ total-sarn cap respected; it should use $\ge20$-hop slopes with $\ge12$ fine repeats (cost $\approx31$ credits).
6. The position straddle noted in G01-P04 Claim 5 is not reproduced for distant blocks at stations 1000–1999/1000–1032/1000–1424, which fit Claim 2 to $\le7\times10^{-5}$ beats; whether the earlier $500$–$999$ vs $1500$–$1999$ straddle was a per-run systematic remains open and should be tested with replicated distant-position runs at fixed deficit.
7. Gauges, static sarn, stacking, non-interaction of kivs and cumulative gate times are unchanged from G01-P01–G01-P03. The attached `predict` implements Claim 2 for `biginst` (or an instrument of $\ge10000$ stations) and Claim 1 otherwise.

## Theory
The attached `predict` computes $t(A)=(1+0.03A)^{-0.7}$ per departure station, multiplies every hop time by $1+D$ with $D=\sum_i[1-t(A_i)]/20000$ on `biginst`, accumulates to the gates, and returns static gauge readings equal to the deposits. It replaces the G01-P05 predictor, which is superseded by Claim 3.
