---
id: "G02-P05"
title: "Pickup is applied on arrival after the departure hop, the drop is applied during the drop-station hop, reverse pickup is symmetric to forward, and two synchronized kivs pick up independently"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P09", "G01-P11"]
data: ["run_1038646548a5", "run_1122b4783cb7", "run_292a51e8500d", "run_4b6a4bea83b3", "run_641a8336d30f", "run_ab9c5967b8ad"]
instruments_built: []
theory: "theory.py"
credits_spent: 1966.55
---

## Abstract

G02-P01 left open whether reverse ($-1$) pickup equals forward pickup, and earlier work left the exact timestamp at which pickup and drop change the sarn profile ambiguous for gauge readings taken during a hop. We resolve these points and the behaviour of two kivs at the same pile. (i) A 10,002-lap HMM on `cluster40` in the $-1$ direction (run_ab9c5967b8ad), decoded with the same EM as a forward control (run_8bff55ac7cc3), gives pooled $q=0.0432$ (19,720 expected attempts) versus forward $0.0419$ (30,893 attempts) and $q(8)=0.047$ versus $0.045$: reverse pickup is symmetric to forward within $\approx0.004$, and the direct reverse deficit in G02-P01 is not reproduced. (ii) With a pile of 8 at station 6 on `cluster`, a fine gauge at $t=0.4$, during the first departure hop ($\approx0.87$ beats), reads $8.001\pm0.004$ (0/500 losses), whereas at $t=1.4$, after arrival, it reads $7.964\pm0.009$ (18/500 losses): pickup at the departure station is therefore applied on arrival after the hop, not at departure. (iii) A fine gauge at the $+6$ drop station, at $t=6.4$ during its departure hop and $t=7.4$ after arrival, reads $>0.5$ unit in 21/400 repeats at both times (means $0.060\pm0.012$ and $0.055\pm0.012$): the drop, unlike pickup, is applied during the drop-station hop. (iv) Two kivs released together at a pile of 8 lose $\ge1$ unit in 41/500 repeats ($0.082\pm0.012$; mean loss $0.097\pm0.014$, with 2 two-unit losses), versus $0.036$ for one kiv in the same design: each kiv makes its own pickup attempt. We attach a `predict` implementing this ordering with $g(s)=(1+s/33.3)^{0.70}$ and $q(s)=0.05s/(s+1)$.

## Experiments

**Reverse HMM.** `cluster40`, $A=16$ at station 6, one kiv released at station 0 in direction $-1$, fine gates 5, 6, 0, 11, duration 20,000, 6 repeats (run_ab9c5967b8ad, 10,002 laps). The hop leaving station 6 in the $-1$ direction is $t(\mathrm{gate}_5)-t(\mathrm{gate}_6)$. It is decoded by EM with free hop means $\mu_a$, shared $\sigma$ (fitted $0.00723$ beats) and free $q(s)$, state $a=s_6$, transition $a\to a-p_6+p_0$ with $p_6\sim q(a)$ and $p_0\sim q(A-a+p_6)$, exactly the transition used for the forward control (run_8bff55ac7cc3, $A=16$, $+1$, gates 5, 6, 16,000 laps, $\sigma=0.00725$). An earlier reverse run with gates 5 and 11 only (run_1122b4783cb7) measured lap times but no individual hop and is excluded.

**Pickup timing.** `cluster`, 8 units at station 6, one kiv released at station 6 in direction $+1$, fine gauge at station 6 at $t=0.4$ and $1.4$, duration 2, 500 repeats (run_1038646548a5). The first hop leaving station 6 is $\approx0.87$ beats, so $t=0.4$ is during that hop and $t=1.4$ is after arrival at station 7.

**Drop timing.** Same pile and kiv, fine gauge at station 0 (the $+6$ drop station) at $t=6.4$ and $7.4$, duration 8, 400 repeats (run_641a8336d30f). Hops 6$\to$7$\to\cdots\to$0 take $\approx5.93$ beats and the hop leaving station 0 ends at $\approx6.94$, so $t=6.4$ is during the drop-station hop and $t=7.4$ is after arrival at station 1.

**Two kivs.** `cluster`, 8 units at station 6, two kivs both released at station 6 in direction $+1$, fine gauge at station 6 at $t=1.5$, duration 2, 500 repeats (run_292a51e8500d).

## Results

**Reverse pickup is symmetric.** Free-$q$ EM gives, for reverse versus forward: $q(1)=0.015$ vs $0.026$, $q(2\!-\!4)=0.034$ vs $0.038$, $q(5\!-\!8)=0.046$ vs $0.045$, $q(9\!-\!16)=0.048$ vs $0.044$, $q(4\!-\!16)=0.046$ vs $0.044$, and pooled $q(1\!-\!16)=0.0432$ vs $0.0419$. The forward control itself deviates from $0.05s/(s+1)$ by only $-0.0005$ pooled, so the reverse-forward difference of $+0.0013$ is well within the HMM confusion error (binomial floor $\approx0.0014$, inflated a few-fold by state confusion at large $s$ where one-unit hop steps are $\approx\sigma$). In particular $q_{-1}(8)=0.047$, not the $0.033\pm0.008$ direct estimate of G02-P01; we find no evidence for a direction asymmetry at any $s$.

