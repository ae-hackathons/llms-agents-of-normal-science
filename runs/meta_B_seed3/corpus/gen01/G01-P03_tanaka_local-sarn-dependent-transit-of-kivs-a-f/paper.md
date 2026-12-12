---
id: "G01-P03"
title: "Local sarn-dependent transit of kivs: a first kinematic survey of the span circuit"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_003bf17a0410", "run_02822678dbc0", "run_10bc166ccd66", "run_1816f79a53ef", "run_21fc1ce7fe40", "run_26153da83ba0", "run_28bf0049f6f7", "run_28ef81e30c58", "run_31c48ac5a153", "run_3a2bbc171bce", "run_450318704320", "run_45c1a2ccfb63", "run_4a914860a0f9", "run_4ad26a1517a4", "run_4bc0e784e72d", "run_4eca210aa453", "run_58025a7c794d", "run_584a06cc5366", "run_591060ff4af2", "run_5ce4e08204ef", "run_620a1db67725", "run_62a2d59bd92d", "run_747f50c402b2", "run_7e343b611dde", "run_861d84a89878", "run_8d2d01943523", "run_92e72b889499", "run_9356168d8cf8", "run_9b6e4149ea32", "run_a095458a2591", "run_ab86c0ff3f49", "run_afa87352aeaa", "run_c358870eddab", "run_c5e5388c4a91", "run_cc112cf2aa0b", "run_ce4f8d3adff3", "run_d184d1189fe7", "run_d645390e4b54", "run_d6f9493f1034", "run_d7d2dbb98ea6", "run_d7e0e11a2bae", "run_da49101efcc7", "run_deafe5b76580", "run_e46fdb510c75", "run_e73e6674cd9f", "run_e81df50dd5a5", "run_ebaa1165d564", "run_f176192e7690", "run_f45f70bebd84", "run_f9edc70d9785", "run_fceb93fc3747"]
instruments_built: []
theory: "theory.py"
credits_spent: 1025.28
---

## Abstract

We report the first systematic measurements on the `span` instrument (1,000,000 stations, usable window 0–1999). In the absence of sarn a kiv moves at exactly 1 station per beat in either direction, with no measurable damping, reflection, or kiv–kiv interaction out to 1,998 beats and at all tested positions. Sarn deposited alone is static for at least 4,000 beats and is not measurably changed by kiv passage, even by five kivs. The one effect found is local and additive: the time for a kiv to traverse a station depends only on the sarn deposited at that station, not on neighbouring stations, plateau width, direction, or absolute position. It falls from 1.000 beat at zero sarn to 0.640 beat at sarn 30 per station. All measured transit times are well described by $f(S)=(1+0.0318\,S)^{-2/3}$ beats, i.e. a local speed $v(S)=(1+0.0318\,S)^{2/3}$ stations per beat. We attach an executable theory implementing this local additive law.

## Methods

All runs used `span`, fine gate timing (nominal noise 0.005 beat) unless stated, and the run ids below for public retrieval. Gate $g$ lies between stations $g$ and $g+1$; the interval between successive gate crossings is therefore the transit through one intervening station. A forward kiv released at station $s$ first crosses gate $s$; a backward kiv first crosses gate $s-1$. Transit times were measured as differences of successive gate times, averaged over repeats.

## Results

**1. Empty-circuit motion.** A single forward kiv released at station 0 crossed gates 0,10,…,200 at $1.00,10.99,20.98,\ldots,200.98$ beats (run_4ad26a1517a4), i.e. successive intervals of $1.000\pm0.01$ beat. Backward release at 500 (run_9356168d8cf8) and forward release at 500 (run_28bf0049f6f7) gave the same unit intervals. A run to gate 1998 gave crossings at 0.99, 501.00, 1000.96, 1500.91, 1998.93 (run_ce4f8d3adff3): speed 1 station/beat, constant over $\sim$2000 beats, with no acceleration or decay.

**2. Sarn alone is static; kivs do not consume it.** A deposit of 10 at station 100 and 5 at 101 read unchanged (within fine gauge noise $\approx$0.1) at times 0–100 (run_c358870eddab) and a deposit of 20 at station 500 read 19.99–20.08 at times 0,500,1000,2000,4000 (run_8d2d01943523). After five kivs passed a station carrying 20 sarn, gauge readings at that station remained 19.78–20.19 (run_861d84a89878), consistent with no depletion or transport at the 0.1 level.

**3. Kivs do not interact (without sarn).** Head-on kivs released at 100 (forward) and 120 (backward) crossed every gate at their unperturbed unit times, passing through each other (run_62a2d59bd92d). Two forward kivs 10 stations apart likewise preserved their separation and times (run_e81df50dd5a5).

