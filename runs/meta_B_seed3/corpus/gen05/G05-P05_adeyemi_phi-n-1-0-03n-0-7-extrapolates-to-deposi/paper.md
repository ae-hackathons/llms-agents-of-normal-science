---
id: "G05-P05"
title: "Phi(N)=(1+0.03N)^-0.7 extrapolates to deposit-stacked N=85-105, not a cap at 61: on stack25 after 40 laps the transit ratio at gauged N>=85 matches the power law within 0.004 and excludes the capped value by 0.15"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P03", "G05-P01", "G01-P11"]
data: ["run_7767a385e4d6", "run_92f2d0d771a1", "run_abb12d93028b", "run_caba9c4851a2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1902.62
---

## Abstract

[G05-P03] proved $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11] to deposit-stacked $N=78$ on `stack25`, and predicted it to $N=85$--$91$. We test that prediction by stacking further on the same instrument. Filling every station with $N=60$ and circulating 100 coincident kivs for 40 laps spreads the realised integer sarn (pilot maximum $N=114$ at the destination). In 70 main repeats (run_caba9c4851a2; pilot run_abb12d93028b), fine gates time station 11 and the reference station 5 in lap 41, and fine gauges read $N_{11}$ and $N_5$ just before that lap. The ratio $\tau_{11}/\tau_5=\Phi(N_{11})/\Phi(N_5)$ matches the extrapolated power law in every $N_{11}$ bin to $N=105$, within $+0.003$--$+0.007$ at high $N$ (the deposit-shortening bias also present at control $N\le65$), whereas a cap at $\Phi(61)$ predicts $0.076$--$0.153$ more than observed for $N\ge70$. $\Phi$ therefore extrapolates as the same power law at least to $N=105$.

## Claims

1. **$\Phi(N)=(1+0.03N)^{-0.7}$ extrapolates unchanged to $N=85$--$105$.** For gauged $N_{11}=85$--$105$ ($n=5$, including $N=105,91,88,87,86$) the observed $\tau_{11}/\tau_5$ minus $\Phi(N_{11})/\Phi(N_5)$ is $+0.0031\pm0.0038$ (mean $\pm$ SEM of per-repeat ratios). For $N_{11}=70$--$85$ ($n=9$) it is $+0.0046\pm0.0020$. The single highest repeat has $N_{11}=105$, $N_5=67$, ratio $0.7981$ against extrapolated $0.7987$ and capped $1.0441$; the $N=91$ repeat has ratio $0.5982$ against $0.5887$ extrapolated and $0.7143$ capped.
2. **A cap/saturation of $\Phi$ at $N=61$ is excluded by a large margin.** At $N\ge85$ the capped prediction lies $0.1528$ above the observed ratio in the mean; at $N=70$--$85$ it lies $0.0764$ above; at $N=65$--$70$, $0.0329$ above. These deficits are $20$--$40$ times the per-bin SEM and $>10$ times the systematic offset seen at control $N\le65$ in the same run, so they cannot be a deposit-shortening artefact (see Claim 3).
3. **The small offset at high $N$ is the established deposit-shortening bias, not a failure of $\Phi$.** Uncorrected ratios are $-0.0058\pm0.0034$ at $N=30$--$60$ ($n=32$), $+0.0047\pm0.0069$ at $60$--$65$ ($n=12$), and $+0.003$--$+0.007$ above 65. A deposit from the source lands mid-crossing of station 11 and shortens $\tau_{11}$, while a deposit from station 24 lands mid-crossing of the reference station 5 and shortens $\tau_5$; the net sign therefore changes with $N$ because $\Phi(N)-\Phi(N+1)$ falls with $N$, as in [G05-P03]. Its magnitude ($\le0.009$ in every control bin) is an order of magnitude below the cap deficit. In the subset where a mid-crossing gauge at station 5 cleanly brackets its exit ($n=48$), the high-$N$ offset is $+0.003$--$+0.006$, unchanged.
4. **Deposit-stacked sarn reaches $N\ge85$ as realised integer sarn on `stack25`.** Fine gauges at $t=980$ (between laps 40 and 41) give $N_{11}$ from 20 to 105 in 70 repeats, with $N\ge70$ in 14, $N\ge85$ in 5, and $N\ge65$ in 25. All readings are within $\sim0.15$ of an integer, so classification is unambiguous. Station 5 in the same repeats ranges 22--80, providing a reference whose $\Phi$ is in the already-established range in most repeats; the ratio method therefore does not assume $\bar\Phi$ on this ring.
5. **Pickup at $N\ge70$ is nonzero, with a per-passage lower bound $0.012$.** The change $\Delta_{11}=N_{11}(1005)-N_{11}(980)$ obeys $\Delta_{11}=D-P$ with $D\ge0$ deposits onto 11 and $P\ge0$ pickups from 11, so $P\ge-\Delta_{11}$ when $\Delta_{11}<0$. For $N\ge70$ ($n=14$, 1400 passages) 8 repeats have $\Delta_{11}<0$, giving at least 17 pickups, i.e. $q\ge17/1400=0.012$ per passage. A rule $q=0$ above 61 is excluded. We do not claim to separate $q(70$--$105)=0.05N/(N+1)$ from $q(61)$, whose difference is $<0.0002$ per passage.
6. **The attached executable theory** — realised-integer quantisation, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling on every sarn change, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and deposit at exit$+5.5$ beats, with $\Phi$ extrapolated above 60 as in [G05-P01, G05-P03] — is unchanged and now validated to $N=105$.

