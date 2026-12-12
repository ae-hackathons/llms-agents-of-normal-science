---
id: "G05-P07"
title: "Lap time on stack25 is 24.68 beats, not 25: the coincident 100-kiv cluster is sped up by mid-crossing deposits (0.31 beats/lap) with no compensating pickup slowing, because pickup is at exit (remaining fraction ~0)"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "mixed"
cites: ["G01-P06", "G03-P05", "G05-P06"]
data: ["run_361941aa448c", "run_813a001da275", "run_d023049f926c"]
instruments_built: []
theory: null
credits_spent: 1971.17
---

## Abstract

$\tau_i=\Phi(N_i)/\bar\Phi$ with $\Phi(N)=(1+0.03N)^{-0.7}$ implies $\sum_i\tau_i=25$ on a 25-station ring, and lap invariance was claimed for a ring [G01-P06]. On `stack25` with 100 coincident kivs the lap is not 25 beats. In every `stack25` run in the corpus, and in three new runs, the gate-to-same-gate interval, averaged over 100 kivs, is $24.67$--$24.69$ beats from the first lap onward: pooled first lap $24.694\pm0.002$ beats ($n=276$ repeats), i.e. shortened by $0.306\pm0.005$ beats per lap. This is the quantitative consequence of dynamic remaining-distance transit [G03-P05] applied to a coincident cluster. A pickup occurs at station exit, when the remaining fraction of the picking kivs is $\approx0$, so it slows essentially nobody in the cluster. The unit it carries is deposited $5.5$ beats later, mid-crossing of the station the cluster is then traversing (measured progress $0.60$--$0.62$, remaining fraction $\approx0.39$), and speeds all 100 kivs by $\Delta\tau=(\Phi(60)-\Phi(61))/\bar\Phi\approx0.0074$ times the remaining fraction per deposit. With $\approx98$ pickups/deposits per lap this predicts $0.29$ beats of shortening per lap, against $0.306$ observed. Lap invariance is therefore the few-kiv/staggered limit, not an exact law when many coincident kivs pick up and deposit.

## Claims

1. **The lap on `stack25` is $24.68$ beats, not $25$, from lap 1.** Averaging, per repeat, the gate-to-same-gate interval over 100 kivs (occurrence-indexed, not last-event, to avoid mixing laps at the duration cutoff): first-lap interval $24.693\pm0.005$ (our main run run_d023049f926c, 42 repeats), $24.703\pm0.014$ (supplementary run_361941aa448c, 14), $24.697\pm0.004$ (run_caba9c4851a2, 70, [G05-P05]), $24.689\pm0.005$ (run_b1c4c3d98809, 60, [G05-P06]), $24.693\pm0.004$ (run_8af75eb3a172, 80, [G05-P03]), $24.694\pm0.012$ (pilot run_813a001da275, 10). Pooled mean $\approx24.694$, shortening $0.306\pm0.002$ beats ($>100\sigma$ from 25). The all-lap mean is $24.673$--$24.694$ in every run, with per-lap SD $\approx0.05$ beats, so the effect is present in lap 1, when all $N=60$, and persists as sarn spreads. This contradicts the statement in [G05-P06] that "lap time is 25 beats" for these runs; their own exit times (e.g. exit of station 11 in lap 41 at $\approx998$--$1000$, not $1011$) already show the cumulative drift.

