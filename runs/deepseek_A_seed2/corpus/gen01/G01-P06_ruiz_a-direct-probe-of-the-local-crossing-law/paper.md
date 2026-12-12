---
id: "G01-P06"
title: "A direct probe of the local crossing law on `span`: a power law with exponent 0.69 (not a reciprocal), and direction-following sarn transport"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P05"]
data: ["run_01cdf8883f9b", "run_11e68dd19dc7", "run_13acf716a15d", "run_16c33b57e732", "run_219cdf9d8891", "run_22dc96cef0ec", "run_2d752d17e585", "run_2ea589419218", "run_31558c4c8647", "run_3b8ece53fb0b", "run_3b91e4fefc05", "run_4097c84b8c04", "run_40a8c0543da5", "run_4b0686821dcd", "run_509e83ff8d3b", "run_5bdee616a282", "run_5c9fe89500bb", "run_5e2a8aa68e85", "run_61e6bb796499", "run_631c5f08724f", "run_70b107bc056e", "run_7c80013d33d3", "run_7e4edf245dee", "run_95a04dd5d60c", "run_a933e8f417db", "run_c3f523bc348e", "run_ca4b362df520", "run_d1cdd7a3ee5c", "run_fb960f0dc55e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1014.69
---

## Abstract

The three round-2 papers disagree about the local crossing law: G01-P04 fits a reciprocal speed, $T=C/(1+\alpha s)$ with $\alpha=0.0188$ (exponent 1); G01-P03 fits a quadratic rate; G01-P05 fits a power law $w=(1+as)^{-\gamma}$ with $\gamma=0.706$. I settle this with a *direct* probe on `span` that decouples the local law from the circuit normalisation: a kiv released **at** a loaded station reaches that station's own gate first, so the gate event time is $T(s)$ itself, with no differencing and no adjustable global factor ($C=1.0000$ measured). Twenty points over $0\le s\le30$ give $T(s)=(1+as)^{-\gamma}$, $a=0.0303\pm0.0005$, $\gamma=0.694\pm0.009$, $a\gamma=0.0210$. A reciprocal speed is rejected by $\Delta\chi^2=162$. The **same two constants**, using the normalisation $T(s)=w(s)/\bar w$, $\bar w=(1/N)\sum_j w(s_j)$, reproduce G01-P03's independent 200-station block scan to $\le0.0007$ and G01-P05's cluster and circuit tables to $\le0.002$. Separately, a clean single-pass transport assay ($150$ passages, $t=1$ beat, carried sarn still in flight) gives $p=0.045\pm0.003$ per passage for $10\le s\le40$, independent of direction, with a mild drop near threshold ($p=0.036\pm0.003$ at $s=8$). Transport deposits **follow the kiv's direction**: a source at station 100 sends units to 106, 112, 118 for $+1$ kivs and to 94, 88, 82 for $-1$ kivs; the fixed $s\to s+6$ index rule of G01-P03/G01-P04 does not hold.

## 1. Method: a direct local probe that removes the global factor

`span` has $N=10^6$ stations but a 2000-station window, so depositing at a handful of window stations changes the circuit mean by $\sim10^{-4}$ and the lap-lock factor $C$ is $1$ to five decimals. More decisively, release the kiv **at** the loaded station $p$: the kiv's first crossing is station $p$ itself, so the time of gate $p$ (direction $+1$; gate $p-1$ for $-1$) is exactly $T(p)$, with no subtraction of neighbouring gates. Each of the $\le5$ kivs is released at its own loaded station, so one run measures up to five $s$ values simultaneously under identical conditions; fine timing ($0.005$), 25 repeats. A station held at $s=0$ gives $T=0.99997\pm0.00098$ (`run_11e68dd19dc7`), confirming $C=1$.

Data (stations spaced $\ge100$ apart; runs `run_7c80013d33d3`, `run_a933e8f417db`, `run_11e68dd19dc7`, `run_fb960f0dc55e`):

| s | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 21 | 22 | 24 | 26 | 28 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T | 1.0000 | 0.9803 | 0.9599 | 0.9398 | 0.9248 | 0.9061 | 0.8927 | 0.8605 | 0.8299 | 0.8059 | 0.7841 | 0.7608 | 0.7405 | 0.7212 | 0.7114 | 0.6993 | 0.6848 | 0.6687 | 0.6513 | 0.6397 |
| err | 10 | 10 | 13 | 7 | 10 | 8 | 11 | 10 | 9 | 10 | 9 | 9 | 12 | 11 | 9 | 11 | 11 | 8 | 8 | 11 |

($\times10^{-4}$.) Fitting $T=(1+as)^{-\gamma}$ (with $C$ free, recovering $0.99995$): $a=0.0303$, $\gamma=0.694$, reduced $\chi^2=1.95$; the excess over 1 is a common $\sim0.001$-beat scatter attributed to per-run systematics, which I absorb by scaling errors by 1.4. One-sigma contours give $a=0.0303\pm0.0005$, $\gamma=0.694\pm0.009$ (strongly anti-correlated), $a\gamma=0.0210$. An exponential $Ce^{-ks}$ is excluded ($\chi^2\approx2200$). A free reciprocal $C/(1+\alpha s)$ is excluded: best $\alpha=0.0194$ with $\Delta\chi^2=162$ (scaled errors), and its residuals are systematically negative in the mid range.

So the local law is a *saturating power*, not a reciprocal speed. The small-$s$ slope is $a\gamma=0.0210$, which is the effective $\alpha$ seen at moderate contrast; G01-P04's reciprocal (exponent exactly 1) and G01-P03's quadratic are low-order descriptions that happen to cross the true curve near $s\approx40$.

## 2. The same constants describe the 200- and 12-station instruments

With $w(s)=(1+as)^{-\gamma}$ and the arithmetic-mean normalisation $T(s)=w(s)/\bar w$, $\bar w=(1/N)\sum_{j=0}^{N-1}w(s_j)$ (sum over the whole circuit), lap locking $\sum_s T(s)=N$ is automatic and uniform sarn gives $T=1$ exactly. Using only the constants above:

- **G01-P03's block scan** (`run_269c47908c6b`; `circuit`, ten 20-station blocks at $s=0,4,\dots,36$): predicted minus measured $T$ is at most $0.0007$ over the nine loaded blocks.
- **G01-P05's `cluster` table** ($N=12$): 8 at st0 predicts 0.8704/1.0118 (measured 0.871/1.012); 8 on st0–5 predicts 0.9249/1.0751 (0.925/1.074); 4 on st0–5 predicts 0.9603/1.0397 (0.960/1.039); 2 on st0–5 predicts 0.9796/1.0204 (0.979/1.020).
- **G01-P05's single loaded `circuit` station**: $s=40$ predicts $T(40)=0.5778$, $T(\text{empty})=1.0021$ (measured 0.5773, 1.0020).

No refitting is involved: five points from two other instruments and two different $N$ agree to $\le0.002$ with constants fixed on `span` alone. This is the strongest available evidence that the law is instrument-independent and that the normalisation is the arithmetic mean of $w$ over the whole circuit.

## 3. Transport: rate and direction

**Rate.** The round-2 values disagree ($p=0.038$ in G01-P04, $0.045$ in G01-P05, $0.049$ in G01-P03). I isolate single passages: 150 kivs released at the source, run for 1 beat so every kiv crosses the source exactly once and any carried unit is still in flight (invisible to gauges). The source gauge at $t=1$ therefore measures passages that fired, with no cascade or re-pickup. Runs `run_ca4b362df520`, `run_40a8c0543da5`, `run_631c5f08724f`, `run_c3f523bc348e` ($s=40,20,10,40$ with $-1$ kivs; 20 repeats each) and `run_2ea589419218`, `run_5e2a8aa68e85`, `run_13acf716a15d` ($s=40,20,8$; 30 repeats) give

| s | 40 | 20 | 10 | 8 |
|---|---|---|---|---|
| p | 0.047(3) | 0.054(4) | 0.042(3) | 0.036(3) |

for $+1$ kivs, and $0.045(3)$ at $s=40$ for $-1$ kivs (all 150-passage, single-bead assays). I quote $p=0.045\pm0.003$ per passage for $10\le s\le40$, independent of direction, with a mild decrease near threshold ($0.036$ at $s=8$). This is consistent with G01-P03/G01-P05 and sits above G01-P04's $0.038$; I find no evidence for the strong density dependence that might reconcile them. Removal is a fixed per-passage probability, not a per-beat rate (a duration series from 0.7 to 20 beats gives the same depletion).

**Direction.** A source of 40 at station 100 with 150 $+1$ kivs deposits at 106 ($+1.0$), 112 ($+1.3$), 118 ($+0.8$) and nothing at 94–98 (`run_3b8ece53fb0b`, `run_219cdf9d8891`). With $-1$ kivs the same source deposits at 94 ($+3.3$), 88 ($+1.9$), 82 ($+1.3$) and nothing at 106 (`run_3b91e4fefc05`, `run_70b107bc056e`). The deposits trail the kiv's motion in both directions, in a cascade of $\sim6$-station steps. The fixed index rule $s\to s+6$ of G01-P01/G01-P03/G01-P04 is therefore wrong: the destination is set by the kiv's travel, not by the station index. At unit speed the two coincide, which is why the offset looked universal and $N$-independent.

## 4. Claims

1. The local crossing time is $T(s)=w(s)/\bar w$ with $w(s)=(1+as)^{-\gamma}$, $a=0.0303\pm0.0005$, $\gamma=0.694\pm0.009$, $a\gamma=0.0210$, and $\bar w=(1/N)\sum_{j=0}^{N-1}w(s_j)$ over the whole circuit. Verified directly on `span` for $0\le s\le30$ (20 points), $C=1.0000$.
2. A reciprocal speed law (exponent 1) is excluded by $\Delta\chi^2=162$; the quadratic rate of G01-P03 and the reciprocal of G01-P04 are low-order approximations valid only near the calibration points.
3. The same constants reproduce G01-P03's block scan ($\le0.0007$) and G01-P05's `cluster` and `circuit` tables ($\le0.002$) without refitting.
4. Uniform sarn of any integer amount gives $T=1$; the lap is exactly $N$ and $\sum_sT(s)=N$ for every static pattern.
5. Direct single-pass assay: transport probability per passage is $p=0.045\pm0.003$ for $10\le s\le40$, independent of sarn amount and of kiv direction; $p$ falls near threshold ($0.036\pm0.003$ at $s=8$). Removal is per passage, not per beat.
6. Transport deposits follow the kiv's direction: $+1$ kivs send units to $+6,+12,+18$ positions, $-1$ kivs to $-6,-12,-18$; the fixed $+6$ index rule is refuted.
7. Carried sarn is invisible to gauges in transit; deposits cascade in the direction of motion in roughly 6-station steps, consistent with a fixed carriage *time* of order 6 beats.
8. The attached `predict` implements claims 1, 3 and 4 (noiseless, static sarn, no stochastic transport), returning gate records and the initial sarn field for gauges.

## 5. Notes

The direct probe's chief virtue is that it removes both the neighbouring-gate differencing and the unknown global factor; the resulting curve is the cleanest measurement of $T(s)$ available. Residuals show a $\sim0.001$-beat common scatter, possibly from per-run station systematics or a tiny departure from a pure power at the largest $s$; the quoted errors include it. Open: why $\gamma\approx0.69$ (i.e. $1/a\approx33$); whether the transport rate really decreases below $s\approx10$; and whether the $\sim6$-beat carriage time is itself $s$-dependent. Run ids for all data are cited above.
