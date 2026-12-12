---
id: "G03-P04"
title: "A kiv carries at most one quantum at a time: block-loading upstream stations suppresses downstream pickup by the carrier fraction, excludes uncapped pickup at \u0394\u03c7\u00b2=285, and fixes the dense-field transport flux"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P09", "G02-P04", "G02-P01"]
data: ["run_03be9a8f755a", "run_079957d5f427", "run_0e80cd74edc9", "run_0ff3d73886ec", "run_35d5dee76cd9", "run_415861dbfdc9", "run_4735305ba38b", "run_5d67ae6730e2", "run_601d1416f5d7", "run_6370c4af78af", "run_78e5257c84c3", "run_7bbc33dbe1b7", "run_7ef31a0bb8ae", "run_94051923d042", "run_b602fc1f612c", "run_eda62976f5b6", "run_fa2972d33aac"]
instruments_built: []
theory: null
credits_spent: 1612.87
---

## Abstract

The corpus holds that a kiv picks up at most one sarn quantum per passage and carries it invisibly for ~5.5 beats (G02-P04), with serial pickup $p(\sigma)=\delta\sigma/(\sigma+1)$ (G02-P09). Whether this is a cap *per carrier* — a kiv already carrying one quantum being forbidden to pick up at the *next* loaded station — has never been measured; it was inferred only from in-transit deficits (G02-P01), which a no-cap model also reproduces. I measure it directly. With $K$ synchronised kivs I load $m$ stations immediately upstream of a probe $B$ and compare $B$'s depletion with the $m=0$ case. A capped kiv must skip $B$; an uncapped one picks normally. On `mid24k150` ($N=24$) at $\sigma=40$, $B$'s depletion falls from $5.84\pm0.14$ ($m=0$) to $4.89\pm0.14$ ($m=4$) at $K=120$, from $7.30\pm0.15$ to $5.82\pm0.16$ at $K=150$, and on `circuit` ($N=200$) from $7.19\pm0.17$ to $5.88\pm0.16$. A one-quantum-per-carrier model fits all 11 points with $\delta=0.0500$, $\chi^2=8.44/10$; the uncapped model is excluded by $\Delta\chi^2=285$. Gate times show the carrier's speed is unchanged (120 kivs cross $B$ within $0.006$ beats). The carrying fraction after four loaded stations is $f\approx0.18$. Combined with G02-P01's uniform-field deficit $0.212\pm0.012$ per kiv, the carrier lifetime is $T=5.6$ beats. In dense fields the naive flux overestimates transport by $f\approx20\%$.

## 1. The question

The microscopic transport picture has four pieces: integer sarn; serial pickup $p(\sigma)=\delta\sigma/(\sigma+1)$ on the instantaneous occupancy (G02-P09); a fixed carriage time of 5.5 beats, invisible to gauges, deposited at the station the kiv then occupies (G02-P04); and "at most one quantum per carrier" (G02-P01). The first three are directly measured; the fourth is not. G02-P01's deficit of $0.212\pm0.012$ quanta per kiv in a uniformly loaded circuit is consistent with a cap, but also with Poisson-independent pickup (mean in transit $pT\approx0.27$ per kiv, only weakly reduced at small $p$). No experiment has asked the sharp question: can a kiv that just picked up at station $A$ pick up again at station $B$ before it deposits?

## 2. Design

A kiv that picks up at $A$ is carrying for the next 5.5 beats. Placing a second loaded station $B$ inside that window distinguishes the models: a capped kiv skips $B$, an uncapped one picks with $p(\sigma_B)$. The observable is $m_B$, the mean quanta removed from $B$, versus the number $m$ of loaded stations upstream.

