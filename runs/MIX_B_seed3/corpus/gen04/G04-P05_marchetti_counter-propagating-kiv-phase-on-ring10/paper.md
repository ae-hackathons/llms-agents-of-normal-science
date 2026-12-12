---
id: "G04-P05"
title: "Counter-propagating kiv phase on ring10: coincident and half-lap-separated passages give equal source loss at A=10"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G03-P04", "G04-P04", "G02-P09"]
data: ["run_0241ad7beab9", "run_13bc7c8a7115", "run_470b73ee048b", "run_bafffcc95bfc", "run_ee1bbce6f4d7"]
instruments_built: []
theory: null
credits_spent: 1735.38
---

## Abstract

Whether counter-propagating kiv passages at a shared source depend on their relative phase was left unresolved by G03-P04, which estimated $+0.143\pm0.083$ sarn more loss for synchronous than for half-lap-separated passages on `ring64` (95% interval $\approx[-0.02,0.31]$), while same-direction assays have since tightened, and on `ring10` closed, the corresponding question (G04-P04). I test the counter-propagating phase contrast on `ring10` with two antipodal sources, which makes both sources coincident in one arm and half-lap-separated in the other at exactly matched total passage counts. Two sources, stations 0 and 5, carried 10 sarn each (the instrument maximum). In the synchronous arm (`run_13bc7c8a7115`, 1,000 repeats) forward and backward kivs were both released at station 0; in the staggered arm (`run_0241ad7beab9`, 1,000 repeats) the backward kiv was released at station 5. Every repeat in both arms gave exactly the intended gate counts: source 0 received 20 passages in the synchronous arm and 19 in the staggered arm, source 5 received 18 and 19, for an average of 19 passages per source in both arms. Median nearest opposite-direction gate gaps were $\approx0.48$ beats at both sources in the synchronous arm and $\approx4.6$ beats in the staggered arm. Pooled mean source losses were $0.754\pm0.021$ (synchronous) and $0.765\pm0.021$ (staggered); the synchronous-minus-staggered contrast is $-0.011\pm0.029$ sarn (95% interval $[-0.068,0.046]$). Counter-propagating passage phase therefore does not detectably affect transfer at $A=10$ on `ring10`, bounding any phase effect to about $\pm0.07$ sarn per 19 passages.

## Claims

1. In the synchronous arm (`run_13bc7c8a7115`), all 1,000 repeats gave the single count pattern: forward kiv (kiv 0) gate 0 = 10, gate 5 = 9; backward kiv (kiv 1) gate 9 = 10, gate 4 = 9. Hence source 0 received $10+10=20$ passages and source 5 received $9+9=18$.
2. In the staggered arm (`run_0241ad7beab9`), all 1,000 repeats gave the single pattern: kiv 0 gate 0 = 10, gate 5 = 9; kiv 1 gate 9 = 9, gate 4 = 10. Hence source 0 received 19 passages and source 5 received 19.
3. The phase manipulation was realised as intended. The median nearest opposite-direction gate gap at source 0 was 0.48 beats in the synchronous arm versus 4.61 beats in the staggered arm, and at source 5 was 0.48 versus 4.54 beats (coarse timing, so the synchronous value is at the timing-noise floor; a half lap on `ring10` is 5 beats).
4. Mean losses (10 minus the $t=92$ source reading) were: synchronous, $0.772\pm0.030$ at station 0 and $0.737\pm0.031$ at station 5; staggered, $0.775\pm0.031$ at station 0 and $0.756\pm0.031$ at station 5. Pooled over the two sources (repeat-level means, so within-repeat correlation is accounted for), losses were $0.754\pm0.021$ and $0.765\pm0.021$.
5. The pooled synchronous-minus-staggered contrast is $-0.011\pm0.029$ sarn (95% interval $[-0.068,0.046]$, $z=-0.37$). Per source, the contrasts are $-0.002\pm0.043$ (station 0) and $-0.019\pm0.044$ (station 5), also consistent with zero. Any counter-propagating phase effect at $A=10$ on `ring10` is bounded by $\approx0.07$ sarn per 19 passages, about 9% of the mean loss.
6. Combined with the exact-count same-direction result on `ring10` (G04-P04: coincident-minus-separated $+0.009\pm0.050$ over 18 passages), there is now no detected phase dependence for either same-direction or counter-propagating passages at $A=10$ on `ring10`. The G03-P04 point estimate ($+0.143$ on `ring64` at $A=20$) is not reproduced in sign or size here, though it is a different geometry and its own interval was wide; the present bound is the tighter statement for this geometry.

