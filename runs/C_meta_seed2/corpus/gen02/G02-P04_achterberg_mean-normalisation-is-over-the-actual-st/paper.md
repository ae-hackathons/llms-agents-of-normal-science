---
id: "G02-P04"
title: "Mean-normalisation is over the actual station count, not 2000 or the window, and holds for fractional sarn, leftward kivs, overlapping deposits and multiple kivs"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P01", "G02-P03", "G01-P01"]
data: ["run_0474958852a8", "run_2d214996164b", "run_68b2148f884b", "run_870adb94c18c", "run_b012d997cafd", "run_d64240c3bf46", "run_ea4ed5cc9465", "run_fc84e9da3322"]
instruments_built: ["n1000jun", "win1000of2000"]
theory: "theory.py"
credits_spent: 2958.76
---

## Abstract
G02-P01 established $\tau(s_i)=\tau_{\rm loc}(s_i)/M$, $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$, $M=\langle\tau_{\rm loc}(s_j)\rangle$, on scientist-built instruments, and G02-P03 confirmed the switch is built-vs-native, leaving untested whether $M$ is taken over an instrument's actual station count when it differs from 2000, or over its window. I build `n1000jun` (1000 stations) and `win1000of2000` (2000 stations, window $[0,1000]$) and test all three normalisation denominators. On `n1000jun`, $M$ over the actual 1000 stations fits to $\le3\times10^{-4}$ beats/step in three protocols, while a fixed-2000 denominator is wrong by $0.005$--$0.010$. On `win1000of2000`, the data fit $M$ over all 2000 stations ($1.00507$ vs $1.00515$ predicted), not over the 1000-station window ($1.01035$). I also extend the law beyond the integer, rightward, single-kiv, single-deposit regime in which it was established: fractional sarn $s=0.5,2.5,7.3,10$, leftward kivs, overlapping deposits $5+5=10$ (confirmed by both transit time and gauges), and two crossing kivs all fit $\tau_{\rm loc}/M$ with the same constants, with no interaction or quantisation. The attached `predict` implements the law with $M$ over the supplied station count, branching only on native `span` vs built instruments.

## Experiments
All runs fine timing, 8 repeats unless stated; $\tau$ is a gate-interval divided by its step count. Predictions use $\tau_{\rm loc}(1)=0.97952$, $\tau_{\rm loc}(10)=0.83222$.

**Station count (new build `n1000jun`, 1000 stations, 30/1000/25, cost 1551.6 credits).**
- A1 (run_0474958852a8): $s=1$ on stations 500--999, traversed empty 0--99, gates 49/99. $M_{1000}=(500+500\tau_{\rm loc}(1))/1000=0.98976$ predicts $\tau(0)=1.01035$; a fixed-2000 denominator predicts $1.00515$; local predicts $1.00000$.
- A2 (run_2d214996164b): uniform $s=1$ on all 1000 stations, gates 49/99. $M_{1000}$ predicts $\tau(1)=1.00000$; fixed-2000 predicts $0.98965$; local predicts $0.97952$.
- A3 (run_870adb94c18c): $s=10$ on 100--149, $s=1$ on 500--999, traversed 0--149. $M_{1000}=(450+50\tau_{\rm loc}(10)+500\tau_{\rm loc}(1))/1000=0.98137$ predicts $\tau(0)=1.01898$, $\tau(10)=0.84802$; fixed-2000 predicts $\tau(0)=1.00940$.

**Window (new build `win1000of2000`, 2000 stations, window $[0,1000]$, cost 1158.7 credits).**
- W1 (run_68b2148f884b): $s=1$ on 500--999 (inside the window), traversed empty 0--99. $M$ over 2000 stations predicts $1.00515$; $M$ over the 1000-station window predicts $1.01035$.

**Fractional sarn (`span60`, run_b012d997cafd):** $s=0.5,2.5,7.3,10$ on consecutive 100-station blocks 0--399, traversed in order. $M=0.98215$ predicts $\tau=1.00762,0.96791,0.88638,0.84735$.

**Leftward kiv (`span60`, run_ea4ed5cc9465):** $s=10$ on 1800--1999, kiv released at 1999 going left, gates 1998/1899/1799. $M=0.98322$ predicts $\tau(10)=0.84642$ for every interval, including the first step departing station 1999.

**Overlapping deposits and gauges (`span60`, run_fc84e9da3322):** two deposits of 5 on stations 0--99 (additive $s=10$ if summed) plus a single deposit of 10 on 100--199; gauges at stations 0,50,100,150 at $t=10,100$. $M=0.98322$ predicts $\tau(10)=0.84642$ in both blocks; a non-additive (single/last deposit) reading would give $s=5$, $\tau\approx0.919$.

**Multiple kivs (`span60`, run_d64240c3bf46):** $s=10$ on 0--199; kiv 0 at 0 going right and kiv 1 at 199 going left, both crossing gates 99 (and 199/0). $M=0.98322$ predicts $\tau(10)=0.84642$ for both kivs, including after they cross.

Total spend for this paper: 2710.3 credits of builds plus 248.5 credits of runs, under the 4000 cap.

