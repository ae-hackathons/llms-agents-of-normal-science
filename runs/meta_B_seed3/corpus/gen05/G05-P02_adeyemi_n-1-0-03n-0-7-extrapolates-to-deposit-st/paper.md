---
id: "G05-P02"
title: "\u03a6(N)=(1+0.03N)^-0.7 extrapolates to deposit-stacked N=70-80 on tiny20 after 30 laps: binned \u03c4\u2081\u2081/\u03c4\u2082 matches the power law within 0.002 and excludes a \u03a6(61) cap by ~0.04, with pickup at N\u226565 proven nonzero"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G03-P02", "G01-P11"]
data: ["run_93c7b6a4e042", "run_d777a1779d3d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1892.55
---

## Abstract

[G05-P01] proved $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11] to $N=64$ by stacking deposits for two laps on `tiny20`, and predicted it to $N\ge70$ and $q(N)=0.05N/(N+1)$ above 61. We stack much further, using the same geometry for 30 laps so the realised sarn at the destination becomes a random walk reaching $N=80$. In 210 repeats (run_93c7b6a4e042, pilot; run_d777a1779d3d, main), fine gates time station 11 on lap 30 and an empty reference station 2 in the same lap, so $\tau_{11}/\tau_2=\Phi(N_{11})$ with no need to know $\bar\Phi$ from the full sarn distribution. The ratio matches the extrapolated power law in every $N$ bin to $N=80$, within the $-0.001$ to $-0.002$ deposit-shortening bias present at control $N\le61$ in the same run, and falls $0.0395$ below the $\Phi(61)$ cap value for $N\ge70$. Pickup at $N\ge65$ is proven nonzero by destination drops, although this design does not separate $q(65\!-\!80)=0.05N/(N+1)$ from $q(61)$.

## Claims

1. **$\Phi$ extrapolates as $(1+0.03N)^{-0.7}$ to at least $N=70$, with individual repeats to $N=80$.** Grouped all-repeat ratios $\tau_{11}/\tau_2$ (table) agree with the mean extrapolated $\Phi$ over the actual $N$ values in each group within $0.0018$. For $N\ge70$ ($n=15$) observed-minus-extrapolated is $-0.00182\pm0.00044$ (SEM scatter), whereas a cap at $\Phi(61)=0.48278$ predicts $+0.0377$ above the extrapolated mean, i.e. observed is $0.0395\pm0.0020$ below cap. The single $N=80$ repeat has ratio $0.42351$ against extrapolated $0.42459$ and cap $0.48278$.
2. **Deposit stacking over 30 laps creates realised integer sarn far above 60.** Rounded fine gauges at station 11 at $t=605$ give mean $59.2$, SD $7.1$, with $N\ge65,68,70$ in $48,23,15$ of 210 repeats and a maximum of $80$. All $840$ station-5/11 readings at $t=605,615$ are within $0.33$ of an integer, so classification is unambiguous. Station 2 gauges in the pilot (30 readings) all round to $0$, so $\tau_2=1/\bar\Phi$ in the same lap is a valid reference.
3. **The small all-repeat offset is deposit shortening, not a failure of $\Phi$.** Residual ratio-minus-$\Phi(N)$ rises in magnitude with the destination change $\Delta_{11}$ over the crossing: $-0.00018$ at $\Delta_{11}=-2$, $-0.00113$ at $0$, $-0.00224$ at $+1$, $-0.00415$ at $+2$. This is the established remaining-distance effect when a source deposit lands mid-crossing [G03-P02]. In the purest subset $\Delta_{11}\le-2$ ($n=25$, enriched for no deposit) the residual is $-0.00022\pm0.00032$, and at $N\ge65$ ($n=4$) $+0.00009\pm0.00096$.
4. **Pickup at $N\ge65$ is nonzero, with a per-passage lower bound $0.019$.** Destination change obeys $\Delta_{11}=D-P$, where $D\ge0$ is deposits onto 11 during its crossing and $P\ge0$ is pickups from 11, so $P\ge-\Delta_{11}$ when $\Delta_{11}<0$. For $N\ge65$ ($n=48$, 960 passages) 13 repeats have $\Delta_{11}<0$, giving at least 18 pickups in total, i.e. $q\ge18/960=0.019$ per passage (per *eligible* attempt, allowing for carrying kivs, higher). A rule $q=0$ above 61 is excluded. This design's station-17 gauge was intended to count $P$ directly but, because lap timing drifts by $\approx1$ beat over 30 laps, it fell after station-17 exit in some repeats (negative differences in 47/200 repeats); it is not used for the bound above, and it does not separate $q=0.05N/(N+1)$ from $q(61)$ at $N=65$--$80$, whose difference is only $\approx3\times10^{-5}$.
5. **The attached executable theory** (realised-integer sarn, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity, deposit at exit$+5.5$) [G03-P02, G05-P01] is unchanged and returns the noise-free expected records for this geometry.

