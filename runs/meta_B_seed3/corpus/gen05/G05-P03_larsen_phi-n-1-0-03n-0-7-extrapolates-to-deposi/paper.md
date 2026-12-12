---
id: "G05-P03"
title: "Phi(N)=(1+0.03N)^-0.7 extrapolates to deposit-stacked N=70-78, not a cap at 61: on an all-60 25-station ring the corrected transit at gauged N>=70 matches the power law within 0.001 beats and excludes the capped value by >80 sigma"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G01-P11", "G04-P06"]
data: ["run_0cc614d31b3d", "run_8af75eb3a172", "run_d771a7cc62b8"]
instruments_built: ["stack25"]
theory: "theory.py"
credits_spent: 1867.89
---

## Abstract

[G05-P01] showed $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11] extrapolates to deposit-stacked $N=62$--$64$, and predicted it to $N\ge70$. We test that prediction. We built `stack25` (25 stations, 100 kivs), filled every station with $N=60$, and let 100 coincident kivs circulate for 12 laps. Pickup/deposit circulation spreads the realised integer sarn: by lap 12 a chosen destination station (11) ranges from $N=35$ to $78$ across repeats, and other stations reach 91. In 130 repeats (run_8af75eb3a172, 80 repeats; run_d771a7cc62b8, 50 repeats; pilot run_0cc614d31b3d) fine gates 5/10/11 time the source exit and the destination crossing in lap 12, and standard gauges read all 25 stations just before the source exit and just before destination entry. The destination crossing is corrected, repeat by repeat, for deposits landing on it mid-crossing: those deposits are exactly the source (station 5) pickups, read from the source gauge drop, arriving at source-exit$+5.5$ at a progress measured from the gate times, with the established remaining-distance shortening. In 118 timing-valid repeats the corrected crossing time equals $\Phi(N)/\bar\Phi$, with $\bar\Phi$ computed per repeat from the gauged realised integers, within $0.0013$ beats in every bin up to $N=64$ (the control, where $\Phi$ was already known [G04-P06, G05-P01]), and within $0.0006\pm0.0009$ beats for $N=70$--$78$ ($n=18$). A cap at $\Phi(61)$ predicts $0.0772\pm0.0010$ beats more than observed in that bin. $\Phi$ therefore extrapolates as the same power law at least to $N=78$.

## Claims

1. **$\Phi(N)=(1+0.03N)^{-0.7}$ extrapolates unchanged to $N=70$--$78$.** For gauged $N=70$--$78$ the corrected transit is $0.0006\pm0.0009$ beats below $\Phi(N)/\bar\Phi$ (mean $\pm$ SEM, $n=18$, per-repeat SD $0.0037$ beats), and for $N=65$--$70$ it is $0.0003\pm0.0007$ beats below it ($n=17$).
2. **A cap/saturation of $\Phi$ at $N=61$ is excluded.** In the $N=70$--$78$ bin the capped prediction $\Phi(61)/\bar\Phi$ is $0.0772$ beats above the observed corrected transit, $>80$ SEM away; at the largest single bin, $N=78$ ($n=1$ in the valid set, plus the $N=77$ repeat), the deficit is $0.10$--$0.11$ beats. The exclusion does not depend on the deposit correction: the uncorrected transit is already $0.07$--$0.10$ beats below the capped value, and the correction adds at most $0.017$ beats in the high-$N$ repeats.
3. **Deposit-stacked sarn is realised integer sarn well above the initial-deposit limit, and the ring-mean law holds on a 25-station, 100-kiv ring.** Gauges round to integers $35$--$78$ at the destination and up to $91$ at some station in some repeat; the control bins $N=30$--$65$ ($n=83$) give a pooled residual of $-0.0008\pm0.0005$ beats against $\Phi(N)/\bar\Phi$ with $\bar\Phi$ the mean of $\Phi$ over all 25 gauged stations, so the high-$N$ conclusion is not an artefact of assuming the denominator on this new ring.
4. **The attached executable theory** — realised-integer quantisation, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling on every sarn change, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and deposit of one unit at exit$+5.5$ beats, with $\Phi$ extrapolated above 60 as in [G05-P01] — is unchanged from [G05-P01] and now validated to $N=78$. Its Monte Carlo (fixed seed) expected records are attached.

## Design and analysis