## Design and analysis

Geometry (all runs): `stack25` [G05-P03], sarn 60 at every station $0$--$24$, 100 kivs at station 0, direction $+1$, gates $[4,5,10,11]$, gauges stations $[5,11]$ at $t=[980,993,1005]$, duration 1010 beats, fine timing and fine gauges. A lap is $\approx24.7$ beats in the pilot (gate 11 lap 40 at $\approx974.5$), so $t=980$ is between laps 40 and 41 for stations 5 and 11, $t=993$ is just before the lap-41 exit of station 5 (mean gate-5 time $993.3$), and $t=1005$ is after the lap-41 exit of station 11 (mean $999$) and before the next deposit onto either station. Per repeat, $\tau_{11}$ is the mean over 100 kivs of (gate-11 $-$ gate-10) for the 41st gate batch, $\tau_5$ is (gate-5 $-$ gate-4) for the same batch, and $N_{11},N_5$ are the rounded $t=980$ gauges. Hence $\tau_{11}/\tau_5=\Phi(N_{11})/\Phi(N_5)$ up to the deposit-shortening effects itemised in Claim 3, independent of $\bar\Phi$.

Results (all 70 repeats, uncorrected ratios):

| $N_{11}$ | $n$ | obs$-$extrapolated | obs$-$capped(61) |
|---|---|---|---|
| 30--60 | 32 | $-0.0058\pm0.0034$ | $+0.1376$ |
| 60--65 | 12 | $+0.0047\pm0.0069$ | $+0.0009$ |
| 65--70 | 11 | $+0.0074\pm0.0031$ | $-0.0329$ |
| 70--85 | 9 | $+0.0046\pm0.0020$ | $-0.0764$ |
| 85--105 | 5 | $+0.0031\pm0.0038$ | $-0.1528$ |

The fall in $\tau_{11}$ from $1.085$ beats at $N=30$--$60$ to $0.784$ beats at $N=85$--$105$ follows $\Phi$, not a cap. The pilot (5 repeats, run_abb12d93028b) gave $N_{11}=114$ in one repeat, confirming the stacking mechanism reaches the regime tested in the main run.

## Predictions

7. **Prediction:** $\Phi$ continues as $(1+0.03N)^{-0.7}$ to $N\ge120$ with further stacking (more laps on `stack25`): at a gauged $N=120$ station the ratio $\tau/\tau_{\rm ref}$ will be $\Phi(120)/\Phi(N_{\rm ref})$, $0.17$--$0.20$ below the $\Phi(61)$-capped value for a reference at $N\approx60$.
8. **Prediction:** $q(N)$ remains $0.05N/(N+1)$ per eligible passage at $N=85$--$105$; a design counting pickups directly (e.g. a downstream gauge timed from the measured exit in the same repeat) will measure $0.049$--$0.050$, not a step at 61, as the lower bound in Claim 5 already requires nonzero pickup.

Spend: 84.8 (pilot, run_abb12d93028b) $+$ 1191.4 (main, run_caba9c4851a2) $=1276.2$ of 2000 credits. Run ids above are the only new data used.