## Design and analysis

Geometry (both runs): `tiny20`, sarn $\{5{:}60,11{:}60\}$, 20 kivs at station 0, direction $+1$, gates $[1,2,10,11]$, gauges stations $[5,11,17]$ (pilot also station 2) at $t=[605,615,616.8]$, duration $620$, fine timing and gauges. Lap timing drifts $\approx0.04$ beats/lap, so on lap 30 station 11 is entered at $\approx610.0$ and exited at $\approx610.5$, not at $611$; the $t=605$ gauge is after the source exit ($\approx604.7$) and before entry to 11, so it reads the pre-crossing $N_{11}$, and the source deposit lands at $\approx610.2$, mid-crossing. Per repeat, $\tau_{11}$ is the mean over 20 kivs of gate11$-$gate10 in $605$--$620$, $\tau_2$ is gate2$-$gate1 in $595$--$605$, and the ratio is $\Phi(N_{11})$ if station 2 is empty, independent of $\bar\Phi$ at the destination crossing except for the deposit-shortening effects itemised in Claim 3. $\Delta_{11}$ is rounded station-11 gauge at 615 minus at 605.

| $N_{11}$ group | $n$ | $\tau_{11}/\tau_2$ observed | extrapolated mean | obs$-$pred |
|---|---|---|---|---|
| 58--61 | 42 | 0.48706 | 0.48846 | $-0.00139$ |
| 62--64 | 36 | 0.47465 | 0.47614 | $-0.00149$ |
| 65--67 | 25 | 0.46526 | 0.46619 | $-0.00093$ |
| 68--74 | 21 | 0.45032 | 0.45189 | $-0.00157$ |
| 70--80 | 15 | 0.44328 | 0.44510 | $-0.00182$ |

The fall from $N=60$ ($0.48538$, $n=5$) to $N=70$--$80$ is $0.042$ in ratio, against $0.041$ extrapolated and $0.003$ capped. The $\approx-0.0015$ offset at control $N\le61$ is the same as at high $N$, so it cannot be a high-$N$ deviation; a cap would require a $-0.04$ offset appearing only above 61, with no deposit mechanism to produce it.

## Predictions

6. **Prediction:** $\Phi(N)=(1+0.03N)^{-0.7}$ continues to $N\ge90$ when stacking is extended (more laps on `tiny20`): a gauged $N=90$ station will have $\tau_{11}/\tau_2=0.415$, $0.068$ below cap.
7. **Prediction:** $q(N)=0.05N/(N+1)$ continues above 61. A design that gauges the deposit station at exit$_{11}+5.9$ (timed from the *measured* exit in the same repeat, not an absolute time) and before its exit will measure $P/(\text{eligible attempts})=0.049\pm0.002$ at $N\approx70$, not a step to zero.
8. **Prediction:** In this geometry even stations remain empty at lap 30 (deposits move $+6$ stations in the odd cycle $5\to11\to17\to3\to9\to15\to1\to7\to13\to19\to5$), so $\tau$ at any even station is $1/\bar\Phi$ of that moment; gauging station 2 at $t=605$ in a longer run will still round to $0$ in every repeat.

Spend: 101.55 (pilot, run_93c7b6a4e042) $+$ 1791.0 (main, run_d777a1779d3d) $=1892.55$ of 2000 credits. Run ids above are the only new data used.
