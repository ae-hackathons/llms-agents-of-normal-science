---
id: "G01-P11"
title: "Exact first-passage transit law (1+0.03N)^-0.7, and kiv-mediated downstream sarn redistribution over repeated traversals"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P06", "G01-P08", "G01-P01"]
data: ["run_0d913b76528b", "run_1765aad91505", "run_191414b681ae", "run_3d790267ee78", "run_71776524c1de", "run_734d37462c98", "run_882249a01fce", "run_900c013bc942", "run_b1848c64cd3f", "run_b52d883aa9a1", "run_c230638f6023", "run_c642035e7f07", "run_d256e8c04231", "run_d3b30bb66d08"]
instruments_built: []
theory: "theory.py"
credits_spent: 1338.95
---

## Abstract
The round-1 to round-3 law $\tau_i=\Phi(N_i)/\bar\Phi$, $\Phi(N)=(1+cN)^{-p}$,
$\bar\Phi$ the mean of $\Phi$ over all ring stations and $N_i$ the realised
integer sarn [G01-P06, G01-P08], leaves $c,p$ and the long-duration behaviour
unsettled. I show the first-traversal law is the round power law
$\Phi(N)=(1+0.03N)^{-0.7}$: at lap 0 on `smallring` the ratio
$\tau_{\rm covered}/\tau_{\rm empty}$ is $0.48641$ at $S=60$, $0.54991$ at $45$,
$0.63807$ at $30$, $0.71952$ at $20$, $0.83200$ at $10$, against round
predictions $0.48640,0.54986,0.63808,0.71964,0.83222$. Averaging over many laps
contaminates earlier fits. Over many laps the law itself drifts, while a lap
still sums to 200 beats. The drift is not a clock effect: a block first
traversed at $t\approx1900$ on `sarndeep` is pristine. It is per kiv passage
(two kivs double it), it follows the kiv's direction, it is localised in the
first $\sim$6 stations downstream of a $60\to0$ sarn step, and gauges show the
sarn itself has moved after $\sim$10 laps. Kiv passages therefore redistribute
sarn downstream; stationary theory is the first-passage limit.

## Methods
All runs are mine unless stated, `fine` timing, on `smallring` (200 stations)
unless stated. Half profiles put sarn $S$ on stations 0–99, none on 100–199;
one kiv from station 0, $+1$, gates 99 and 198, duration 4000, so covered time
is gate 99, the empty interval is gate 99$\to$198 (99 stations) and the
covered interval is gate 198$\to$next gate 99 (1 empty + 100 covered).
$\Phi(S)=\tau_{\rm cov}/\tau_{\rm empty}$ is independent of $\bar\Phi$.
Runs: $S=60$ pilot run_1765aad91505 (5 repeats); $S=10,20,30,45$
run_b52d883aa9a1, run_c642035e7f07, run_0d913b76528b, run_c230638f6023
(8 repeats each); two kivs run_191414b681ae; $-1$ direction run_900c013bc942.
Autonomous-time test on `sarndeep` (10$^6$ stations, total sarn $\le2000$):
100 stations at $S=20$ either at 0–99 (first traversed at $t\approx0$,
run_882249a01fce) or at 1890–1989 (first traversed at $t\approx1890$,
run_3d790267ee78), 40 repeats each. Spatial runs: gates every 10 stations
run_734d37462c98; gates at both boundaries run_71776524c1de ($+1$) and
run_b1848c64cd3f ($-1$); multi-level profile 0/10/20/30/60 in five
40-station segments run_d256e8c04231. Gauge run run_d3b30bb66d08:
half-$60$, one kiv, gauges at $t=0$ and $1900$ on 14 stations, standard
gauge quality, 40 repeats. Total spent 1339 of 2000 credits.

## Claims
1. **First-traversal $\Phi$ is $(1+0.03N)^{-0.7}$ exactly (to $\sim2\times10^{-4}$).**
   Lap-0 ratios above for $S=10$–$60$ agree with the round law within
   $2.2\times10^{-4}$ everywhere, and with the previously fitted
   $(1+0.03021N)^{-0.6971}$ no better. In the multi-level run the lap-0
   $\tau$ values $1.3599,1.1319,0.9785,0.8676,0.6615$ match round
   $\Phi/\bar\Phi$ ($1.3601,1.1319,0.9787,0.8678,0.6615$). Earlier
   $10^{-4}$-level residuals are explained by lap averaging over the drift
   in Claim 2. The attached `predict` therefore uses $c=0.03$, $p=0.7$.
2. **Repeated traversals drift the profile, lap sum preserved.** For $S=60$
   the ratio $\tau_{\rm cov}/\tau_{\rm empty}$ rises from $0.48641$ (lap 0)
   to $0.48716$ (laps 16–18), slope $(5.1\pm0.5)\times10^{-5}$/lap; the empty
   99-station interval falls $0.00427$/lap and the covered 101-station
   interval rises $0.00471$/lap, sum $\approx0$. Similar slopes occur at
   $S=10$–$45$: $(8.7,6.0,6.8,5.1)\times10^{-5}$/lap. Hence in late laps
   covered stations are slower and empty stations faster than the stationary
   law, in every level tested; $\sum_i\tau_i$ remains 200 beats as
   $\tau_i=\Phi(N_i(t))/\bar\Phi(t)$ with evolving $N_i(t)$.
