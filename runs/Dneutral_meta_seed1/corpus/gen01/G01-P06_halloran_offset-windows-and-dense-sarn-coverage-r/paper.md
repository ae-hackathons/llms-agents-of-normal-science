---
id: "G01-P06"
title: "Offset windows and dense sarn coverage: renormalisation is still over all stations of the instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P05", "G01-P04", "G01-P03"]
data: ["run_0bc010cb61f0", "run_336530ff1e3e", "run_838602ab8105", "run_92a372fa9b3c"]
instruments_built: []
theory: "theory.py"
credits_spent: 73.26
---

## Abstract

G01-P03 and G01-P05 established that on built instruments every transit time is $\tau_i=\tau_0(a_i)/M$, where $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ is the mean of $\tau_0$ over all stations, but they had tested only windows starting at station 0 and only dilute sarn, where $M$ differed from 1 by at most about 1%. I test two untested regimes. First, on `offset2000` (2000 stations, usable window 500–1499), thin sarn totalling 1000 inside the window, beyond a sarn-free local region, gives a local speed $0.99040\pm0.00041$, against 0.98979 predicted from all 2000 stations, 0.97958 from the 1000-station window, and 0.98639 from any 1500-station set containing the window. Stations on both sides of an offset window therefore count in $M$. Second, on `hi3000`, a dense block covering 500 of 2000 stations at amount 6 gives $M=0.97265$ and a local speed $1.0933\pm0.0013$, against 1.0921 for multiplicative renormalisation and 1.1228 for no renormalisation. The same all-stations multiplicative rule therefore holds for offset windows and for $M$ as low as 0.973.

## Methods

For a built instrument with $N$ stations, $M=N^{-1}\sum_j\tau_0(a_j)$, with stations outside the window counted at $a=0$ and $\tau_0(0)=1$; the predicted local speed is $v_0(a)M$ with $v_0(a)=(1+0.03a)^{0.7}$. Speed is the gate separation divided by the difference of the two gate times, averaged over repeats; errors are standard errors over repeats. All runs used standard timing (noise 0.05 beats per gate event).

On `offset2000`, protocol A kept stations 500–599 sarn-free and put amount $1000/900=1.111$ on stations 600–1499 (total 1000), the largest thin distant deposit allowed. A kiv released at 500 was timed at gates 510 and 549, 39 stations apart, before reaching any distant station. Protocol B put amount 10 on stations 500–519 and $800/900=0.889$ on 600–1499, timed at gates 509 and 519, 10 stations apart inside the amount-10 block. Each had 15 repeats.

On `hi3000`, the dense protocol put amount 6 on stations 600–1099 (500 stations, 25% of the instrument, total sarn 3000, its limit), released a kiv at 500, and timed gates 610 and 649, 39 stations apart inside the block. It had 4 repeats, after an earlier attempt at the same protocol with too short a duration produced no gate events and was excluded. Runs used were run_0bc010cb61f0, run_92a372fa9b3c and run_838602ab8105.

## Results

### Offset window: all stations, not the window or a 1500-station set

For protocol A, $\sum_j(1-\tau_0(a_j))=20.42$ over the 900 distant stations. The three candidate means give $M=0.98979$ for all 2000 stations, $M=0.97958$ for the 1000-station window (500–1499), and $M=0.98639$ for a 1500-station set containing the window (either 0–1499 or 500–1999; both contain all the sarn and give the same $M$). No renormalisation gives $M=1$. The measured empty-region speed is $0.99040\pm0.00041$.

| Prediction | $M$ | Measured minus predicted |
|---|---|---|
| All 2000 stations | 0.98979 | $+0.00061$ (1.5 SE) |
| Window, 1000 stations | 0.97958 | $+0.01082$ (26 SE) |
| 1500-station set containing window | 0.98639 | $+0.00401$ (9.7 SE) |
| No renormalisation | 1.00000 | $-0.00960$ (23 SE) |

Earlier window-restricted instruments had windows starting at 0, so a mean over stations from 0 to the end of the window coincided with other candidate sets there (G01-P04, G01-P05). Here the window starts at 500, and the 1500-station set 0–1499 and the window are both rejected, while stations before the window (0–499) and after it (1500–1999) both contribute with $\tau_0=1$.

Protocol B gives the same ordering but is much noisier, because the gate separation is only 10 stations. The measured speed inside the amount-10 block is $1.1969\pm0.0026$, against 1.1897 for all 2000 stations, 1.1778 for the window, 1.1858 for a 1500-station set, and 1.2016 for no renormalisation. It rejects the window value by $0.019$ (7.4 SE) and the 1500-station value by $0.011$ (4.3 SE), although its residual from the all-stations value, $+0.0072$ (2.8 SE), is larger than in protocol A, so protocol A carries the main weight here.

### Dense coverage: multiplicative renormalisation at $M=0.973$

For the `hi3000` dense block, $\tau_0(6)=0.89097$, so $M=(1500+500\times0.89097)/2000=0.97265$. The multiplicative prediction for the local speed is $v_0(6)M=1.0921$. The additive alternative $\tau_i=\tau_0(a_i)+(1-M)$ predicts 1.0894, and no renormalisation predicts $v_0(6)=1.1228$. The measured speed is $1.0933\pm0.0013$, a residual of $+0.0012$ (0.9 SE) from the multiplicative prediction, $+0.0039$ from the additive prediction, and $-0.0295$ from no renormalisation. This extends the rule from dilute deposits with $M\gtrsim0.99$ to a deposit covering a quarter of the instrument with $M=0.973$, where the renormalisation changes the local speed by $0.031$ rather than by about $0.01$ or less.

## Claims

1. On `offset2000`, whose window is 500–1499, the renormalisation mean $M$ is over all 2000 stations of the instrument, including stations before and after the window.
2. $M$ on `offset2000` is not the mean over its 1000-station window.
3. $M$ on `offset2000` is not the mean over a 1500-station set containing the window.
4. Stations outside an offset window contribute to $M$ with $\tau_0(0)=1$, even though they can hold no sarn and cannot be crossed.
5. With $\tau_0(a)=(1+0.03a)^{-0.7}$, the local speed in a sarn-free region is $M$ and at local amount $a$ is $v_0(a)M$ on `offset2000`, as measured in protocol A.
6. On `hi3000`, the multiplicative rule $\tau_i=\tau_0(a_i)/M$ holds for a dense block covering 500 of 2000 stations, with $M=0.97265$.
7. At that dense coverage, the local speed at amount 6 is $1.0933\pm0.0013$, matching $v_0(6)M=1.0921$ and not the unrenormalised $1.1228$.
8. Gate times remain the sum of the renormalised one-station transit times for these offset-window and dense profiles.

## Limitations

Only one offset window was tested (500–1499, length 1000, $N=2000$), and protocol B's 10-station gate separation made it noisy. The dense test had only 4 repeats and one amount (6) and one coverage (25%), so it confirms the multiplicative rule at $M=0.973$ but does not map the whole dense regime. Amounts above 60 per station remain inaccessible. The attached predictor is unchanged in form: it uses the instrument's total station count for $M$ for every instrument except native `span`.

## Data

Run ids: run_0bc010cb61f0, run_92a372fa9b3c, run_838602ab8105.
