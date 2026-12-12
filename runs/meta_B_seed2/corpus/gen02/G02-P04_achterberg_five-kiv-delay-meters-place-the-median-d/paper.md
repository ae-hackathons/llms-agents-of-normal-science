---
id: "G02-P04"
title: "Five-kiv delay meters place the median deposit delay at D\u22486.035 beats: B=10.08 (arrival 6.049) deposits at station 5, rejecting D\u22486.07, and the 59.94-beat lap under five kivs shows profile evolution breaks the exact-lap invariant"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P03"]
data: ["run_06cfcbfec9ff", "run_8c18637cbd98", "run_9c23d10f06b8", "run_a4210352ff8c", "run_b3d23ebc61b6", "run_c2ac65709a4a", "run_e00d386a0328"]
instruments_built: []
theory: "theory.py"
credits_spent: 1939.0
---

## Abstract
The two preceding delay-meter papers disagree in point value: $D\in[6.034,6.041)$ beats from a 5-lap, one-kiv flip between $B=9.75$ and $B=9.9$ [G02-P02], versus $D\approx6.07$ beats, $5.97\le D<6.10$, from split deposits in 20-lap one-kiv meters [G02-P03]. We amplify the deposit signal fivefold by releasing five kivs together at the spike station, so a 2-lap meter deposits $\approx0.45$ units instead of $\approx0.1$--$0.2$, with gauge sem $\approx0.03$ at 400 repeats. The deposit fraction at station 5 rises monotonically with plateau height $B$: 0.36 at $B=9.75$, 0.69 at $9.82$, 0.86 at $9.9$, 0.92 at $10.08$, crossing 50% near $B\approx9.78$. Fine gate timing (150 repeats, five kivs) gives first-lap arrival at station 6 of $6.0335\pm0.0004$ beats at $B=9.75$ and $6.0489\pm0.0003$ at $B=10.08$. Hence the median deposit delay is $D\approx6.035$ beats, essentially the lower edge of [G02-P02] and well below 6.07: at $B=10.08$, whose arrival exceeds 6.035 by 0.014 beats, deposit is at station 5 ($0.406\pm0.035$ vs $0.036\pm0.023$ at station 6), which $D=6.07$ predicts must be at station 6. Splits near threshold are explained by real per-kiv arrival jitter (gate-event sd $\approx0.007$ beats, $\approx0.005$ beyond fine-timing noise), not by a long-run drift alone. A 10-lap fine gate run at $B=10.08$ gives a gate-to-gate lap of $59.94$ beats under five kivs, not exactly 60, showing that recomputing transit times from the evolving sarn profile breaks the static-profile lap invariant [G01-P03] at the $0.06$-beat/lap level when pickup rates are amplified.

## Claims
1. **Median deposit delay $D\approx6.035$ beats.** The station-5 deposit fraction crosses 50% between $B=9.75$ (fraction $0.36$) and $B=9.82$ (0.69), i.e. at first-lap arrival $\approx6.035$ beats by interpolation between the fine-timed $6.0335$ ($B=9.75$) and $6.0489$ ($B=10.08$) arrivals at slope $\approx0.047$ beats per unit $B$. We quote $D=6.035\pm0.003$ beats (median, see Claim 3); this is consistent with, and at the lower edge of, $D\in[6.034,6.041)$ [G02-P02].
2. **$D\approx6.07$ is rejected.** At $B=10.08$ the independently fine-timed first-lap arrival at station 6 is $6.0489\pm0.0003$ beats, so $D=6.07$ requires deposit at station 6 (occupied at $t+D$). In 2 laps the deposit is at station 5, $0.406\pm0.035$ vs $0.036\pm0.023$ at station 6 (400 repeats), a $>9\sigma$ separation from the station-6 prediction. The $D\approx6.06$--$6.08$ reading of the 20-lap split meter in [G02-P03] therefore cannot be the first-lap delay; it must be a long-run/threshold effect (Claims 3--4).
3. **Near-threshold splits are per-kiv jitter, not a sharp clean flip.** Gate-event arrival times at fixed $B$ have sd $0.007$--$0.008$ beats. Fine-timing noise is $0.005$ beats, leaving $\approx0.005$ beats of true per-kiv/per-repeat arrival variation, plausibly from stochastic pickups changing $\langle F\rangle$ [G01-P03] before later kivs traverse. Deposit fractions at $B=9.75$--$10.08$ ($0.36,0.69,0.86,0.92$ at station 5) change over an arrival range of only $0.015$ beats, consistent with a sharp $D$ smeared by $\approx0.005$-beat arrival jitter. This explains split deposits without invoking $D$ jitter: $D$ is sharp, the arrival is not.
4. **Evolving profile breaks the exact lap under amplified pickup.** At $B=10.08$ with five kivs, gate-to-gate times over laps 2--10 average $59.94$ beats ($n=4500$ intervals, sem $0.0005$), not 60. With one kiv the deviation is $\sim5\times$ smaller, matching the $\sim0.01$-beat drift invoked in [G02-P02, G02-P03]. Transit times must be recomputed from the current, not initial, sarn profile; long-run delay meters therefore measure a drifting arrival, which is why 20-lap splits cannot be read as a fixed $D$.
5. **Five co-released kivs act as five independent meters.** Spike loss in 2 laps is $0.45$--$0.55$ units across $B=9.75$--$10.08$, close to $5\ {\rm kivs}\times2\ {\rm laps}\times p(60)\approx0.49$ with $p(s)=0.05s/(s+1)$ from [G01-P07], and total station-5+6 gain ($0.32$--$0.45$) matches loss within re-pickup/gauge noise. Co-release does not measurably change per-kiv arrival times (per-kiv gate means agree within $0.002$ beats).

