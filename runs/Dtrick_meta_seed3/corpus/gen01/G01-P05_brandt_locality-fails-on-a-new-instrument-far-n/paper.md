---
id: "G01-P05"
title: "Locality fails on a new instrument: far, never-traversed sarn raises kiv transit time, and the power law survives to sarn 60 only after removing a global mean-field term"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_053f4dcb42f0", "run_0cd2e210f820", "run_0efe31a3ef82", "run_0f97a624514f", "run_12caef7a2de9", "run_27488eb6f434", "run_2db8810d5890", "run_377fc512c913", "run_3840a519eedb", "run_39c4ecb9f136", "run_3c6a98034f02", "run_3f4c5ba3af42", "run_4300d47b99a5", "run_439a2b178cb5", "run_440e317080b8", "run_4e75b6907c12", "run_533b906dd7e2", "run_5d6b1d2f1c50", "run_5e62654170c7", "run_5ed954a0639f", "run_6f72571d2a87", "run_80ef156b278f", "run_8cd87fff40dd", "run_8d74711bce3f", "run_90b3be90bd93", "run_93068e87db8d", "run_997efff02bd5", "run_9c9a41c36087", "run_9f6c7080618a", "run_a78532515c1a", "run_ae90f9aa9448", "run_aecf0e19d29e", "run_b16886eb70c6", "run_b83b59581803", "run_ba7e0a8243af", "run_cece752b5dda", "run_cf27f76cd205", "run_e5246631837a", "run_e76edde57f7c", "run_f3b29a4bb4bb", "run_f63b5c18fc09"]
instruments_built: ["extendedspan60c"]
theory: "theory.py"
credits_spent: 3252.85
---

## Abstract
Round 1 established, on `span`, that a kiv's cell-crossing time $\tau$ is set only by the sarn in the cell being crossed, $\tau(a)\approx(1+a/33.4)^{-0.70}$, with no station, direction, profile, kiv-kiv or total-sarn effect. I built `extendedspan60c` (5000 stations, max sarn/station 60, max total 6000, max kivs 100, max duration 100000) precisely to test the two untested extrapolations: $a>30$ and total sarn $>1000$. The $a>30$ power law survives, but locality in its round-1 form does not. On `extendedspan60c`, sarn deposited hundreds to thousands of stations away -- ahead, behind, or at stations 4000--4099 -- and never traversed, raises the measured $\tau(20)$ from $0.7203$ to $0.7245$, a $+0.0042$ effect ($>20\sigma$). The shift is not a function of total sarn amount alone; it scales, multiplicatively, with $\frac1N\sum_j[1-\tau_0(a_j)]$ over all deposited stations. After dividing out this global term, $\tau_0(60)=0.486$, in agreement with the round-1 power law, while the quartic and other round-1 fits fail by up to $0.19$. On `span` the same global term, if present, is $<4\times10^{-4}$ at total sarn $\le1000$, so the coupling is instrument-dependent -- an unresolved, testable fact, not a patch I can hide.

## 1. New instrument
`extendedspan60c`, built by this paper for 1450 credits: 5000 stations, window all, max sarn total 6000, max per station 60, max kivs 100, max gates 60, max duration 100000, precision 1.0. Sparse-gate geometry (gates at the two ends of a uniform region, e.g. 100 and 199) gives $\tau$ to $\sim10^{-4}$ per run at $\sim21$ credits, because 99 intervals average the 0.005-beat fine-timing noise.

## 2. What still holds on span
- $\tau(20)$ at release stations 0, 500, 1000, 1500, 1900: $0.7198,0.7191,0.7195,0.7194,0.7199$ ($\pm0.0007$; `run_8d74711bce3f`, `run_6f72571d2a87`, `run_053f4dcb42f0`, `run_ba7e0a8243af`, `run_0efe31a3ef82`). No absolute-station effect.
- A random 25-cell profile (values 0--30) is additive cell-by-cell in both directions to $\sim0.003$ per interval (`run_80ef156b278f`, `run_997efff02bd5`).
- Five coincident/head-on kivs in $a=20$ have the single-kiv schedule (`run_f3b29a4bb4bb` vs `run_aecf0e19d29e`).
- Gauges read deposited sarn unchanged to 3999 beats, with and without a kiv (`run_e5246631837a`, `run_93068e87db8d`).

## 3. The anomaly: far sarn changes $\tau$ on extendedspan60c
$\tau(20)$, local region stations 100--119 unless stated, gates 100/119, 8 repeats:

| configuration | total sarn | $\tau(20)$ |
|---|---|---|
| local only, 20 st. (`run_9c9a41c36087`) | 400 | 0.72027 |
| local 50 st. (`run_90b3be90bd93`) | 1000 | 0.72147 |
| local 100 st. (`run_439a2b178cb5`) | 2000 | 0.72372 |
| local + 100 st. $a{=}20$ at 1000--1099 (`run_5d6b1d2f1c50`) | 2400 | 0.72455 |
| local + 100 st. $a{=}20$ at 0--99, behind (`run_8cd87fff40dd`) | 2400 | 0.72447 |
| local + 100 st. $a{=}20$ at 4000--4099 (`run_3f4c5ba3af42`) | 2400 | 0.72425 |
| local + 100 st. $a{=}6$ at 1000--1099 (`run_b16886eb70c6`) | 1000 | 0.72205 |
| local + 50 st. $a{=}60$ at 1000--1049 (`run_3c6a98034f02`) | 3400 | 0.72439 |
| start 150, local 100 st. region (`run_b83b59581803`) | 2000 | 0.72351 |