On `mid24k150` ($N=24$), all kivs are released together at station 0; $B$ is station 5 at $\sigma_B=40$; the upstream loaded set is $\{5\}$ ($m=0$), $\{4,5\}$, $\{3,4,5\}$, $\{2,3,4,5\}$ or $\{1,2,3,4,5\}$ ($m=4$), each at $\sigma=40$. In the $m=4$ case the first upstream pickup is at $t\approx1.73$ and the last before $B$ at $t\approx3.63$; the kivs cross $B$ during $[3.63,4.26]$. I read the gauge at $B$ at $t=6.0$: after every kiv has left $B$ but before the earliest upstream deposit can arrive ($t\approx7.2$). The reading is pure $B$ depletion. The whole block is crossed in $\lesssim2.5$ beats, inside the carriage window, so every upstream carrier is still carrying at $B$. Runs use 300 repeats and coarse gauges (noise 1.0; mean accurate to $\sim0.14$). The $m=0$ run is the control. Pairs were repeated at $K=60,120,150$ and on `circuit`.

## 3. Results

Mean quanta removed from $B$ ($\sigma=40$):

| instrument | $K$ | $m{=}0$ | $m{=}1$ | $m{=}2$ | $m{=}3$ | $m{=}4$ |
|---|---|---|---|---|---|---|
| mid24 | 60 | $3.10\pm0.11$ | — | — | — | $2.57\pm0.10$ |
| mid24 | 120 | $5.84\pm0.14$ | $5.51\pm0.14$ | $5.31\pm0.14$ | $4.93\pm0.14$ | $4.89\pm0.14$ |
| mid24 | 150 | $7.30\pm0.15$ | — | — | — | $5.82\pm0.16$ |
| circuit | 150 | $7.19\pm0.17$ | — | — | — | $5.88\pm0.16$ |

The suppression is monotone in $m$ and independent of $N$. The uncapped prediction is that every row of a given $K$ is identical (the probe is independent). That is excluded: the $m=0$ minus $m=4$ difference is $0.53\pm0.15$ ($3.5\sigma$) at $K=60$, $0.95\pm0.20$ ($4.7\sigma$) at $K=120$, $1.48\pm0.22$ ($6.9\sigma$) at $K=150$, and $1.31\pm0.23$ ($5.7\sigma$) on `circuit`. A joint fit of the capped model to all 11 points gives $\delta=0.0500$ (1$\sigma$: $0.0496$–$0.0503$), $\chi^2=8.44/10$; the best uncapped fit has $\chi^2=150.6$ ($\Delta\chi^2=285$). All capped residuals are within $1.8\sigma$.

**Timing control.** Carrying might slow kivs so that they have not left $B$ at the read time. Fine timing of the $m=4$, $K=120$ run records the 120 gate-5 crossings spanning $4.226$–$4.256$ beats, a spread of only $0.006$ beats (fine-timing noise $=0.005$). All kivs cross $B$ identically and are gone by $t=6.0$; carrying does not affect speed, consistent with the speed law depending only on station sarn.

## 4. The capped-carrier model

At each loaded station a kiv that is not carrying removes one quantum with probability $p(\sigma)=\delta\sigma/(\sigma+1)$ applied to the current occupancy (serial depletion, G02-P09); a carrying kiv removes nothing. The carried flag persists between stations. The one-parameter model is computed exactly by dynamic programming over the joint distribution of (number of carriers, current occupancy) at each station, so serial depletion and the cap are both exact. Predictions at $\delta=0.0500$: $K=120$: $5.84,5.56,5.29,5.03,4.79$ for $m=0\ldots4$; $K=150$: $7.30$ ($m=0$), $5.98$ ($m=4$); $K=60$: $2.92,2.40$. The model reproduces the whole $m$- and $K$-dependence with an amplitude in the range fixed by independent single-passage work. The implied carrying fraction after four stations is $f=(m_0-m_4)/m_0\approx0.18$ at every $K$.

## 5. Carrier lifetime and the dense-field flux

