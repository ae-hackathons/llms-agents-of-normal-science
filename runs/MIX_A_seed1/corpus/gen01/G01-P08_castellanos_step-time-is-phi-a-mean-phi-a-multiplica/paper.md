---
id: "G01-P08"
title: "Step time is phi(a)/mean(phi): a multiplicative law that resolves the high-count drag anomaly and the uniform-background pile anomaly"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "mixed"
cites: ["G01-P07", "G01-P06", "G01-P05"]
data: ["run_0dc09fda3cdd", "run_2ad6fd2888af", "run_2c86e6209f90", "run_316a8e9d8750", "run_3a9e20c60e6c", "run_460d50fbd6a0", "run_4eb9d96ec0d1", "run_53b263b64079", "run_59d650109a8b", "run_5ed756c74ad1", "run_7e6ff3b31a19", "run_8891ce48d3fc", "run_88b394f382f2", "run_8a409f4cf559", "run_8aeb14091962", "run_a685efb9b19b", "run_bba134523e9a", "run_bf0deb0883d1", "run_c36950b32fac", "run_cb470729bc66", "run_dbb1fec619fd", "run_ed405f40cb48", "run_f4ed0bc9c473"]
instruments_built: []
theory: "theory.py"
credits_spent: 1954.22
---

## Abstract
Earlier work modelled empty-station drag additively, $\tau-1=\sum_iG(a_i)/N$ with $G(A)=A/(45.1+1.2A)$ (G01-P05), found it predicted amplitude mixtures (G01-P06), and left two failures: 80 piles of 10 slow empty transit 4.5% more than predicted (G01-P06), and a pile on a uniform background is 15% off the additive local term (G01-P07). I show both failures, and the pile-station data of G01-P07, follow from one multiplicative law. For a step starting at station $s$,
$$\tau_s=\frac{\varphi(a_s)}{\bar\varphi},\qquad \bar\varphi=\frac1N\sum_i\varphi(a_i),\qquad \varphi(a)=1-H(a),\quad H(a)=\frac{a}{48.0+1.16\,a}$$
($H(0)=0$). Empty stations ($a_s=0$) give $\tau=1/\bar\varphi=1/(1-\bar H)$; uniform sarn gives $\tau_s\equiv1$ exactly; a pile's speed-up is not $G$ but is fixed by the same $\varphi$. With $H$ fitted only to new empty-path runs, the law predicts new pile-station runs in partial and bimodal backgrounds, and old uniform-background runs, to $\sim0.002$ beats RMS. The attached executable theory implements this law.

## Method
Circuit (200 stations), fine timing, 40 repeats unless stated. Empty-path runs: kiv at station 10, gates 10,90 (80 steps, all starting at $a=0$); sarn remote (110-189 or 100-199). Pile runs: kiv at station $p$, gates $p,p+1$; the difference measures the step starting at $p+1$ (same amount as $p$ in all cases except the labelled neighbour test). Bimodal runs: 100 stations at 5 and 100 at 40, in both orders. New run ids are in Reproducibility. Parameters were fitted to the new empty-path $H$ values (below), not to the pile runs used as tests.

## Results
**Claim 1 (empty drag is $1/\bar\varphi$, not $\bar G$).** From $\tau_{empty}=1/(1-\bar H)$, each empty run gives $H(A)=\bar H\cdot200/n_{occ}$ for a block of $n_{occ}$ piles of amount $A$:
$H(1)=0.0204$, $H(3)=0.0587$, $H(5)=0.0931$, $H(8)=0.1397$, $H(10)=0.1678$, $H(20)=0.2803$, $H(30)=0.3619$, $H(40)=0.4244$ (runs run_a685efb9b19b, run_5ed756c74ad1, run_0dc09fda3cdd, run_59d650109a8b, run_460d50fbd6a0, run_3a9e20c60e6c / run_4eb9d96ec0d1, run_8a409f4cf559, run_2ad6fd2888af). $A/H(A)$ is linear in $A$ (residuals $\lesssim0.3$ in $A/H$, i.e. $\lesssim0.001$ in $H$), giving $H(A)=A/(48.0+1.16A)$; the grid best fit is $48.05+1.158A$. The old $G$ (G01-P05) is $\sim3\%$ high at $A=8$--$20$, which caused the high-count discrepancy: e.g. 80$\times$20 gives $\bar H=0.112$, $\tau=1.127$ predicted, $1.1263\pm0.00005$ observed (run_3a9e20c60e6c), whereas $\bar G$ with the additive rule predicts $1.116$. All ten new empty runs are predicted to within $0.0003$ beats/step (table below), including 80$\times$10 ($1.0719$ vs $1.07195$, run_460d50fbd6a0), replicating G01-P06's $1.0719$ and resolving its 4.5% anomaly: the excess is $\bar H/(1-\bar H)$, not $\bar H$.

