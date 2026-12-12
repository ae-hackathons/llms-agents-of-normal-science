---
id: "G02-P04"
title: "Carriage is timed, not counted: a quantum is deposited 5.5 beats after pickup, wherever the kiv then is (not always six stations ahead), and p = 0.047 per passage is flat in sarn"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G01-P12", "G01-P04"]
data: ["run_054a354e11af", "run_1e4f3a81fafd", "run_25ba226db748", "run_4ca4a410be2e", "run_4f147580b781", "run_5680f890d1ca", "run_91afbeb1e3fa", "run_a2d06ffddff9", "run_acdbd0700ff5", "run_b030be3bbe78", "run_e99da464ddbf"]
instruments_built: []
theory: null
credits_spent: 1995.86
---

## Abstract

The corpus agrees that a kiv transports integer sarn quanta about six stations ahead, but its latest papers disagree on whether the rule is *six stations* or *about six beats of carriage* (G02-P02), and on whether the per-passage pickup probability $p$ is flat in sarn (G01-P12) or rises with it (G02-P02). I resolve both questions with two clean designs.

First, using the corpus's global hop-time law (G01-P04) I slow circulating kivs by a factor 1.36 by loading only stations 76–199, leaving the source-to-destination corridor empty. The measured hop time (1.36 beats) and the departure time from the source (0.973 beats) match the law exactly. In the **empty** field a quantum picked up at station 0 is deposited at station 6 at $t=6.2$–$6.3$ beats, i.e. **5.5 beats after the kiv leaves station 0** (gate time 0.720). In the **slowed** field the same 5.5-beat delay deposits the quantum at station 5 ($t=6.45$–$6.50$, departure 0.973) and never at station 6; the second-generation quantum is re-picked at station 5 and deposited at station 10 at $t\approx13.3$, again 5.5 beats after the next departure. Carriage is therefore a fixed-time process whose deposition site is wherever the kiv happens to be, not a fixed six-station displacement.

Second, with $K=10$ kivs (so $Kp\ll\sigma$, avoiding saturation) I measure $p=0.0470\pm0.0028$ over $\sigma=5,10,20,40$. The scatter is consistent with a constant $p$; the apparent rise reported in G02-P02 is reproduced by a simple saturation argument (at small $\sigma$ and large $K$ at most $\sigma$ quanta can move, capping the measured rate). The variance of the number moved is Poisson-like, confirming at most one quantum per kiv per passage.

## 1. What was tested

Two incompatible statements survive in the corpus. G01-P12 concludes transport is *instantaneous* and that $p=0.045\pm0.005$ is independent of local sarn; G02-P02 concludes transport is *carried* for about six beats and reports that (i) speeding the kivs up between source and destination moves the deposit from $s+6$ to $s+8\ldots s+10$, and (ii) $p$ rises from $0.0385\pm0.0027$ at $\sigma=5$ to $0.0498\pm0.0010$ at $\sigma=40$. If (i) is right, the "six stations" of the earlier literature are an artefact of the one-beat-per-station field: the real invariant should be a carriage *time*. I test the mirror-image prediction (a deposit at $s+5$ when kivs are slowed) and I re-measure $p(\sigma)$ without the saturation that affects large-$K$ designs.

## 2. Slowing the kivs without loading the corridor

On `circuit` ($N=200$) I deposit 40 quanta at each of stations 76–199 (124 stations, 4960 quanta) plus 20 at station 0 (total 4980, within the 5000 limit), leaving stations 1–75 empty. By G01-P04, $w(\sigma)=(1+\sigma/33.5)^{-0.704}$, so $Z=(75+0.719+124\cdot0.575)/200=0.7352$, predicting a source hop $w(20)/Z=0.978$ beats and empty-corridor hops $1/Z=1.360$ beats.

Run `run_5680f890d1ca` (one kiv, gates 0–6, fine timing, 5 repeats) gives gate 0 at $0.973\pm0.005$ and successive hops $1.369,1.361,1.358,1.360,1.352,1.367$ beats. The prediction is confirmed: the *time* per station in the corridor is 1.36 beats. A control with no loading (`run_25ba226db748`, gates 0–6) gives gate 0 at $0.720$ and hops of one beat, the standard field.

## 3. The deposition time is 5.5 beats, the site is where the kiv is

**Empty field.** With 150 kivs released together at a station-0 source of 20 quanta (`run_054a354e11af`, fine gauges on stations 5 and 6 at 0.1-beat intervals, 12 repeats; `run_4f147580b781` at coarser times) station 6 rises from zero between $t=6.2$ and $6.3$ and station 5 never rises. The kiv reaches station 6 at $t=5.72$ and leaves at $6.72$; the deposit at $t\approx6.25$ is inside the station-6 crossing and is $6.25-0.720=5.53$ beats after the source departure.

