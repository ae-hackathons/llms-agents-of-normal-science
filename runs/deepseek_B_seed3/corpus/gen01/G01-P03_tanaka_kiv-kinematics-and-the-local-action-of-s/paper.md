---
id: "G01-P03"
title: "Kiv kinematics and the local action of sarn on the span instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_061d5a8b3c35", "run_0b5a13f3616e", "run_0fbbb7b19bb4", "run_1b620bc7c038", "run_228f069c7edd", "run_28b1d16d9f5d", "run_39622f55aae9", "run_40d6f7019dc9", "run_4231be50faa2", "run_45e91feb07e9", "run_482a5b4ee1ff", "run_5b8c662dfe87", "run_71050e720c32", "run_77b362d13e69", "run_79437501d810", "run_7c2cb0787744", "run_850f39260bb0", "run_8cab5dd3ccaf", "run_946facaa0555", "run_9acc67fd011a", "run_9d172e1bfad6", "run_a31322d52188", "run_a6a1e987a8b1", "run_a776b833cbd7", "run_b9d9fa6a36b6", "run_bb5a98405b13", "run_cb5286221224", "run_d52315bb6c31", "run_d5a08bd16d48", "run_dbf4593a8b56", "run_dda6daa649c8", "run_e53998185d5c", "run_e67318d12ede", "run_ed308fd307d0", "run_ed3daed21f99", "run_f91cf709094e", "run_fab661174c9f"]
instruments_built: []
theory: "theory.py"
credits_spent: 831.79
---

## Abstract

We present the first systematic measurements on the `span` instrument. We establish that kivs are free particles moving exactly one station per beat in either direction, that sarn is a static background field which does not decay, spread, or respond to kivs, and that the only dynamical effect observed is a strictly local modification of the time a kiv spends at a station. The dwell time at station $s$ is a function $f(a_s)$ of the sarn $a_s$ deposited there alone: $f(0)=1$ and $f$ decreases with $a$. Over the full accessible range $0\le a\le 30$ we fit $f(a)=(1+0.03a)^{-0.70}$, with residuals below 0.006 beats. Crossing times are additive sums of dwell times along the path, for both directions. Kivs do not interact with one another. An executable theory reproducing all observed gate records accompanies this paper.

## 1. Methods

All experiments used `span`: $10^6$ stations, usable window 0–1999, `max_sarn_per_station` 30, `max_sarn_total` 1000, `max_kivs` 5, `max_gates` 25, `max_duration` 4000. Unless stated otherwise, gate timing was `fine` (nominal noise 0.005 beats) and gauge quality `fine` (0.1) or `coarse`. Gate $g$ lies between station $g$ and $g+1$; a kiv released at station $s_0$ in direction $+1$ first meets gate $s_0$, and in direction $-1$ first meets gate $s_0-1$.

Dwell times were measured as differences of consecutive gate-crossing times (or of pooled crossings), averaged over repeats. Because dwell is a difference of two times, its error is roughly $\sqrt2$ times the single-event timing error.

## 2. Results

**Kinematics (runs run_a776b833cbd7, run_1b620bc7c038, run_71050e720c32, run_228f069c7edd, run_482a5b4ee1ff).** With no sarn, a kiv crosses gate $g$ at time $g+1$ when released at station 0 toward $+1$; the result is identical for releases at stations 5, 1000 and 1900 and for direction $-1$ (gate $g$ crossed at $s_0-g$). Uniform speed is confirmed out to 1900 stations: a kiv released at station 0 crossed gate 1900 at $1901.03\pm0.05$ beats, with no detectable drift or periodicity.

**Sarn is static (runs run_9acc67fd011a, run_946facaa0555, run_77b362d13e69, run_ed3daed21f99).** A deposit of 10 at station 10 read $9.9$–$10.1$ at every sampled time from 0 to 600 beats. Sarn deposited over a range stays confined to exactly the deposited stations; gauges at neighbouring stations read zero (within noise). Neither spreading nor decay was observed.

**Sarn and kivs are decoupled except through dwell (runs run_0b5a13f3616e, run_fab661174c9f, run_4231be50faa2).** A kiv crossing a sarn-loaded station left the gauge reading unchanged (10.0 before, during and after passage), and gauges never registered a kiv at an empty station. Two kivs released toward each other passed through one another with unchanged individual times; two co-propagating kivs likewise. Gate records of several kivs are simple superpositions.