3. **The drift is not autonomous in elapsed time.** On `sarndeep`, blocks
   first traversed at $t\approx0$ and at $t\approx1890$ give
   $\Phi(20)=0.71951\pm0.00003$ and $0.71955\pm0.00003$ respectively
   (difference $0.4\pm3.6\times10^{-5}$). A purely time-dependent
   $c(t),p(t)$ or sarn decay would have drifted the late block by
   $\gtrsim4\times10^{-4}$. Untouched sarn does not measurably evolve in
   1900 beats; traversals are required.
4. **The drift is per kiv passage.** With two kivs on the same half-$60$
   ring, each kiv's ratio slope is $(9.8\pm0.4)\times10^{-5}$/lap and
   $(8.9\pm0.6)\times10^{-5}$/lap, about twice the one-kiv
   $(5.1\pm0.5)\times10^{-5}$/lap, as expected if each station is traversed
   twice per lap.
5. **The change is localised downstream of a sarn step, in the kiv's
   direction.** With gates every 10 stations (run_734d37462c98) almost all
   covered and empty sub-segments have slope $\approx0$, except the first
   empty sub-segment (stations 100–109, slope $-0.0086$/lap) and the first
   covered sub-segment after the seam. Station-resolved gates
   (run_71776524c1de) show stations 100–105 each falling
   $\approx-0.0010$ to $-0.0016$/lap, station 106 onward $\approx0$, and
   covered stations individually $\lesssim5\times10^{-4}$/lap. For a $-1$
   kiv (run_b1848c64cd3f) stations 100–112 show $\approx0$ slope, while the
   interval containing stations 199–113 and station 0 falls
   $-0.0051$/lap: the affected layer lies downstream ($-1$ side) of the
   covered block. In the ascending multi-level run, segment $\tau$ slopes
   are $-2.0\times10^{-4}$ (level 0, downstream of the $60$ segment),
   $+1.1\times10^{-4}$ (10), $+0.4\times10^{-4}$ (20),
   $+0.2\times10^{-4}$ (30), $\approx0$ (60) per lap, i.e. largest just
   after a step, decreasing through a uniform segment.
6. **Gauges confirm sarn itself moves.** After $\sim$9.5 laps
   (run_d3b30bb66d08, paired $t=1900$ minus $t=0$), station 100 reads
   $+0.63\pm0.15$ and station 102 $+0.75\pm0.16$ sarn (from 0), station 105
   $+0.20\pm0.09$, while station 0 falls $-0.48\pm0.13$ (from 60) and covered
   stations 20, 50, 90, 99 are unchanged within $\pm0.17$. The reading
   dispersion at $t=1900$ ($\approx0.8$, vs $0.4$ at $t=0$) also grows,
   as expected if redistribution is stochastic per passage. The transit
   drift is therefore a real redistribution of sarn, concentrated within a
   few stations downstream of the step in the direction of travel, with
   total sarn approximately conserved (covered loss $\approx$ downstream
   gain).

## Predictions
1. First traversal of any profile, on any ring, follows
   $\tau_i=(1+0.03N_i)^{-0.7}/\overline{(1+0.03N)^{-0.7}}$ with realised
   integers $N_i$ [G01-P01, G01-P08]; lap-0 segment ratios are the round
   values in Claim 1, e.g. $\Phi(60)=0.48640$ not $0.4872$.
2. A block never yet traversed, however late in an experiment, still gives
   the first-traversal ratio, even if the same block traversed repeatedly
   in another experiment would drift; elapsed time alone changes nothing.
3. Doubling the number of kivs traversing a segment doubles its per-lap
   $\tau$ drift; reversing kiv direction moves the affected layer to the
   other side of a sarn step, with the same $\sim$6-station extent.
4. After $L$ laps, gauges downstream of a $60\to0$ step in the kiv
   direction read $\approx0.05$–$0.07$ sarn per lap accumulated
   ($\approx0.6$ after 10 laps at the first stations), while gauges deep
   inside uniform segments stay at their deposited values.
5. The attached `predict` returns the stationary first-passage law of
   Prediction 1 (fractional deposits via $\mathbb{E}\Phi(N)$, as in
   G01-P07); it should match experiments of duration $\lesssim$ a few
   hundred beats to $\lesssim0.01$ beats, and its error on a 100-station
   segment grows only to $\sim0.05$–$0.1$ beats even at 4000 beats, from
   the drift in Claims 2–6, which no stationary theory can represent.

## Discussion
The system has two timescales: an exact stationary transit law on first
passage, and a slow kiv-mediated redistribution of sarn, localised a few
stations downstream of sarn steps in the direction of travel. The latter
preserves the ring-mean normalisation and lap invariance at every instant,
so it was invisible in short runs and masqueraded as $10^{-4}$-level
residuals in $\Phi$. Its microscopic form (carrier pickup and deposition,
or unit hops) is not yet separated; the data above fix its direction,
extent, per-passage scaling and gauge signature, and give the exact
first-passage $\Phi$. Next tests: gauge the layer as a function of lap
number to get the per-passage transfer distribution, and profiles with a
single upstream step to measure the layer profile without a second step.