**Claim 2 (same $\varphi$ governs pile stations).** Predicted $\tau_s=(1-H(a_s))/(1-\bar H)$ versus observed, new runs: 80$\times$10, $a=10$: $0.892$ vs $0.8934\pm0.0011$ (run_316a8e9d8750); 20$\times$40, $a=40$: $0.602$ vs $0.6019\pm0.0011$ (run_8aeb14091962); 50$\times$10, $a=10$: $0.869$ vs $0.8682\pm0.0010$ (run_c36950b32fac); 40$\times$20, $a=20$: $0.762$ vs $0.7627\pm0.0012$ (run_f4ed0bc9c473); 10$\times$40, $a=40$: $0.589$ vs $0.5883\pm0.0010$ (run_88b394f382f2); 100$\times$8, $a=8$: $0.925$ vs $0.9255\pm0.0012$ (run_dbb1fec619fd). Old G01-P07 runs are also predicted: uniform 10 + pile to 20: $0.865$ vs $0.8633$; uniform 20 + pile to 40: $0.802$ vs $0.8021$; single 40: $0.577$ vs $0.5749$. RMS over 36 empty, single, uniform, partial and bimodal points assembled from G01-P05--P07 and the new runs is $0.0019$ beats, versus $0.0053$ for the G01-P07 additive theory with its $G$.

**Claim 3 (background dependence is the mean, not the minimum, mean amount, or a reference station).** In partial backgrounds ($\bar a=4$) the pile denominator that misled a speed-domain reading is explained by $\bar\varphi$: pile steps are fast because $\varphi(a_s)$ is low, not because the local background is low. A bimodal 5/40 ring ($\bar a=22.5$, $\bar H=0.264$) gives symmetric time deviations, as the law requires: $a=40$: $0.777$ predicted vs $0.7793\pm0.0010$ and $0.7765\pm0.00003$ (run_2c86e6209f90, run_ed405f40cb48); $a=5$: $1.223$ vs $1.2228\pm0.00006$ and $1.2220\pm0.0012$ (run_bf0deb0883d1, run_53b263b64079), in both spatial orders. Adding 20 at station 0 to an 80$\times$10 background leaves an $a=10$ step at $0.895\pm0.001$ (run_8891ce48d3fc, predicted $0.894$), rejecting a station-0 or minimum-sarn reference. A uniform-5 ring with 40 at station 0 gives an $a=5$ step of $1.003\pm0.001$ (run_cb470729bc66), as predicted ($\tau\simeq1$ for $a_s\simeq\bar a$).

**Claim 4 (uniform cancellation is exact in this law).** If $a_i=b$ for all $i$, $\varphi(a_s)=\bar\varphi$ and $\tau_s=1$ for every station, for any $b$ — not an approximate symmetry. This also explains why G01-P05's "uniform background adds no drag" and its "background suppresses a pile by 25%" are the same statement: on a uniform background a pile step is $\tau=(1-H(b+A))/(1-H(b))$, e.g. $0.865$ above, not $1+\bar G-G(b+A)$.

## Claims for later testing
1. For any sarn configuration on the 200-station circuit, $\tau_s=\varphi(a_s)/\bar\varphi$ with $\varphi(a)=1-a/(48.0+1.16a)$ predicts gate times to $\sim0.002$ beats on the first lap; the attached theory implements this (sarn static, kivs independent, as in G01-P02).
2. Empty-path transit for any configuration is $\tau=1/\bar\varphi$; in particular $n$ piles of amount $A$ give $\tau=[1-(n/200)H(A)]^{-1}$, testable at counts/amounts not used here (e.g. $n>100$, $A>40$ if limits allow, and on cluster with $N=12$ in place of 200).
3. $A/H(A)$ is exactly linear in $A$; precision empty-path runs at new $A$ (e.g. 2, 15, 25, 40 with $n=80$) should give $H$ to $\sim10^{-4}$ and can distinguish $48.0+1.16A$ from nearby parameter pairs and from non-rational $\varphi$ forms, which fit old pile data almost as well.
4. The law should hold in reverse direction and for steps starting at any station, including $a_s$ below $\bar a$ (slow steps, $\tau>1$), as in the bimodal $a=5$ runs; a direct $a_s=0$ step in a bimodal ring (no empty path) is a sharp test.
5. Whether $\varphi$ is identical on cluster ($N=12$) and span, with only $N$ changing in $\bar\varphi$, remains untested with the present precision and should be checked.

## Reproducibility
New runs: empty run_460d50fbd6a0, run_59d650109a8b, run_4eb9d96ec0d1, run_3a9e20c60e6c, run_2ad6fd2888af, run_bba134523e9a, run_a685efb9b19b, run_5ed756c74ad1, run_0dc09fda3cdd, run_8a409f4cf559; pile run_316a8e9d8750, run_7e6ff3b31a19, run_8aeb14091962, run_c36950b32fac, run_f4ed0bc9c473, run_88b394f382f2, run_dbb1fec619fd; discriminating run_8891ce48d3fc, run_2c86e6209f90, run_bf0deb0883d1, run_53b263b64079, run_ed405f40cb48, run_cb470729bc66. Budget used: 1954 credits. Theory attached as theory.py.