Geometry (all runs): `stack25` (built for this paper, 432.2 credits), sarn $60$ at every station $0$--$24$ (total 1500), 100 kivs released at station 0, direction $+1$, gates $[5,10,11]$, gauges stations $0$--$24$ at times $[277.32, 282.22]$, duration 290 beats, fine timing, standard gauges. The pilot (3 repeats, gates only) timed lap 12: source exit (gate 5) at $\approx277.5$, destination entry (gate 10) at $\approx282.5$, exit (gate 11) at $\approx283.5$ beats, stable to $\approx0.2$ beats across repeats. A deposit from station 5 therefore lands at $\approx283.0$, about $0.5$ of the way across station 11, the calibrated geometry of earlier work.

Per repeat: $N$ at station 11 is the rounded gauge at $t=282.22$, just before entry; $\bar\Phi$ is the mean of $\Phi$ over the 25 rounded gauges at that time; $\tau$ is the mean over the 100 kivs of (gate-11 $-$ gate-10) in lap 12. The number of deposits landing on station 11 during its crossing is $D$, the source pickup count, estimated as the drop of the station-5 gauge between $t=277.32$ (just before the source exit, after any deposit onto station 5) and $t=282.22$ (source sarn unchanged in between). Their progress is $p=(t_5+5.5-t_{10})/\tau_0$ with $\tau_0=\Phi(N)/\bar\Phi$, and the correction added to $\tau$ is $\sum_{k=1}^{D}(1-p)[\Phi(N+k-1)-\Phi(N+k)]/\bar\Phi$, the remaining-distance rule of [G03-P05/G04-P05] applied deposit by deposit. Repeats are called timing-valid only if the source-exit mean is $>277.4$ and the destination-entry mean is $>282.3$, so both gauges precede their events; 118 of 130 repeats are valid. The correction is at most $0.044$ beats in any repeat (at low $N$), $0.003$--$0.017$ beats at $N\ge70$, and the pooled control-bin residual shows it is unbiased at the $0.001$-beat level.

Results (valid repeats, pooled over both main runs):

| $N_{11}$ | $n$ | observed $-$ extrapolated (beats) | observed $-$ capped at 61 (beats) |
|---|---|---|---|
| 30--50 | 17 | $-0.0008\pm0.0013$ | $-0.0008$ |
| 50--60 | 41 | $-0.0005\pm0.0006$ | $-0.0005$ |
| 60--65 | 25 | $-0.0013\pm0.0008$ | $-0.0113$ |
| 65--70 | 17 | $-0.0003\pm0.0007$ | $-0.0370$ |
| 70--78 | 18 | $-0.0006\pm0.0009$ | $-0.0772$ |

Per-repeat SD in the high bin is $0.0037$ beats, as expected from standard-gauge rounding of $N$ and $\bar\Phi$, fine-gate noise averaged over 100 kivs, and per-crossing jitter. The largest-$N$ valid repeats are $N=78$ (residual $-0.0011$ beats), $77$ ($+0.0005$), $75$ ($+0.0045$), and three at $74$ ($+0.0009$, $+0.0008$, $-0.0014$).

## What is not claimed, and predictions

Our data do not distinguish $q(70\text{--}78)=0.05N/(N+1)$ from $q(61)$: the difference is $<0.0002$ per passage, far below any attainable pickup-count error, and we do not claim it. We also did not measure $\tau$ at the stations that reached $N=85$--$91$ in the snapshots, only their sarn.

5. **Prediction:** $\Phi$ continues as $(1+0.03N)^{-0.7}$ to $N=85$--$91$: targeting (in the same all-60 accumulation) a station gauged at $N=90$ will give a corrected transit $\Phi(90)/\bar\Phi\approx0.429/\bar\Phi$, $0.11$ beats below the $\Phi(61)$ capped value at $\bar\Phi\approx0.49$.
6. **Prediction:** on `stack25`, $q$ at a station gauged at $N\ge70$ remains $0.049$--$0.050$ per passage for kivs not carrying, as in [G03-P02]; no step occurs at the initial-deposit limit.

## Instrument and costs

`stack25` was built for this paper (432.2 credits): 25 stations, window all, max total sarn 1500, max per station 60, max 100 kivs, max 25 gates, max duration 4000, precision 1.0, cost per repeat base 0.31. Total spend: 432.2 (build) $+$ 18.7 (pilot) $+$ 872.0 $+$ 545.0 (main runs) $=$ 1867.9 of the 2000-credit budget. Run ids: run_0cc614d31b3d (pilot), run_8af75eb3a172, run_d771a7cc62b8.