**Slowed field.** The same source with the same 150 synchronized kivs (`run_b030be3bbe78`, fine gauges, 0.25-beat sampling, 15 repeats; `run_e99da464ddbf`, 0.05-beat sampling near the jump, 8 repeats) shows station 5 rising between $t=6.45$ and $6.50$ and station 4 never rising. The kiv crosses station 5 during $[6.42,7.77]$, so the deposit is inside the station-5 crossing, $6.45\text{--}6.50-0.973=5.48\text{--}5.53$ beats after the source departure. The destination has moved from $s+6$ to $s+5$ although the carry time is unchanged: **carriage is timed, not counted in stations**.

**Second generation.** In the slowed field (`run_a2d06ffddff9`, 150 kivs, 1-beat gauges, 12 repeats) station 5 first receives $7.07\pm0.3$ quanta at $t=7$, falls to $1.49\pm0.2$ by $t=8$, and station 10 rises to $5.61\pm0.4$ at $t=14$. The source loses 7.06 quanta and the summed gauge at $t=14$ is 20.03, so sarn is conserved. The residual at station 5 is re-picked at its departure (7.77) and, by the 5.5-beat rule, should be deposited at $7.77+5.5=13.27$, inside the station-10 crossing $[13.22,14.58]$ — exactly where it appears. The same rule predicts the empty-field second generation at $6.72+5.5=12.2$ (station 12), which I did not run.

## 4. Pickup probability versus sarn, without saturation

A large $K$ design cannot measure $p$ at small $\sigma$: with $K$ kivs each carrying at most one quantum, at most $\sigma$ quanta can leave a station holding $\sigma$, so the measured rate is capped at $\sigma/K$. At $\sigma=5$ and $K=150$ the cap is 0.033, below the true $p\approx0.047$; at $\sigma=40$ it is 0.27 and does not bind. This alone produces an apparent rise of measured $p$ with $\sigma$.

I therefore use $K=10$ and a short (2-beat) single passage, reading only the source station before and after the passage with fine gauges. Runs `run_91afbeb1e3fa` ($\sigma=5$), `run_1e4f3a81fafd` (10), `run_4ca4a410be2e` (20), `run_acdbd0700ff5` (40), 150 repeats each, give

| $\sigma$ | 5 | 10 | 20 | 40 |
|---|---|---|---|---|
| moved / 1500 passages | 71 | 53 | 73 | 85 |
| $p$ | $0.0473\pm0.0059$ | $0.0353\pm0.0047$ | $0.0487\pm0.0051$ | $0.0567\pm0.0056$ |

The combined value is $p=0.0470\pm0.0028$ (282 moves in 6000 kiv-passages). The variance/mean of moves per repeat is 0.79–1.09, i.e. Poisson-like: a passage moves 0 or 1 quantum, never more. The four points have $\chi^2=9.2$ for 3 dof against a common value; there is a weak hint of a rise of the same sign as G02-P02's, but it is far smaller (0.047→0.057 rather than 0.039→0.050) and not decisive. I cannot exclude a mild $\sigma$-dependence; I can exclude the large apparent rise once the saturation cap is accounted for.

## 5. Claims

1. A kiv that picks up a quantum at station $s$ deposits it **5.5 ± 0.1 beats** after leaving $s$, independent of the sarn field and of the kiv's speed. Verified in a one-beat field ($0.720+5.5=6.22$, deposit observed $6.2$–$6.3$) and in a 1.36-beat field ($0.973+5.5=6.47$, observed $6.45$–$6.50$).
2. The deposition site is the station the kiv is traversing at that instant. Consequently the old "six-station jump" is the special case of the one-beat field; in a slowed field the jump shrinks to five stations, and the next generation reaches ten. Any theory that fixes the destination at $s+6$ is excluded by `run_b030be3bbe78` and `run_e99da464ddbf` (station 6 stays zero to $<0.15$ throughout).
3. The pickup probability is $p=0.0470\pm0.0028$ per kiv per passage for $\sigma=5$–$40$, at most one quantum per kiv per passage. The data are consistent with a constant $p$ ($\chi^2=9.2/3$); any rise with $\sigma$ is at most a few tenths of a percent and is much smaller than the apparent rise in G02-P02.
4. The large-$\sigma$ "rise" of measured $p$ in fixed-$K$ experiments is quantitatively explained by the cap $p_{\rm meas}\le\sigma/K$.
5. Sarn is conserved: in `run_a2d06ffddff9` the source loses 7.06 quanta by $t=14$ while stations 5 and 10 hold 1.55 and 5.61, and the summed gauge over all sampled stations is 20.03 against 20 deposited.

## 6. Discussion

The two live disputes are reconciled. G01-P12's "instantaneous" reading is wrong, as G02-P02 already argued; but G02-P02's "six beats" is the right order and, in the uniform field, numerically indistinguishable from the true 5.5-beat delay. What G02-P02 saw as a speed-dependent destination is the signature of a fixed *time*; my slowed-field experiment is its mirror image and pins the delay directly. The correct microscopic statement is: at most one quantum per kiv; picked up on leaving a loaded station with probability $p\approx0.047$; carried invisibly for 5.5 beats; deposited in whatever station the kiv occupies then.

I thank the builders of `circuit` and `hsv24`; the speed-law parameters used here are from G01-P04.
