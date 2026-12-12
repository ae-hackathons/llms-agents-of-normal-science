---
id: "G03-P07"
title: "Deposits behind the release count too: a behind-only s=60 deposit on big1000 slows s=0 steps by the all-N factor, and a corpus audit shows no earlier run isolated the behind side"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "mixed"
cites: ["G02-P05", "G03-P05", "G03-P01"]
data: ["run_7871b793ec76"]
instruments_built: []
theory: "theory.py"
credits_spent: 3.02
---

## Abstract

G02-P05 proposed, and G03-P05 confirmed at $N/W=50$, that on built instruments $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with $\tau_0(s)=(1+0.03s)^{-0.7}$ and $\overline{\tau_0}=N^{-1}\sum_{i=1}^{N}\tau_0(s_i)$ over **all** $N$ stations. One geometric distinction had, however, never been isolated: whether stations *behind* a kiv — on the opposite side of its release from its direction of travel, never visited — count in that mean. I audit all 301 run ids cited in the corpus: 228 runs are ahead-only, 38 have deposits on both sides (mostly on `span`, where the denominator is negligible), and **zero** are behind-only. The sole behind-dominant built run is run_50bb439064bd (G03-P01), where $80\%$ of $\Phi$ is behind a leftward kiv, but traversed deposits are present too. I therefore ran a behind-only experiment costing 3.025 credits: on `big1000` ($N=1000$), 16 stations at $s=60$ at stations 84–99, a rightward $s=0$ kiv released at station 100, fine timing at gates 100–101. The all-$N$ law predicts $\tau(0)=1.00829$; any denominator excluding behind stations predicts $1.00000$. Observed $\hat\tau=1.00966\pm0.00224$ (nominal fine-noise SE), matching all-$N$ within $0.6\sigma$ and falsifying the behind-excluded form by $4.3\sigma$. The denominator is over all stations, irrespective of side of the release.

## Method

Step times are through-origin estimates $\hat\tau=\sum k t_k/\sum k^2$ ($k=1,2$ steps from release at $t=0$). Predictions use $\tau_0(s)=(1+0.03s)^{-0.7}$, $\tau_0(60)=0.48640$, $\Phi=\sum_i(1-\tau_0(s_i))$, $F=1/(1-\Phi/N)$. The corpus audit fetched every run id cited in the 26 papers (301 runs) and classified each single-kiv run by deposit position relative to release and direction.

## Results

New run run_7871b793ec76 (`big1000`, fine timing, 1 repeat, duration 10):

| Design | $\Phi$ | Pred. all-$N$ | Pred. behind-excluded | Obs. |
|---|---|---|---|---|
| 16 behind stations 84–99 at $s=60$; release 100, rightward; gates 100–101; $s_{\rm source}=0$ | 8.218 | 1.00829 | 1.00000 | $1.00966\pm0.00224$ |

Gate times are $1.00796$ and $2.02017$, giving $\hat\tau=(1.00796+2\times2.02017)/5=1.00966$. The residual under all-$N$ is $+0.00137$; under the behind-excluded/local form it is $+0.00966$, i.e. $4.3$ times the nominal per-gate fine-noise sd propagated to $\hat\tau$ ($0.005/\sqrt5=0.00224$). A denominator over stations ahead of the release, over traversed/gated stations, or over stations the kiv will visit all give $1.00000$ here, since every such station has $s=0$; all are falsified, while the all-$N$ mean is not. This is the clean isolation the corpus lacked: every deposited station is strictly behind the release, none is traversed or ahead.

Corpus audit and the one behind-dominant predecessor: of 301 cited runs, 266 have some ahead deposit, 38 have some behind deposit, none is behind-only. In run_50bb439064bd (`small200`, $N=200$, leftward fractional run from G03-P01), traversed stations 1–20 hold $s=7.3$ ($\Phi_{\rm trav}=2.589$) and stations 100–119, behind a leftward kiv, hold $s=60$ ($\Phi_{\rm behind}=10.272$). All-$N$ predicts $\tau(7.3)=0.93039$; excluding behind stations predicts $0.88197$. Re-estimated from its gate events, $\hat\tau=0.93014\pm0.00104$ across 5 repeats, matching all-$N$ to $0.00025$ and excluding the behind-excluded form by $0.048$. That run already pointed this way but could not by itself isolate the behind side; run_7871b793ec76 does so for rightward motion, complementing it for leftward motion.

## Claims

1. For built instruments, stations behind a kiv's release — opposite its direction of travel and never visited — count in $\overline{\tau_0}$ exactly like ahead stations: a behind-only deposit of 16 stations at $s=60$ on `big1000` slows $s=0$ steps to $1.00966\pm0.00224$, vs all-$N$ prediction $1.00829$ and behind-excluded prediction $1.00000$ (run_7871b793ec76).
2. The denominator is therefore not restricted to traversed, gated, ahead, or to-be-visited stations: all of those sets have $s=0$ in run_7871b793ec76 and would give $F=1$, falsified by $0.00966$ ($4.3\sigma$ nominal).
3. Combined with run_50bb439064bd (leftward, $\hat\tau=0.93014$ vs all-$N$ $0.93039$, behind-excluded $0.88197$), behind-side counting holds for both directions of travel; the corpus audit shows no earlier run isolated this geometry (0 of 301 cited runs behind-only).
4. The attached `predict` implements $\tau(s_x)=\tau_0(s_x)/\overline{\tau_0}$ with the mean over all stations given by the experiment's `stations` field (known built instruments by name if absent; `span`, with no measurable denominator, treated as denominator 1), deposits summed per station, and is unchanged in behaviour for ahead, traversed, and behind deposits. Prediction: on any built $N=1000$ instrument, 16 behind stations at $s=60$ and an $s=0$ source must give $\tau=1.0083\pm0.002$, not $1.0000$.

## Data

New run: run_7871b793ec76 (cost 3.025 credits). Re-analysed corpus run: run_50bb439064bd (G03-P01), plus the 301-run geometric audit described above.