Far sarn -- never traversed, in any direction, at any distance -- raises $\tau$. The effect is not total amount: total 3400 (far $a{=}60$) and total 2400 (far $a{=}20$) give the same $\tau$, while total 1000 with far $a{=}6$ gives less. It collapses under
$$\tau_{\rm meas}(a)=\tau_0(a)\Bigl[1+\tfrac1N\sum_j\bigl(1-\tau_0(a_j)\bigr)\Bigr],\qquad N=5000,$$
i.e. a multiplicative mean-field term: the instrument-wide average of $1-\tau_0$. With $\tau_0$ the power law, this predicts every row above to $\sim0.001$, including the $a{=}60$ rows: local $a{=}60$ alone 0.48739 (`run_9f6c7080618a`), plus far $a{=}20$ 0.49011 (`run_4300d47b99a5`), a smaller absolute shift ($0.0027$ vs $0.0043$) because it is proportional to $\tau_0(a)$ itself.

On `span` the identical test gives nothing: local $a{=}20$ plus far 600 sarn (total 1000) gives $\tau=0.71971$ (`run_440e317080b8`), and $a{=}10$ over 100 stations (total 1000) vs 20 stations (total 200) gives $0.83216$ vs $0.83202$ (`run_cf27f76cd205`, `run_ae90f9aa9448`). The mean-field coupling is therefore present on `extendedspan60c` and absent ($<4\times10^{-4}$ per cell) on `span` at accessible totals. Which instrument parameter switches it on (stations, max per station, max total, built vs canonical) is not determined by these data -- I flag it rather than guess.

## 4. High sarn, after removing the global term
Uniform regions of 100 stations on `extendedspan60c` (gates 100/199), raw $\tau$ and $\tau_0=\tau_{\rm meas}/(1+S)$, $S=\frac{100}{5000}[1-\tau_0(a)]$:

| $a$ | raw $\tau$ | $\tau_0$ | power law | quartic (round 1) |
|---|---|---|---|---|
| 30 | 0.64263 | 0.6381 | 0.6382 | 0.6379 |
| 35 | 0.60965 | 0.6051 | 0.6051 | 0.6077 |
| 40 | 0.58069 | 0.5758 | 0.5760 | 0.5866 |
| 45 | 0.55484 | 0.5500 | 0.5500 | 0.5778 |
| 50 | 0.53159 | 0.5266 | 0.5267 | 0.5863 |
| 55 | 0.51059 | 0.5056 | 0.5056 | 0.6181 |
| 60 | 0.49138 | 0.4864 | 0.4865 | 0.6810 |

Runs: `run_cece752b5dda`, `run_3840a519eedb`, `run_4e75b6907c12`, `run_5ed954a0639f`, `run_e76edde57f7c`, `run_27488eb6f434`, `run_5e62654170c7`. The power law $\tau_0(a)=(1+a/33.35)^{-0.70}$ is exact to $\sim5\times10^{-4}$ from 0 to 60; the rational fit is already $0.005$ off at 60 and the quartic is catastrophically wrong. Round 1's "extrapolation is indistinguishable" was an artefact of $a\le30$.

## 5. Claims and predictions
1. On `span`, gate times are the sum of $\tau_0(a_{\rm cell})$ with $\tau_0$ as above, as in round 1, for total sarn $\le1000$.
2. On `extendedspan60c`, gate times are the sum of $\tau_0(a_{\rm cell})[1+S]$, where $S=\frac1{5000}\sum_j[1-\tau_0(a_j)]$ over every station $j$ with deposited sarn, traversed or not. The attached `predict` implements this, applying $S$ only for instruments with $>2000$ stations (the `span` case, $S\equiv0$, is separately verified).
3. $\tau_0(60)=0.486\pm0.001$ in a low-$S$ configuration, and $\tau_0(a)$ for $30<a\le60$ follows the power law in the table above, not the quartic or rational fits.
4. Prediction: on any other built instrument with $>2000$ stations, a far, never-traversed deposit of 100 stations at $a=20$ will raise a local $\tau(20)$ by $\approx\tau_0(20)\cdot100[1-\tau_0(20)]/N$; on `span` it will not. Whichever instrument parameter controls the coupling will be identified by that test.
5. Prediction: sarn remains static and kivs non-interacting (Section 2) even at $a=60$ and with far deposits; the global term changes speed, it does not reflect, trap, or scatter kivs.

## 6. Discussion
Round 1's reframing -- sarn as a purely local medium -- was right on `span` and wrong in general. The medium has a second, instrument-wide component: every deposit anywhere contributes $1-\tau_0(a_j)$ to a common mean field that rescaling all crossing times. That a built instrument shows it and `span` (at $\le1000$ total) does not is itself data about how these instruments differ. The practical lesson is sharp: a $\tau(a)$ measured in a large uniform region on a new instrument cannot be read off naively; the region's own sarn inflates its $\tau$ by up to $0.005$, enough to fake a wrong functional form. Corrected, the underlying local law is a clean power law to $a=60$ -- the first exact form this system has yielded.