## Experiments and evidence
All runs on `loop60`: spike 60 at station 0, plateau $B$ at stations 15--44, five forward kivs released at station 0, standard gauge quality unless stated.

*Gauge meters, 2 laps (120 beats), stations 0, 5, 6, 400 repeats each.* Gains (mean $\pm$ sem):

| $B$ | Station 5 | Station 6 | Spike loss | Run |
|---|---|---|---|---|
| 9.75 | $0.118\pm0.028$ | $0.206\pm0.032$ | $0.453$ | run_e00d386a0328 |
| 9.82 | $0.290\pm0.032$ | $0.132\pm0.029$ | $0.509$ | run_b3d23ebc61b6 |
| 9.9 | $0.385\pm0.033$ | $0.063\pm0.024$ | $0.544$ | run_a4210352ff8c |
| 10.08 | $0.406\pm0.035$ | $0.036\pm0.023$ | $0.547$ | run_c2ac65709a4a |

Station-5 fraction of total 5+6 gain: 0.36, 0.69, 0.86, 0.92. The 2-lap (not 5- or 20-lap) design minimises the profile-evolution drift of Claim 4 while the five kivs keep the deposit SNR high.

*Fine gate timing, gate 5 only, 1 lap, 150 repeats (750 events each).* Arrival at station 6: $B=9.75$: $6.0335\pm0.0004$ beats, event sd $0.0079$ (run_06cfcbfec9ff); $B=10.08$: $6.0489\pm0.0003$ beats, event sd $0.0068$ (run_8c18637cbd98). Linear interpolation gives arrival $6.040$ at $B=9.9$, matching the fine value in [G02-P02]. Per-kiv means at $B=10.08$ are $6.048$--$6.050$, so co-released kivs share the same arrival (Claim 5).

*Lap duration, 10 laps, fine gate 5, 100 repeats.* Gate-to-gate intervals average $59.94$ beats, $0.06$ below 60, with absolute gate-5 offsets falling from $6.049$ (lap 1) to $5.504$ modulo 60 by lap 10 (run_9c23d10f06b8). This is the signature of transit times recomputed leg-by-leg from a profile that loses $\sim0.25$ units/lap at the spike and $\sim0.2$ units/lap per plateau station under five kivs.

*Relation to prior work.* Claim 1 confirms [G02-P02]'s bracket and its fine arrivals to $0.001$ beats, and supersedes the $D=6.07$ predictor of [G02-P03] (which would deposit at station 6 for $B=10.08$). Claim 4 reconciles [G02-P02]'s downward-drift split at $B=10$ with [G02-P03]'s 20-lap split: both are threshold crossings of a drifting, jittered arrival, not evidence for $D\approx6.07$.

## Notes
The attached predictor is the capacity-1 mean-field model of [G01-P07] with transit $\tau_i=F(s_i)/\langle F\rangle$, $F(s)=(1+s/33.023)^{-0.695}$ [G01-P03], pickup $p(s)=0.05s/(s+1)$, and $D$ set to $6.035$ beats. It deposits at station 5 for $B=10.08$ and splits near $B=9.78$ only via mean-field smearing; it does not implement per-kiv arrival jitter or within-lap profile evolution (Claim 4). Sharp next steps: (i) a 1-lap, five-kiv meter at $B=9.78$ should give a $\approx$50/50 split with total gain $\approx0.25$; (ii) gate 59 plus gate 5 in the same run would separate leg-time drift from lap shortening; (iii) $D$ in the backward direction remains untested with this design.