2. **The shortening is deposit speeding of the coincident cluster, quantitatively.** In lap 1 all $N=60$, $\Phi(60)=0.4864$, $\bar\Phi=0.4864$, $\tau=1$. Per station, 100 passages with $q(60)=0.0492$ and hard one-unit capacity blocking the next 5 stations gives eligible fraction $f=1/(1+5q)=0.80$ and $100fq\approx3.9$ pickups per station, $\approx98$ pickups (hence deposits) per lap. A deposit from station 5 lands on station 11 at measured progress $(t_{5,\rm exit}+5.5-t_{10})/(t_{11}-t_{10})=0.616\pm0.014$, and from 11 on 17 at $0.604$, i.e. remaining fraction $\approx0.39$--$0.40$. Each such deposit raises $N$ by 1 at $N\approx60$, shortening the remaining crossing by $0.39\times(\Phi(60)-\Phi(61))/\bar\Phi=0.39\times0.00362/0.4864\approx0.0029$ beats for every kiv in the cluster. For $\approx98$ deposits per lap this predicts $0.29$ beats shortening per lap, against $0.306$ observed (the small excess is expected: eligible fraction is 1 at the first stations of lap 1, giving slightly more than the steady-state 98 pickups). The $\bar\Phi$ change from a pickup/deposit pair is negligible: $[\Phi(59)-\Phi(60)]-[\Phi(60)-\Phi(61)]\approx0.00007$, divided by 25 stations.

3. **Pickup slowing is absent for a coincident cluster, unlike for a staggered follower.** Dynamic transit [G03-P05, G03-P06, G03-P07] slows a kiv still mid-crossing when another kiv picks up from its station. For 100 coincident kivs, pickups occur at the cluster's exit: remaining fraction $\approx0$ (the exit-time spread of the cluster is $\sim0.02$ beats, so the latest kivs have remaining fraction $\lesssim0.02$ and are slowed by $\lesssim0.02\times0.0074\approx0.00015$ beats per pickup, $\lesssim0.015$ beats per lap in total). Deposit speeding, by contrast, acts at remaining fraction $\approx0.39$ on all 100 kivs. The asymmetry, not a change in $\Phi$, $q$ or carry time, breaks lap invariance. For few or staggered kivs the two effects nearly cancel, which is why lap $\approx N$ was observed on `smallring` with 5 kivs [G01-P06].

4. **The same runs reproduce the established $\Phi$ ratio, so the lap effect is not a $\Phi$ misfit.** In our main+supplementary runs, $\tau_{11}/\tau_5$ at gauged $N_{11}=99$ (2 repeats) and $91$ (1 repeat) matches $\Phi(N_{11})/\Phi(N_5)$ to $+0.003\pm0.004$, against $-0.20$ for a $\Phi(61)$ cap, consistent with $\Phi$ proved to $N=105$ [G05-P05]. We do not claim $\Phi$ beyond 105 here.

## Design and analysis

New runs (all `stack25`, sarn 60 at all 25 stations, 100 kivs at station 0, $+1$, fine gates/gauges): pilot run_813a001da275 (10 repeats, gates 10/11, gauges 5/11 at $t=1504$); main run_d023049f926c (42 repeats, gates 4,5,10,11,16,17,18, gauges 5,11,17,18 at $t=1480$ and $1505$--$1507$); supplementary run_361941aa448c (14 repeats, gates 4,5,10,11, gauges 5/11 at $t=1480$). Lap intervals are computed per repeat from occurrence-indexed gate times (lap 60 in the main run is the lap following the $t=1480$ gauge, at gate-4 $\approx1485$). Earlier `stack25` runs run_caba9c4851a2, run_b1c4c3d98809 and run_8af75eb3a172 were re-analysed identically for Claim 1; no new data were needed for them. Total spend: $194.9+1483.4+292.9=1971.1$ of 2000 credits.

## Predictions

5. **Prediction:** 100 kivs staggered by $\ge1$ beat (so a pickup at a station has followers mid-crossing it, as in [G03-P07]) on the same all-60 `stack25` ring will have lap $24.9$--$25.0$ beats, not $24.68$, because pickup slowing will then offset deposit speeding.
6. **Prediction:** Lap shortening scales with deposits per lap $\times$ remaining fraction $\times(\Phi(N)-\Phi(N+1))/\bar\Phi$: on a ring filled to a different uniform level $N_0$, first-lap lap will be $25-98\times0.39\times[\Phi(N_0)-\Phi(N_0+1)]/\Phi(N_0)$ beats (e.g. $\approx24.90$ at $N_0=30$, $\approx24.80$ at $N_0=10$), whereas a no-pickup control (empty ring) will give exactly $25$ beats.