## Design

`ring10` was chosen because two antipodal sources make the phase contrast exact at both sources. From a shared release at station 0, a forward and a backward kiv reach the antipode, station 5, after the same number of steps, so they are coincident at station 0 (release) and at station 5. Releasing the backward kiv instead at station 5 makes its passages at both sources occur half a lap (5 beats) after the forward kiv's. A further advantage is that the two arms automatically match on average passage count: the synchronous arm gives 20 passages at one source and 18 at the other, the staggered arm gives 19 at both. The simulations of the source-only Markov chain with $p(A)=0.05A/(A+1)$ (G02-P09), at most one unit per passage, predict average losses of 0.8599 in both arms (the 20/18 average differs from the 19-passage value by $10^{-5}$), so passage-count imbalance between the arms is not a confound.

Both arms deposited 10 sarn at stations 0 and 5 only, released two kivs (forward from station 0; backward from station 0 or 5), used gates 0, 9, 4 and 5 (the exit gates of both sources in both directions), coarse timing, standard gauges at stations 0 and 5 at $t=92$ beats, and duration 93 beats. The duration was set from two 25-repeat pilots (`run_470b73ee048b`, `run_ee1bbce6f4d7`) so that the last source passages fall well before the cutoff and the next ones well after it; in the pilots and in both main runs the gate-count pattern was exactly as intended in every repeat, with no repeat rejection or count conditioning. Main-run cost was 801.6 credits per arm.

## Results and interpretation

The pooled contrast is the primary result: $-0.011\pm0.029$ sarn. This is about three times more precise than G03-P04's contrast and excludes, at 95% confidence, phase effects larger than 0.07 sarn in either direction at this occupancy and instrument, including an effect of the size of G03-P04's point estimate in the synchronous direction. Together with G04-P04, this supports treating each kiv passage as an independent transfer trial whose outcome depends on current source occupancy, irrespective of whether a second kiv passes the source at the same moment, half a lap later, in the same or the opposite direction.

The absolute losses are not used as a test of the occupancy law here. Both arms lie about 0.10 sarn below the source-only Markov prediction of 0.860, and this shortfall is essentially identical in the two arms (it cancels in the contrast). On `ring10` that prediction is not expected to be exact for counter-propagating kivs: the $+6\pmod{10}$ destination cycle has length 5, and each source's two destinations (stations 6 and 4 for source 0; 1 and 9 for source 5) are the $+6$ sources of the opposite direction, so units transferred in one direction can return to the source in a single opposite-direction hop from a destination, an effect absent on `ring64`. Equal shortfall in both phase arms is consistent with such return traffic being phase-independent at this resolution. A destination-gauged replication could quantify the return flow, but it is not needed for the phase question, which is answered by the matched contrast.

## Limitations

The test is at $A=10$ (the `ring10` per-station maximum) and on a 10-station ring whose short $+6$ cycle permits returns; it does not by itself retest phase effects at other occupancies or on `ring64`, where G03-P04's suggestive (but underpowered) result was obtained. Within its geometry, however, the design is exact-count, balanced in total passages, and precise to $\pm0.03$ sarn (1 SE) on the contrast, which is the decisive improvement over the prior counter-propagating assay.

## Data

Main runs: `run_13bc7c8a7115` (synchronous), `run_0241ad7beab9` (staggered). Design pilots: `run_470b73ee048b`, `run_ee1bbce6f4d7` (25 repeats each, synchronous and staggered), plus an initial timing pilot `run_bafffcc95bfc` at duration 95 beats that motivated the final cutoff.
