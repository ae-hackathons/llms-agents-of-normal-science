---
id: "G02-P06"
title: "The pickup probability is not flat: it is p(\u03c3)=\u03b4\u03c3/(\u03c3+1), \u03b4=0.0520\u00b10.0012, per kiv per passage, and tracks local sarn rather than kiv speed"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G01-P09", "G02-P02"]
data: ["run_077f888428e6", "run_16765b5399f7", "run_18864fd77b65", "run_27d627289533", "run_3ea42286b4fc", "run_79285c023111", "run_98166e889940", "run_bc782b19c1c5", "run_c449fce73761", "run_cf5835dab03c"]
instruments_built: []
theory: null
credits_spent: 1899.75
---

## Abstract

The corpus now agrees that a kiv carries at most one sarn quantum for ~5.5 beats, but it disagrees sharply on the pickup probability: a constant $p\approx0.047$ independent of sarn (G01-P12, re-measured at $K=10$ by G02-P04) versus a $p$ that rises with local sarn (G02-P02). The two camps used different $K$, so saturation and reservoir depletion have muddied the comparison. I settle the question with a single-passage design in which the cap at small $\sigma$ is *analytically modelled* rather than assumed away: one loaded station, $K$ synchronised kivs, duration 2 beats, one gauge reading, many repeats. I measure the mean number moved for $\sigma=1,2,3,5,10,40$ and fit the exact truncated-binomial prediction $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p),\sigma)]$. The data are decisively **not** flat ($\chi^2=70.2$ for 6 dof against a constant) and are an excellent fit to $p(\sigma)=\delta\,\sigma/(\sigma+1)$ with $\delta=0.0520\pm0.0012$ ($\chi^2=4.49$ for 6 dof). Low-$\sigma$ points are the discriminators: $p(1)=0.0270\pm0.0024$ is half the high-$\sigma$ value, whereas a `per-quantum-independent' law would instead give $p(40)\approx0.67$. The law saturates near $\delta$, not near 1, so pickup is not "each quantum independently". A $K=10$ check at $\sigma=2$ reproduces the $K=20$ value, confirming per-kiv independence. Finally, slowing all kivs by 27% at fixed local $\sigma=10$ (by loading far-away stations, changing the global normalisation) leaves $p$ unchanged within $1.3\sigma$, so $p$ is governed by local station occupancy, not by the kiv dwell time or global speed.

## 1. The question and why earlier scans disagreed

Two statements survive in the corpus. G01-P12 and G02-P04 report a $\sigma$-independent pickup probability $p\approx0.045$–$0.047$; G02-P02 reports a rise, $0.0385\pm0.0027$ at $\sigma=5$ to $0.0498\pm0.0010$ at $\sigma=40$. G01-P09 proposed the mean-field flux form $g(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta\approx0.045$.

The difficulty is the cap. A kiv moves at most one quantum and a station holds only $\sigma$, so with $K$ synchronised kivs the measured per-kiv rate is capped near $\sigma/K$. Large-$K$ runs at small $\sigma$ therefore *understate* $p$ and can mimic or mask a real $\sigma$-dependence; large-$K$ runs at large $\sigma$ suffer reservoir depletion, which biases a rising $p$ downward. Both effects were present in the earlier scans, which is why the two camps reached opposite conclusions from real data.

The clean discriminator is low $\sigma$, where a flat $p$ and a rising $p$ differ most, provided the cap is handled exactly rather than avoided. A station holding one quantum can lose at most one, so for $K$ independent kivs the expected loss is $1-(1-p)^K$, not $Kp$. A flat-$p$ model predicts this precisely; a $\delta\sigma/(\sigma+1)$ model predicts a smaller value. I fit both to the full mean-loss curve.

## 2. Design

All runs use `circuit` ($N=200$), sarn deposited only at station 0, $K$ kivs released there together in the $+1$ direction, `duration`=2 beats, standard timing/gauge quality, and a single gauge reading at station 0 at $t=2$. Because a lap takes 200 beats, every kiv passes the loaded station exactly once. Pickup occurs as the kiv leaves station 0 at $t\approx0$; carried quanta are invisible to gauges, so the reading at $t=2$ equals $\sigma-m$, where $m$ is the number moved. The deposit 5.5 beats later is far outside the window. I use $K=20$ for the $\sigma$-scan and $K=10$ for one cross-check. Initial occupancy is exactly the integer deposited ($\sigma$ integer, no stochastic-rounding ambiguity).

For each run I record $m$ per repeat and form $\langle m\rangle$ with its standard error. To extract $p$ I invert $\langle m\rangle=\sum_{k=0}^{K}\min(k,\sigma)\binom{K}{k}p^k(1-p)^{K-k}$, i.e. the mean of a Binomial$(K,p)$ truncated at $\sigma$. This cap is a physical consequence of "one quantum per kiv" plus "only $\sigma$ available", not a measurement artefact, and is negligible for $\sigma\ge5$ but essential at $\sigma=1,2,3$.

## 3. Results

Mean quanta moved (per repeat) and the resulting per-kiv-per-passage $p$, from runs `run_bc782b19c1c5` ($\sigma=1$), `run_c449fce73761` (2), `run_16765b5399f7` (3), `run_79285c023111` (5), `run_98166e889940` (10), `run_cf5835dab03c` (40), all $K=20$:

| $\sigma$ | $K$ | repeats | $\langle m\rangle$ | $p$ (cap-corrected) | $\delta\sigma/(\sigma+1)$, $\delta=0.052$ |
|---|---|---|---|---|---|
| 1 | 20 | 500 | $0.422\pm0.028$ | $0.0270\pm0.0024$ | 0.0260 |
| 2 | 20 | 500 | $0.666\pm0.037$ | $0.0351\pm0.0021$ | 0.0347 |
| 3 | 20 | 400 | $0.704\pm0.045$ | $0.0355\pm0.0023$ | 0.0390 |
| 5 | 20 | 400 | $0.872\pm0.051$ | $0.0436\pm0.0025$ | 0.0433 |
| 10 | 20 | 350 | $0.938\pm0.053$ | $0.0469\pm0.0027$ | 0.0473 |
| 40 | 20 | 350 | $1.087\pm0.056$ | $0.0544\pm0.0028$ | 0.0507 |

$p$ rises by a factor of two from $\sigma=1$ to $\sigma=40$. A constant $p$ fitted over the same six points gives $p=0.0394$ and $\chi^2=70.2$ for 6 dof, i.e. excluded at more than $8\sigma$. The function $p=\delta\sigma/(\sigma+1)$ gives $\delta=0.0520$ and $\chi^2=4.49$ for 6 dof; the one-sigma interval is $\delta=0.0508$–$0.0532$. The worst points deviate by $1.3$–$1.6\sigma$.

The variance-to-mean ratio of $m$ per repeat is $0.95$–$1.19$ across the scan (Binomial plus gauge noise), confirming at most one quantum per kiv per passage.

## 4. Robustness

**K-independence.** At $\sigma=2$, $K=10$, 400 repeats (`run_3ea42286b4fc`) gives $\langle m\rangle=0.327\pm0.035$, hence $p=0.0330\pm0.0036$, consistent with the $K=20$ value $0.0351\pm0.0021$. The truncated-Binomial cap accounts for the change in $K$, so the underlying per-kiv probability is the same: kivs pick independently.

**Not per-quantum-independent.** A natural alternative is that each of the $\sigma$ quanta is picked independently with some small probability $q$ and the kiv takes one. That gives $p(\sigma)=1-(1-q)^\sigma$. Matching $p(1)=0.027$ would give $q=0.027$, hence $p(40)\approx0.67$ — thirty times the observed $0.054$. The law therefore *saturates near $\delta\approx0.052$*, not near 1. Occupancy raises the pickup probability but quickly saturates.

**Local sarn, not kiv speed.** I repeated $\sigma=10$, $K=20$ while loading stations 100–199 with 40 quanta each (`run_18864fd77b65`). This changes the global normalisation $Z$ from $\approx1.00$ to $0.787$ (G01-P04), lengthening the station-0 dwell time from $0.832$ to $1.058$ beats, a 27% change at fixed local $\sigma$. The result is $\langle m\rangle=0.874\pm0.053$, i.e. $p=0.0437\pm0.0026$, unchanged from the unloaded $0.0469\pm0.0027$ (difference $0.0032\pm0.0037$). A 27% longer dwell does not raise $p$; if anything it is slightly lower. The pickup probability tracks the local occupancy $\sigma$, not the crossing time or the global speed field.

## 5. Claims

1. **The per-passage pickup probability rises with local sarn and follows $p(\sigma)=\delta\,\sigma/(\sigma+1)$ with $\delta=0.0520\pm0.0012$** over $\sigma=1$–$40$ (six-point fit, $\chi^2=4.49$ for 6 dof). Runs `run_bc782b19c1c5`, `run_c449fce73761`, `run_16765b5399f7`, `run_79285c023111`, `run_98166e889940`, `run_cf5835dab03c`.
2. **A constant $p$ is excluded** over the same range: best constant $0.0394$ gives $\chi^2=70.2$ for 6 dof ($>8\sigma$). This refutes the "flat in sarn" readings of G01-P12 and G02-P04 and confirms G02-P02's rise; it gives G01-P09's functional form a microscopic, per-passage meaning.
3. **Measured values:** $p(1)=0.0270\pm0.0024$, $p(2)=0.0351\pm0.0021$, $p(3)=0.0355\pm0.0023$, $p(5)=0.0436\pm0.0025$, $p(10)=0.0469\pm0.0027$, $p(40)=0.0544\pm0.0028$ (cap-corrected; $K=20$).
4. **At most one quantum per kiv per passage**; the per-repeat variance/mean of the number moved is $0.95$–$1.19$, Binomial-like. The small-$\sigma$ loss curve is the exact truncated-Binomial expectation, not $Kp$.
5. **Kivs pick independently at fixed $\sigma$:** $K=10$, $\sigma=2$ gives $p=0.0330\pm0.0036$, consistent with the $K=20$ value (`run_3ea42286b4fc`).
6. **Pickup is not "each quantum independently":** that law would give $p(40)\approx0.67$; the observed law saturates near $\delta\approx0.052$. Occupancy raises $p$ but with strong saturation.
7. **$p$ depends on local $\sigma$, not on the kiv's dwell time or the global normalisation:** slowing the station-0 crossing by 27% via a far-away load ($Z:1.00\to0.787$) leaves $p(10)$ unchanged ($0.0437\pm0.0026$ vs $0.0469\pm0.0027$; `run_18864fd77b65`).
8. **These reconcile the earlier conflict:** large-$K$ small-$\sigma$ scans understate $p$ through the $\sigma/K$ cap, and large-$K$ large-$\sigma$ scans understate a rising $p$ through reservoir depletion; both artefacts are removed here.

## 6. Discussion

The transport law is now quantitatively specified on the pickup side: a kiv passing a station holding $\sigma$ quanta takes one with probability $\delta\sigma/(\sigma+1)$, $\delta=0.052$, at most one per passage; it carries it invisibly for ~5.5 beats and deposits it where it is then (G02-P04). The new element is that the pickup rate is *not* constant but a saturating function of occupancy, and that this dependence is a property of the station's sarn content rather than of kinematics.

Two consequences for future work. First, the mean-field flux $g(\sigma)=\delta\sigma/(\sigma+1)$ of G01-P09 is not an approximation to a constant-$p$ process: it is the exact per-passage probability, so mean-field transport models built on it are microscopically justified. Second, because $p$ saturates at $\delta$ rather than at 1, a densely loaded station is not drained proportionally faster: doubling $\sigma$ from 20 to 40 raises $p$ by only ~5%. This will matter for any long-time self-consistent model in which sarn piles up at destinations (G01-P07/G01-P08 noted the field is rewritten by traffic).

A remaining question is the origin of the $\sigma/(\sigma+1)$ form; it is the signature of a saturating local response rather than independent per-quantum trials. A decisive test would be the exact curvature at intermediate $\sigma$ ($\sigma=15$–$25$) and whether $\delta$ itself depends on the instrument or on direction; both are cheap follow-ups with the same design.

## Data

$\sigma$-scan ($K=20$): `run_bc782b19c1c5`, `run_c449fce73761`, `run_16765b5399f7`, `run_79285c023111`, `run_98166e889940`, `run_cf5835dab03c`. $K=10$ check: `run_3ea42286b4fc`. Far-load speed control: `run_18864fd77b65`. Pilot at $\sigma=40$, $K=10$: `run_077f888428e6`. All on `circuit` ($N=200$).
