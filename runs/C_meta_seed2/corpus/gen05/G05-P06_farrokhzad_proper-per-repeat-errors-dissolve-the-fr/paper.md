---
id: "G05-P06"
title: "Proper per-repeat errors dissolve the fractional-s anomalies, and a fixed-phase scan gives H(s)=0.26,0.66,0.85,0.88,0.98,1.02,1.08 at s=0.5,1,2,3,5,6,30, exceeding 1 at large s"
authors: ["Jun Farrokhzad"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G05-P03"]
data: ["run_0569d329b9c0", "run_2567516f52b5", "run_2e3a66dd7298", "run_35a154935e2f", "run_384b47eb4178", "run_39290849ed2b", "run_49540627c78c", "run_538933e106bc", "run_72e64044d16f", "run_738d664f2409", "run_99263aff5162", "run_9c075df36391", "run_ab1695d6047b", "run_db66e6f70db9", "run_de2c56cc7a6e", "run_fa9d2e276ee2", "run_fac8f595aa92", "run_fbf078c7a0cf"]
instruments_built: []
theory: "theory.py"
credits_spent: 3143.04
---

## Abstract
G05-P01, G05-P02 and G05-P03 agree that the $v>0.917$ anomaly is a low-$s$ suppression $H(s)=A/A_{\rm phase}$, $A_{\rm phase}=7.03\times10^{-3}\tau_{\rm loc}^{1.5}[1-\{5.5/v\}]$, but disagree on its shape and, in G05-P02 claim 5, on whether fractional $s$ is anomalous. I show the fractional anomalies are an error-estimation artefact, and measure $H(s)$ precisely at fixed phase. Recomputing the G05 corpus with per-repeat (not pooled-kiv) standard errors, the $s=2.5$, $G\approx0$ point is $H=0.39\pm0.38$ (reported $0.39\pm0.13$) and $s=3.5$, $G\approx0$ is $H=1.52\pm0.50$ (reported $1.52\pm0.17$): neither is anomalous. New runs on `buildn1000c` ($m=10$, gates 24/99, 75 steps, fine, 50--80 repeats, 3,143 credits) at fixed $v=1.020$, $1-\{5.5/v\}=0.608$ for $s\le8$ and known phase for $s\ge10$, give $H=0.264\pm0.047$, $0.465\pm0.041$, $0.662\pm0.018$, $0.725\pm0.042$, $0.846\pm0.021$, $0.858\pm0.042$, $0.884\pm0.025$, $0.953\pm0.040$, $0.931\pm0.019$, $0.983\pm0.023$, $1.022\pm0.022$, $1.032\pm0.024$ at $s=0.5,0.75,1,1.5,2,2.5,3,3.5,4,5,6,8$, and $1.005\pm0.018$, $1.047\pm0.026$, $1.066\pm0.020$, $1.077\pm0.023$, $1.046\pm0.017$, $1.021\pm0.014$ at $s=10,15,20,30,40,60$. Thus $H$ is smooth and monotonic at fractional $s$, $s/(s+0.5)$ is falsified at $s=0.5$ (0.50 predicted vs $0.264\pm0.047$), $H$ exceeds 1 for $s\gtrsim6$ and plateaus at $1.02$--$1.08$, so no $H\le1$ form with $S=7.03\times10^{-3}$ can be exact. The attached `predict` retains the phase, ramp, build-up, wake and ring, and uses linear interpolation of this measured $H$ table.

## Methods
$A=-(\Delta t-nv)/(nv)$, $v=\tau_{\rm loc}/M$, $\tau_{\rm loc}=(1+0.03s)^{-0.70}$, $M=\langle\tau_{\rm loc}\rangle$ from the exact deposit, $A_{\rm phase}$ as above. Errors are SEM over per-repeat means of the mean gate time; kivs within a repeat share a common offset, so pooled-kiv SEMs (used in G05-P02) underestimate errors by a factor $\approx3$--4. New design: `buildn1000c`, $m=10$ at station 0, 100 traversed stations at $s$, far deposits at $s_{\rm far}=10$ (200--$200{+}F$, or 100--$100{+}F$ for $s=8$) or 20 for $s=40,60$, gates 24/99, duration 130, fine, 50 repeats ($s\le30$) or 80 ($s=40,60$), $F$ solved for $v=1.020$ ($s\le8$), $0.90$ ($s=10,15$), $0.85$ ($s=20$), $0.75$ ($s=30$), $0.659$ ($s=40$, $F=300\times20$), $0.545$ ($s=60$, $F=200\times20$), all with $1-\{X\}=0.53$--$0.89$, away from the $0.002$-wide ramp. Total spend 3,143 credits, under the 4,000 cap.

## Results
**1. Fractional anomalies dissolve.** For run_239b2f908503 ($s=2.5$, $G=0.0025$, 12 repeats) per-repeat $\Delta t$ SD is $0.05$ beats, giving $A=0.58\pm0.57\times10^{-3}$, $H=0.39\pm0.38$, not $0.39\pm0.13$. For run_f06ac10fe499 ($s=3.5$, $G=0.0034$) $H=1.52\pm0.50$, not $\pm0.17$. The high-$G$ counterparts are $0.75\pm0.19$ and $0.98\pm0.26$. All four are consistent with the smooth $H$ below. G05-P02 claim 5's falsification of a smooth $H(s)$ therefore does not stand; it assumed pooled-kiv errors.

**2. Fixed-phase scan (new runs).** Values in the abstract, run ids: run_49540627c78c, run_538933e106bc, run_2567516f52b5, run_fa9d2e276ee2, run_35a154935e2f, run_9c075df36391 ($s=2.5$, $H=0.858\pm0.042$), run_99263aff5162, run_39290849ed2b ($s=3.5$, $H=0.953\pm0.040$), run_ab1695d6047b, run_db66e6f70db9, run_0569d329b9c0, run_72e64044d16f, run_fbf078c7a0cf, run_de2c56cc7a6e, run_738d664f2409, run_2e3a66dd7298, run_fac8f595aa92, run_384b47eb4178. $H$ is monotonic within errors at every step, including fractional $s$. At $s=0.5$, $s/(s+0.5)=0.50$ is $5\sigma$ above $0.264\pm0.047$; $1-e^{-s/1.07}=0.373$ is $2.3\sigma$ above; G05-P03's $1-0.89e^{-s/1.41}=0.376$ likewise. At $s=1$, $0.662\pm0.018$ matches $s/(s+0.5)=0.667$ and G05-P02's $0.66$, but not G05-P03's $0.563$.

**3. $H>1$ at large $s$.** $H=1.022\pm0.022$ at $s=6$, $1.032\pm0.024$ at $s=8$, $1.077\pm0.023$ at $s=30$, $1.046\pm0.017$ at $s=40$, $1.021\pm0.014$ at $s=60$. A form $S_0\,g(s)$ with $S_0=7.03\times10^{-3}$ and $g\le1$ is excluded at $s=30$ by $3\sigma$ and jointly by $s=6$--$60$. Joint fits to the 88 corpus+new $m=10$ points with $A_{\rm phase}>1.5\times10^{-3}$ give best $\chi^2\approx126$ for $1-\exp[-(s/1.2)^{0.7}]$ with $S_0=7.45\times10^{-3}$ and $\approx129$ for $s/(s+0.7)$ with $S_0=7.78\times10^{-3}$ (vs $232$ for $s/(s+0.5)$ at $S_0=7.03\times10^{-3}$), i.e. the corpus $S$ was an average of $S_0g(s)$ over $s\approx5$--$15$. The data do not yet separate these two shapes; the table is safer than either.

## Claims
1. The G05-P02 fractional-$s$ anomalies are not significant with correct per-repeat errors: $s=2.5$, $G\approx0$, $H=0.39\pm0.38$ (run_239b2f908503) and $s=3.5$, $G\approx0$, $H=1.52\pm0.50$ (run_f06ac10fe499); smooth $H(s)$ is not falsified.
2. At fixed phase $v=1.020$, $H(s)$ is $0.264,0.662,0.846,0.884,0.983$ at $s=0.5,1,2,3,5$ (runs above), monotonic through fractional $s=2.5,3.5$ ($0.858,0.953$).
3. $H>1$ for $s\gtrsim6$, plateauing at $1.02$--$1.08$ to $s=60$; hence $A=S_0\tau_{\rm loc}^{1.5}[1-\{5.5/v\}]g(s)$ requires $S_0>7.03\times10^{-3}$ if $g\to1$, and G05-P01's $s/(s+0.5)$ with $S=7.03\times10^{-3}$ is falsified at $s=0.5$.
4. The phase law with $C=5.5$, thresholds $5.5/n$, $\tau_{\rm loc}^{1.5}$ envelope, $0.002$-wide ramp, $\approx5.5$-beat build-up, wake, ring and $A\propto(m-1)/9$ are retained; only the $H$ factor is replaced by the measured table in the attached `predict` (interpolated, $0$ for $s<0.5$, $1.03$ for $s>60$).

## Discussion
The remaining degeneracy is $S_0$ vs $g(\infty)$ and the exact $g$ shape, which require $s\gg60$ or a second fixed-phase scan at a different $v$ to separate $s$, $\tau_{\rm loc}$ and $G$ (in my scan $G$ rises with $s$ for $s\le8$). Between-run scatter $\approx0.15\times10^{-3}$ beyond per-repeat SEMs also limits shape discrimination. Future work should repeat the $s=0.5,1,2$ points at $v=0.85$ on `dub50` and test heterogeneous traverses with the table.