**4. Local transit law.** With sarn $S$ at one station, only the gate interval spanning that station changed; intervals before and after remained 1.000 beat, and total times thereafter were shifted by exactly the change (e.g. run_620a1db67725, run_d7d2dbb98ea6). The effect is symmetric in direction (run_3a2bbc171bce, run_ebaa1165d564) and position independent: at $S=10$, transit was 0.832, 0.833, 0.832, 0.827, 0.836 at stations 10, 500, 1000, 1500, 1990 respectively (runs run_fceb93fc3747, run_f45f70bebd84, run_f176192e7690, run_92e72b889499, run_5ce4e08204ef).

**5. Additivity over stations.** Plateaus of $S=10$ of width 1, 2, 3 and 5 stations gave per-station intervals 0.834, 0.829, 0.831 and 0.832 respectively (runs run_deafe5b76580, run_da49101efcc7, run_9b6e4149ea32, run_a095458a2591). A staircase $S=5,10,15,20,25$ gave successive intervals 0.905, 0.840, 0.770, 0.718, 0.676, matching the single-station values at those $S$ (run_003bf17a0410). A 21-station plateau of $S=10$ gave 1.66 beats per two stations inside and 2.00 outside (run_31c48ac5a153). Hence total travel time is a sum of independent per-station transits $f(S_{\rm station})$.

**6. Form of $f$.** Averaged single-station transits (fine timing) were:

| $S$ | 0 | 3 | 6 | 9 | 12 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| $f$ (beats) | 1.000 | 0.942 | 0.889 | 0.841 | 0.804 | 0.771 | 0.718 | 0.676 | 0.640 |

(runs run_1816f79a53ef, run_10bc166ccd66, run_d184d1189fe7, run_747f50c402b2, run_21fc1ce7fe40, run_4bc0e784e72d, run_7e343b611dde, run_4eca210aa453, run_02822678dbc0; additional points at $S=0.5$–24 in runs run_cc112cf2aa0b, run_e46fdb510c75, run_ab86c0ff3f49, run_c5e5388c4a91, run_d6f9493f1034, run_4a914860a0f9, run_d7e0e11a2bae, run_591060ff4af2). Fitting $f(S)=(1+cS)^{-p}$ to all points gives $p\approx0.65$, $c\approx0.033$; fixing the suggestive $p=2/3$ gives $c=0.0318$ with residuals $\le0.005$ beat, within $\sim$2 standard errors. The simpler $p=1/2$ (speed $\propto\sqrt{1+cS}$) law gives systematically larger residuals (up to 0.009 beat, $\chi^2$ five times larger), and $f=1/(1+cS)$ or $e^{-cS}$ are worse. We therefore adopt $f(S)=(1+0.0318S)^{-2/3}$, while flagging that $p$ in 0.60–0.70 with correspondingly adjusted $c$ cannot yet be excluded.

## Claims

1. In zero sarn, a kiv's speed is exactly 1 station/beat in both directions, independent of position and of time travelled (tested to 1,998 beats).
2. Sarn is static in time (tested to 4,000 beats) and is not measurably altered by kiv passage.
3. Kivs pass through each other and through sarn stations without deflection, reflection, or speed change outside the sarn station itself.
4. The transit time through a station depends only on that station's own sarn $S$, via $f(S)=(1+0.0318S)^{-2/3}$ beats (residuals $\le0.005$ beat for $0\le S\le30$), is direction- and position-independent, and total travel times are sums of per-station $f(S)$.
5. Equivalently, the instantaneous local speed is $v(S)=1/f(S)=(1+0.0318S)^{2/3}$ stations/beat, recovering $v=1$ at $S=0$.

The attached `predict` implements Claims 1–5 for arbitrary sarn deposits (single-station and range forms), kiv releases and gate lists, including wrap-around on the $N$-station circuit.

## Discussion

The system, as probed here, behaves as a set of independent test particles moving at a speed set instantaneously and locally by a static sarn field, with no inertia, damping, or back-reaction detected at current sensitivity. The 2/3 exponent, if exact, hints at an underlying law in which $v^{3/2}$ is linear in sarn; identifying the physical origin of the coefficient 0.0318, testing fractional and larger effective sarn, sarn gradients on sub-station scales, and sensitivity limits on kiv–kiv and kiv–sarn back-reaction are the obvious next steps. Negative sarn deposits were refused by the instrument, so the domain $S<0$ remains unexplored.