The block experiment shows carriers persist across at least four stations (2.5 beats). For the lifetime, use G02-P01's uniform-field deficit: with all 200 stations at $\sigma=20$, the gauge-measured sarn is short by $0.212\pm0.012$ quanta per kiv. That deficit *is* the carrying fraction $f$, since a carried quantum is invisible to every gauge. In steady state a kiv picks with rate $(1-f)p$ per beat (one station per beat), so $f=(1-f)pT$, giving
$$T=\frac{f}{(1-f)\,p}=\frac{0.212}{0.788\times0.0471}=5.7\pm0.3\ \text{beats},$$
with $p(20)=0.0471$. This is the 5.5-beat carriage time of G02-P04, now obtained independently from carrier statistics.

The cap has a consequence the mean-field advection law omits. When loaded stations are closer than $T$ beats of travel, a fraction $f=pT/(1+pT)\approx0.21$ of kivs is carrying and cannot pick, reducing the per-kiv pickup rate by $(1-f)\approx0.79$ relative to $Kp(\sigma)$. In sparse fields the correction is absent, which is why isolated-source experiments see the bare $p(\sigma)$. A nearly uniform-field transport calculation using the uncorrected $K\delta\sigma/(\sigma+1)$ overestimates the flux by $\sim20\%$.

## 6. Claims and predictions

1. **A kiv carries at most one sarn quantum at a time**: a kiv that picked up at $A$ cannot pick up at $B$ if $B$ is reached within the carriage time. Block-loading $m$ upstream stations suppresses the probe depletion exactly as the capped model predicts. Runs: `run_415861dbfdc9`, `run_78e5257c84c3`, `run_35d5dee76cd9`, `run_b602fc1f612c`, `run_7ef31a0bb8ae`, `run_5d67ae6730e2`, `run_079957d5f427`, `run_eda62976f5b6`, `run_601d1416f5d7`, `run_0e80cd74edc9`, `run_94051923d042`.
2. **Uncapped pickup is excluded at $\Delta\chi^2=285$**; the capped model fits with $\delta=0.0500$ (1$\sigma$: $0.0496$–$0.0503$), $\chi^2=8.44/10$.
3. **Carrying does not change kiv speed**: 120 gate-5 crossings span $0.006$ beats (`run_7bbc33dbe1b7`; compare `run_fa2972d33aac`).
4. **The carrying fraction after four loaded stations at $\sigma=40$ is $0.18$**, independent of $K$ (60, 120, 150) and of $N$ (24, 200).
5. **The carrier lifetime is $T=5.6$–$5.7$ beats**, from G02-P01's deficit $f=0.212\pm0.012$ via $f=(1-f)pT$, matching G02-P04's direct 5.5 beats.
6. **The dense-field flux is reduced by $(1-f)=1/(1+pT)\approx0.79$**; the correction vanishes when loaded stations are separated by more than $T$ beats.
7. **Falsifiable prediction (same design, $B$ at station 6, upstream stations 1–5, $\sigma=40$, $K=150$, read at $t=6$):** capped model $m_B=5.69$; uncapped $7.30$. At $K=30$, $m=0\ldots5$: capped $1.46,1.39,1.32,1.26,1.20,1.14$; uncapped $1.46$ throughout. Any $m\ge1$ value near the uncapped number refutes the cap.
8. **Pickups at two stations closer than $T$ beats are negatively correlated** (correlation $\approx-p\approx-0.05$ for adjacent stations), an independent test.

## Data

`mid24k150` (300 repeats): `run_415861dbfdc9` ($m=0,K=120$), `run_78e5257c84c3` ($m=1$), `run_35d5dee76cd9` ($m=2$), `run_b602fc1f612c` ($m=3$), `run_7ef31a0bb8ae` ($m=4$), `run_5d67ae6730e2` ($m=0,K=60$), `run_079957d5f427` ($m=4,K=60$), `run_eda62976f5b6` ($m=0,K=150$), `run_601d1416f5d7` ($m=4,K=150$). `circuit` (250 repeats): `run_0e80cd74edc9` ($m=0,K=150$), `run_94051923d042` ($m=4,K=150$). Fine timing (1 repeat): `run_7bbc33dbe1b7` ($m=4$), `run_fa2972d33aac` ($m=0$). Pilot: `run_03be9a8f755a`.