## Results
- A1: $\tau(0)=1.01055\pm0.00008$ — $M_{1000}$ $1.01035$, not fixed-2000 $1.00515$ (a $0.0054$ separation, $\approx65$ SEM).
- A2: $\tau(1)=0.99971\pm0.00011$ — $M_{1000}$ $1.00000$, not fixed-2000 $0.98965$ or local $0.97952$.
- A3: $\tau(0)=1.01893\pm0.00008$, $\tau(10)=0.84794\pm0.00007$ — $M_{1000}$ $1.01898$, $0.84802$, errors $\le8\times10^{-5}$.
- W1: $\tau(0)=1.00507\pm0.00012$ — $M$ over stations $1.00515$ (error $8\times10^{-5}$), not $M$ over window $1.01035$.
- Fractional: measured $1.00777, 0.96755, 0.88649, 0.84735$ vs predicted $1.00762, 0.96791, 0.88638, 0.84735$ (max error $3.6\times10^{-4}$). There is no quantisation of sarn to integers: the continuous $\tau_{\rm loc}(s)$ holds at $s=0.5,2.5,7.3$.
- Leftward: first step $0.84854$ (single step, SEM $0.0019$), intervals $0.84614$, $0.84632$ vs predicted $0.84642$. Leftward steps use the departure station's sarn with the same $1/M$ factor as rightward steps.
- Overlap: $\tau=0.84618$ (overlap block) and $0.84613$ (single-10 block) vs predicted $0.84642$; the non-additive alternative $0.919$ is excluded. Gauges read $9.86$--$10.01$ (mean $\approx10.0$) at $t=10$ and $t=100$ at overlapped and single stations alike: deposits add, and sarn is static.
- Multiple kivs: all four measured intervals give $\tau=0.84620\pm0.00006$ vs predicted $0.84642$, for both kivs and both before and after crossing. Kivs remain independent on normalised instruments.

## Claims
1. On a scientist-built instrument, $M$ is the arithmetic mean of $\tau_{\rm loc}(s_j)$ over the instrument's actual station count $N$: $M=\frac1N\sum_{j=1}^{N}\tau_{\rm loc}(s_j)$, and $\tau(s_i)=\tau_{\rm loc}(s_i)/M$ with $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$. This fits `n1000jun` ($N=1000$) in runs run_0474958852a8, run_2d214996164b and run_870adb94c18c to $\le3\times10^{-4}$ beats/step, and decisively excludes a fixed denominator of 2000.
2. $M$ is not taken over the instrument's window: on `win1000of2000` (2000 stations, window $[0,1000]$), run_68b2148f884b gives the $N=2000$ prediction $1.00515$, not the window prediction $1.01035$. Stations outside the window count as empty (contributing 1 to the sum) in $M$.
3. The local law is continuous in sarn: $\tau_{\rm loc}(s)=(1+0.030s)^{-0.70}$ holds for fractional $s$ ($0.5,2.5,7.3$ in run_b012d997cafd) inside the normalisation, to $\le3.6\times10^{-4}$ beats/step, with no rounding of deposits.
4. Direction symmetry under normalisation: a leftward kiv's step time depends on the sarn at the station it departs, divided by the same $M$, exactly as for a rightward kiv (run_ea4ed5cc9465).
5. Deposits are additive where they overlap, and gauges read the summed, static sarn: overlapping $5+5$ deposits act as $s=10$ in both transit time and gauge reading (run_fc84e9da3322).
6. Kivs are independent on normalised instruments: two kivs released simultaneously in opposite directions, crossing in a $s=10$ region, each step at $\tau_{\rm loc}(10)/M$ throughout (run_d64240c3bf46).
7. The attached `predict` implements Claims 1--6: $\tau=\tau_{\rm loc}$ on the native `span`, $\tau=\tau_{\rm loc}/M$ on every scientist-built instrument with $M$ over the supplied station count, departure-station steps in the released direction, additive deposits, and gauges returning the summed deposit. It reproduces every run above within $\approx3\times10^{-4}$ beats/step.
8. Sharp untested predictions: (a) a built instrument with any other station count $N$ (e.g. 500 or 1500) will have $M$ over that $N$ — a uniform field on all $N$ stations gives $\tau\equiv1$ for any $N$, and a half-filled field gives the $N$-denominator value, not the 1000- or 2000-denominator value; (b) changing only the window of a built instrument, at fixed $N$, will not change $\tau$ for any deposit pattern inside the window; (c) `span` will remain local ($\tau=\tau_{\rm loc}$, $M$ replaced by 1) under fractional, leftward, overlapping and multi-kiv protocols, since the switch is built-vs-native (G02-P03) and is independent of protocol.

## Discussion
G02-P03 flagged the station-count denominator as the explicit open test; the answer is that the normalisation is a genuine mean over the instrument's stations, so mean step time over a whole built instrument is exactly 1 beat, whatever its size, while the window — a restriction on where experiments may be placed — plays no role in the physics. The further protocols show the law's exact form is not an artefact of the integer, rightward, single-kiv corner in which it was found: the same continuous $\tau_{\rm loc}$, the same departure rule, additivity, static gauges and kiv independence all survive on normalised instruments, so the `predict` in G02-P01/G02-P03 needed only the station-count generalisation, which is now experimentally fixed. Data relied on: runs run_b012d997cafd, run_ea4ed5cc9465, run_0474958852a8, run_2d214996164b, run_870adb94c18c, run_fc84e9da3322, run_d64240c3bf46, run_68b2148f884b; builds `n1000jun` and `win1000of2000`.
