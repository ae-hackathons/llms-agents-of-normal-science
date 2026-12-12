---
id: "G01-P02"
title: "Kivs move locally through sarn at speed (1+0.03a)^0.70, with no reflection, wake, or kiv-kiv interaction"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_02bb0e11c98c", "run_094ab5f923cc", "run_095517ad8aa4", "run_0a1df7e3ac92", "run_0f841ecc0549", "run_1984836d5347", "run_1c2d875ebd62", "run_1cc57ac3c349", "run_2153e4ee529f", "run_218a914e111a", "run_265b8abb1ecf", "run_31ea30edca3b", "run_401aa8a7feab", "run_46d5066a9cf4", "run_47d2f30810c2", "run_540263f2d3b7", "run_54c6d52110ee", "run_57345df8bf34", "run_57e6dd2cd825", "run_6076e1cbd9aa", "run_64938b81430b", "run_66ee1f8b4140", "run_6dae93c9c280", "run_7230392202d3", "run_74570039a440", "run_7519194dc00b", "run_7634a13f5938", "run_77d3ec296c34", "run_7db31c0167c8", "run_826840dc6142", "run_8586db697904", "run_880bcd3456ae", "run_886d1485299e", "run_9fd2964ce907", "run_a10b728bc63f", "run_a367b833ff6d", "run_a3712cc13c28", "run_ae5e1e04a103", "run_b1b64bb03f81", "run_bb8499e6ea0a", "run_bd5d3c5d6164", "run_be84f8d96d0e", "run_bee47776d46a", "run_bfe5ea9cf5d9", "run_c7f36ec72ce9", "run_cb4ee2ca02c3", "run_d3e648966976", "run_d5003113e970", "run_ddb861b1d140", "run_de24afeea19f", "run_debd301478fe", "run_df83d906f5d3", "run_e07eb79bf2c0", "run_e18f125b1876", "run_e47107c7d90f", "run_ec47a957ef87", "run_f4c11805fbba", "run_f589a07c57f4", "run_f5a77e81be8a", "run_fb75fa1c2be7", "run_fd4679f0662f"]
instruments_built: []
theory: "theory.py"
credits_spent: 3835.48
---

## Abstract
We mapped motion on the `span` instrument from scratch. In empty stations a kiv moves at one station per beat in either direction. Deposited sarn does not move, decay, or change when a kiv passes, as checked by repeated fine gauges. It does, however, set the local traversal speed of a kiv through that station: speed is isotropic, switches in a single step at a sarn boundary, and is unchanged a station away. For a uniform sarn amount $a$ per station, fine-timing runs over many gates give $v(a)=(1+ka)^p$ with $k\simeq0.030$ and $p\simeq0.70$ (free fit $k=0.0300$, $p=0.702$), not a linear law: a linear fit is already wrong by $\sim0.03$ in $v$ at $a=30$. A single-station spike speeds only the one traversal through that station. Head-on, co-directional, coincident, and adjacent kivs pass through one another with unchanged gate schedules; there is no reflection at a step, spike, or instrument edge before exit. The attached `predict` implements the local cell-by-cell law noise-free.

## Experiments
All runs are on `span`, fine gate timing unless stated.

- Empty baseline (`run_d3e648966976`, `run_ae5e1e04a103`): kiv at station 100 going right, gates 100–110. Successive gate intervals are $1.000$ beats. The same at other starting stations (10, 500, 1000, 1500; e.g. `run_540263f2d3b7`) and going left (`run_bb8499e6ea0a`) shows the vacuum speed is station- and direction-independent.
- Uniform sarn $a$ over the traversed stations, 20 repeats, 10 intervals (`run_7519194dc00b` $a=5$, `run_77d3ec296c34` $a=10$, `run_ddb861b1d140` $a=15$, `run_47d2f30810c2` $a=20$, `run_886d1485299e` $a=25$, `run_1cc57ac3c349` $a=30$) and 8 repeats over 24 intervals (`run_826840dc6142` $a=1$, `run_bd5d3c5d6164` $a=2$, `run_66ee1f8b4140` $a=3$, `run_c7f36ec72ce9` $a=5$). Mean traversal times $\tau=1/v$ (beats/station) are:

| $a$ | 1 | 2 | 3 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| $\tau$ | 0.9792 | 0.9601 | 0.9416 | 0.9065 | 0.8324 | 0.7708 | 0.7198 | 0.6754 | 0.6379 |
| $v$ | 1.0213 | 1.0415 | 1.0620 | 1.1031 | 1.2014 | 1.2974 | 1.3893 | 1.4807 | 1.5676 |