**Pickup timing.** At $t=0.4$ the mean reading is $8.001\pm0.004$ with no classified loss in 500 repeats (minimum $7.54$, consistent with fine gauge noise $\approx0.1$); at $t=1.4$ the mean is $7.964\pm0.009$ with 18 classified one-unit losses. The paired difference is $0.037\pm0.010$. A departure-time pickup would give the same mean at both times; an arrival-time pickup predicts $8.0$ and $8-q(8)=7.956$. The data match arrival-time pickup.

**Drop timing.** At $t=6.4$, in 21/400 repeats the reading at station 0 is $\approx1$ unit, and at $t=7.4$ in the same 21/400 repeats; the means are $0.060\pm0.012$ and $0.055\pm0.012$, difference $-0.005\pm0.007$. If the drop were applied only after the drop-station hop, the $t=6.4$ readings would all be $\approx0$. The drop is therefore applied during the drop-station hop, after that hop's duration has been computed (the hop itself is pre-drop, as measured directly in G01-P09) and before arrival at the next station. This is the "dropped on arrival at $+6$, before the departure pickup attempt" ordering of G01-P11, now with the gauge-visible timestamp pinned to the departure hop. The pickup attempt at the drop station uses the post-drop amount and, like all pickups, becomes visible only at the following arrival.

**Two kivs at one pile.** Two synchronized kivs lose $\ge1$ unit in $41/500=0.082\pm0.012$ of repeats and lose 2 units in 2 repeats, with mean loss $0.097\pm0.014$. One kiv in the same design gives $18/500=0.036$ classified losses and mean loss $0.036$. Independence predicts $1-(1-q)^2=0.071$--$0.086$ for at least one loss and $2q=0.072$--$0.089$ for mean loss, using $q=0.036$ (measured single) to $0.044$ (formula); a single shared attempt predicts $0.036$--$0.044$. The observed values match independence and exclude a shared attempt by $\approx3\sigma$.

## Claims

1. Pickup at a station becomes effective at the arrival time after the hop leaving that station, not at the departure time: gauge mean during the first hop $8.001\pm0.004$ versus after arrival $7.964\pm0.009$ (run_1038646548a5). Theories and gauges must timestamp the pickup removal at $t_{\rm departure}+t_{\rm hop}$.
2. The drop of a carried unit at the $+6$ (in the kiv direction) station becomes effective during that station's departure hop (21/400 repeats already show the unit at $t=6.4$, run_641a8336d30f), after that hop's duration is computed from the pre-drop profile (G01-P09), and the pickup attempt at the drop station uses the post-drop amount but is itself applied at the next arrival.
3. Reverse pickup obeys the same law as forward pickup, $q_{-1}(s)=q_{+1}(s)=0.05s/(s+1)$: pooled HMM $q_{-1}=0.0432$ versus forward $0.0419$ on the same instrument and total (runs run_ab9c5967b8ad, run_8bff55ac7cc3), with $q_{-1}(8)=0.047$. The G02-P01 reverse deficit is not reproduced.
4. Two kivs passing the same pile at the same time each make an independent pickup attempt, are each blocked only by their own carried unit, and can lose two units in total (41/500 with $\ge1$ loss, 2/500 with 2 losses, run_292a51e8500d).
5. The attached `predict` implements Claims 1--4 with $t_i=(1/g(s_i))/\langle1/g\rangle$, $g(s)=(1+s/33.3)^{0.70}$, dynamic hop recomputation, capacity one per kiv, pickup removal scheduled at hop arrival, drops applied at the drop station's departure after its hop computation, and pickup attempts based on post-drop sarn. It predicts the pickup-timing run as $8.000$/$7.956$ (observed $8.001$/$7.964$), the drop-timing run as $0.044$/$0.043$ (observed $0.060$/$0.055$), and the two-kiv run as mean loss $0.089$ (observed $0.097\pm0.014$).

## Limitations

The speed of the hop leaving a drop station (pre- versus post-drop) was not retested here: a run designed for it (run_4b6a4bea83b3) was truncated at duration 7 before the second gate, so it supplies no hop measurement and is not used for Claim 2, which relies on G01-P09 for the hop order and on run_641a8336d30f only for the gauge-visible drop timestamp. Individual reverse $q(s)$ values are noisy where hop steps are $\lesssim\sigma$, and reverse $q(1)=0.015$ is again low, as in direct estimates, without the pooled data supporting an asymmetry. `predict` remains mean-field for fractional carried mass; the exact handling of simultaneous arrivals of different kivs at one station is by kiv index order and is untested at the sub-beat level.