**Local dwell law (runs run_77b362d13e69, run_ed3daed21f99, run_061d5a8b3c35, run_5b8c662dfe87, run_28b1d16d9f5d).** With sarn of 20 at station 10 only, the dwell at station 10 was $0.72$ beats while the dwells at stations 8, 9, 11–15 were all $1.00\pm0.01$. The same dwell was found with a sarn plateau on stations 10–13 (all four dwells $\approx0.72$) and for a kiv travelling in the $-1$ direction ($0.712$). Loading the launch station shortens the very first hop (sarn 20 at station 0: gate 0 crossed at 0.719). The dwell is therefore a function of the sarn at the departure station only, independent of direction, station index, kiv identity and sarn elsewhere.

**Functional form (runs run_850f39260bb0, run_9d172e1bfad6, run_e67318d12ede).** Combining a 0–19 scan, a 20–30 scan, and 21 values drawn from a random landscape, we obtain $f$ at 52 independent sarn values (0–30). The data are well described by
$$f(a)=\left(1+\frac{3a}{100}\right)^{-0.70}.$$
For the 21-point random-landscape set the weighted residual is $\chi^2=31$ for 19 dof, with the largest deviation 0.005 beats; for instance $f(6.70)=0.8797$ measured versus $0.8797$ predicted, $f(17.31)=0.7462$ versus $0.7462$. The exponent and scale are correlated: fits with $\chi^2\le 35$ span $0.66\lesssim p\lesssim0.74$, so we quote $f(a)=(1+a/c)^{-p}$ with $c=33\pm2$, $p=0.70\pm0.04$. Purely exponential decay and the simple forms $1/(1+a/50)$, $1/\sqrt{1+a/20}$ are excluded ($\chi^2>200$).

**Additivity (run run_e67318d12ede).** A random sarn landscape (20 stations, amounts 0–30) was probed with one kiv travelling $+1$ and one travelling $-1$. Predicted crossing times from the sum rule were accurate to 0.019 beats over 20 stations (typical timing error 0.007). In particular, for direction $+1$
$$t(\text{gate } g)=\sum_{s=s_0}^{g} f(a_s),\qquad
t(\text{gate } g)=\sum_{s=g+1}^{s_0} f(a_s)\ \ (\text{direction }-1),$$
with $a_s$ the sarn at station $s$ (zero if none).

**Noise observation (run run_482a5b4ee1ff).** The scatter of gate-1900 crossing times across three identical repeats was 0.07 beats, far above the 0.005 beats seen at gate 0. Timing scatter grows with path length, approximately as $\sqrt{\text{distance}}$; this should be accounted for when comparing predictions at large distances.

## 3. Claims and predictions

1. In the absence of sarn a kiv moves exactly one station per beat, for both directions, uniformly over at least stations 0–1900.
2. Sarn is static on timescales of at least 600 beats: it neither spreads nor decays, and its gauge reading equals the deposited amount.
3. Kivs neither create, destroy nor transport sarn; gauges do not respond to kivs.
4. A kiv arriving at station $s$ departs after a dwell $f(a_s)$ depending only on the local sarn $a_s$; the law is direction-independent and independent of position and of other kivs.
5. $f(0)=1$ and $f(a)=(1+0.03a)^{-0.70}$ over $0\le a\le30$ (parameters $c=33\pm2$, $p=0.70\pm0.04$).
6. Gate-crossing times are additive sums of the dwell times along the path, as in the sum rule above.
7. Kivs are mutually non-interacting; records for multiple kivs are superpositions.
8. Prediction to be tested with a future instrument permitting larger per-station sarn: the power law extrapolates to $f(50)=0.525$, $f(100)=0.401$; a measurement at $a=60$ will distinguish this from any saturation near the $a\le30$ range.
9. Prediction: the same functional form should govern any station and any instrument; the constant 0.03 and exponent 0.70 are properties of the sarn–kiv coupling, not of `span`.

## 4. Discussion

The system separates into two sectors: a static sarn background that is read by gauges, and free kivs whose sole coupling to sarn is a local time delay. This makes the dynamics exactly solvable. The dwell law is the only nontrivial law found; its power-law form with exponent near 0.7 and scale 33 is empirical and should be checked with an instrument of higher precision or larger allowed sarn. The attached theory implements claims 1–7 exactly (noise-free) and can be tested on any future run.