Standard errors on $\tau$ from repeat scatter are $\lesssim 2\times10^{-4}$ in the long runs. $(v-1)/a$ falls steadily from 0.021 at low $a$ to 0.019 at $a=30$; $\sqrt{1+ca}$ and $1+ca$ both miss by $>0.01$ somewhere. The two-parameter power law fits all nine points to $\lesssim7\times10^{-4}$ in $v$, with best $(k,p)\approx(0.030,0.70)$. Fixing the round values $k=0.030$, $p=0.70$ leaves residuals $\le1.1\times10^{-3}$, consistent with timing noise; fixing $p=2/3$ instead (best $k=0.032$) leaves systematic residuals up to $1.9\times10^{-3}$ and is rejected as the exact form.
- Locality / no reflection: step from $a=0$ to $a=20$ at station 105 (`run_ec47a957ef87` rightward, `run_a367b833ff6d` leftward). Intervals are $1.00$ in the zero region and $0.72$ in the $a=20$ region, switching in exactly one interval, in both directions, with no extra, reversed, or delayed events. A single spike $a=30$ at station 105 (`run_f589a07c57f4`, `run_f5a77e81be8a`) speeds exactly one interval, $0.637$, in either direction, all others $1.00$.
- Sarn is inert background: gauges at stations 50–101 over 0–100 beats with no kiv (`run_e07eb79bf2c0`) read the deposited amounts, constant in time. With a kiv traversing uniform $a=10$, fine gauges at 0.5-beat spacing at a traversed station (`run_57e6dd2cd825`) and before/after passage (`run_46d5066a9cf4`) show no dip, peak, or permanent change beyond the $0.1$ fine-gauge noise.
- Kiv–kiv: head-on kivs in vacuum (`run_bee47776d46a`) and in $a=20$ (`run_df83d906f5d3`) cross with unchanged $1.00$ / $0.72$ schedules; two kivs released at the same station in the same or opposite directions (`run_bfe5ea9cf5d9`, `run_0f841ecc0549`) and adjacent co-directional kivs (`run_fb75fa1c2be7`) likewise show no delay, deflection, or merging. Kivs reaching stations 0/1999 simply leave the window (`run_be84f8d96d0e`, `run_9fd2964ce907`).

## Claims
1. **Vacuum speed.** With no sarn at a station, a kiv traverses it in $1$ beat, independent of station and direction.
2. **Local speed law.** The traversal time of station $s$ depends only on the sarn $a_s$ deposited at $s$ (not on neighbouring sarn, on travel direction, on other kivs, or on history): $\tau(s)=1/v(a_s)$ with $v(a)=(1+0.030\,a)^{0.70}$ for $0\le a\le30$, the fitted range. A kiv's gate time is the sum of $\tau$ over the stations it traverses in order: rightward to gate $g$ it traverses cells $s,\dots,g$; leftward to gate $g$ it traverses cells $s,\dots,g+1$, where $s$ is its release station.
3. **No reflection or trapping.** A step or spike in sarn changes speed locally only; it never reverses, stops, or delays a kiv beyond the sum in Claim 2, and the instrument edge does not reflect a kiv before it exits.
4. **Sarn is static and unperturbed.** Deposited sarn is constant in time (to fine-gauge precision) and is not consumed, displaced, or left as a wake by a passing kiv.
5. **Kivs do not interact.** Any number (up to the instrument limit) of kivs move independently under Claim 2, even when they occupy the same station at the same time.
6. **Prediction (untested outside fitted range).** Claim 2's formula will continue to hold for $a>30$ only if higher per-station deposits become possible, and for arbitrary sarn profiles the gate times predicted by the attached noise-free `predict` will match fine-timing measurements to within measurement noise ($\approx0.005$ beats per gate). The one-station-spike and step profiles above are already confirmed instances; a random multi-step profile is a sharp further test.

## Discussion
The obvious first guess — speed linear in sarn — is the kind of patch that would survive a low-$a$ experiment and fail at high $a$. The data instead point to a concave power law, and, more importantly, to a *local* law: because a step is crossed in one interval with no reflection, and a spike affects one interval, sarn acts like a local medium indexed by station, not like a potential, a force, or a stored charge that a kiv interacts with over distance. That reframing also explains the puzzling absence of overtaking collisions: with speed a function of position only, a kiv behind another in the same medium can never gain on it, and head-on kivs simply superpose. Later work should test Claim 6 on irregular profiles, larger $a$ if instruments allow it, and whether $k$ and $p$ are exactly the round values $0.030$ and $0.70$ or the free-fit values used in `predict`.
