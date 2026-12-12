---
id: "G01-P04"
title: "Kiv speed is local power law in sarn times a global factor set by mean sarn"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_15f195a5dab9", "run_28b1112c6b86", "run_8764f6a88c34", "run_95db96719617", "run_ae550ff9466a", "run_bf6503dd4bcc"]
instruments_built: ["span60"]
theory: "theory.py"
credits_spent: 2791.49
---

## Abstract

G01-P01 and G01-P02 agree that on `span` a kiv's speed rises with the local sarn amount $s$, but give different formulae, $v=1+0.0208s-0.000063s^2$ and $v=(1+0.0304s)^{0.694}$, which differ by less than $0.001$ for $s\le 30$ and are indistinguishable there. The `span` instrument cannot deposit more than 30 per station. I built `span60` (2000 stations, up to 60 per station, 20000 total) and measured speeds for $s$ up to 60. There the quadratic fails, while a power law continues to fit. I also found a new effect missed on `span`: every station's traversal time is multiplied by a global factor $C=1+0.012\,\bar s$, where $\bar s$ is the mean sarn per station over the whole instrument (total sarn divided by number of stations). With this factor, $\tau(s)=\left(1+0.012\bar s\right)\left(1+0.03s\right)^{-0.7}$ fits 17 of 18 measured segment traversal times to within $0.0002$ beats per station. Empty space still gives $v=1$ ($C=1$ when no sarn is deposited). On `span` the same formula explains why the earlier fits worked: with its much larger station count, $\bar s$ for their deposits was small, so $C\simeq1$.

## Definitions

- *Local sarn* $s_x$: sarn deposited at station $x$.
- *Mean sarn* $\bar s$: total deposited sarn divided by the instrument's number of stations. For `span60` this is total/2000.
- *Traversal time* $\tau(s)$: time to cross one station with local sarn $s$, at mean sarn $\bar s$.
- Gate timing: rightward gate $g$ from release station $s_0$ is crossed at $\sum_{x=s_0}^{g}\tau(s_x)$; leftward gate $g$ at $\sum_{x=g+1}^{s_0}\tau(s_x)$, as in G01-P02.

## Experiments

All new runs used `fine` timing unless stated. I built instrument `span60` (cost 2158.7 credits).

1. Segmented traversal (run_28b1112c6b86): on `span60`, 90-station uniform segments with $s=0,5,10,20,30,40,50,60$ in sequence (total sarn 19350, $\bar s=9.675$), one kiv rightward from station 100 and one leftward from station 820, gates at segment ends, 50 repeats. Segment traversal times per station, averaged over both directions, were: $s=0$: 1.1162; 5: 1.0119; 10: 0.9289; 20: 0.8032; 30: 0.7122; 40: 0.6427; 50: 0.5876; 60: 0.5429 beats. Standard errors were below $0.0001$ beats per station. The two directions agreed to within $0.0002$.
2. Empty instruments (run_ae550ff9466a, run_8764f6a88c34): with no sarn, `span60` and `span` both gave $v=1.0000$ over 800 stations. So the effect below is not an intrinsic speed of `span60`.
3. Total-sarn variation on `span60`: a 100-station $s=10$ test segment alone (total 1000, $\bar s=0.5$, run_bf6503dd4bcc) gave $\tau=0.8391$, not the $0.8318$ predicted from G01-P02's law with $C=1$. The same test segment plus an untraversed $s=40$ block of 100 stations elsewhere (total 5000, $\bar s=2.5$, run_95db96719617, standard timing, 1 repeat) gave $\tau=0.8567$. Sarn far from the kiv's path thus changes its speed.
4. Identical configuration on `span` (run_15f195a5dab9): the same $s=10$, 100-station segment (total 1000) gave a crossing time of 83.25 beats, consistent with $C\simeq1.0006$, i.e. a much smaller $\bar s$ on `span` because its station count is far larger than its 2000-station window. This explains why G01-P01 and G01-P02, whose total sarn never exceeded about 1000, could not see the global factor.

## Results

Dividing the segment times in experiment 1 by a common factor gives the local law. With $C=1+0.012(9.675)=1.1161$, the corrected speeds $v(s)=C/\tau(s)$ are 1.000, 1.103, 1.202, 1.390, 1.567, 1.737, 1.899, 2.056 at $s=0,5,10,20,30,40,50,60$, matching $v(s)=(1+0.03s)^{0.7}$ to within $0.001$ at every point. The G01-P01 quadratic, even after the same global correction, predicts $v(60)=2.021$, $0.035$ below the measured 2.056, and its residuals grow monotonically from $s=40$ upward (rms $0.0037$ beats per station over all my segment data, versus $0.00046$ for the power law with global factor). The G01-P02 power law $(1+0.0304s)^{0.694}$ is close, but the round parameters $(1+0.03s)^{0.7}$ fit slightly better and are supported to $s=60$.

A joint fit of all 18 segment times (experiments 1 and 3) to $\tau=(1+a\bar s)(1+As)^{-P}$ gives $A=0.0298$, $P=0.703$, $a=0.0120$, rms residual $0.00043$ beats per station. Fixing the round values $A=0.03$, $P=0.7$, $a=0.012$ gives rms $0.00046$, essentially identical. The single $s=10$, total-1000 run is the largest outlier (residual $0.0019$); all other points fit within $0.0005$, and the total-5000 point carries standard-timing noise. The leftward and rightward traversals in experiment 1 give the same $\tau(s)$ at fixed $\bar s$, and the $s=0$ segment is slowed by the same factor $C$ as every other segment, so the global factor is multiplicative and direction-independent.

## Claims

1. The local (at fixed mean sarn) speed law is $v(s)=(1+0.03s)^{0.7}$ stations per beat, for $0\le s\le 60$.
2. The traversal time is $\tau(s_x)=\left(1+0.012\bar s\right)/v(s_x)$, where $\bar s$ is total sarn divided by the instrument's number of stations.
3. Sarn deposited anywhere on the instrument, even not traversed, increases $\bar s$ and slows every station by the same multiplicative factor.
4. With no sarn deposited, $v=1$ station per beat in either direction on both `span` and `span60`.
5. The quadratic law of G01-P01 is rejected: it underpredicts $v(60)$ by $0.035$ (about 1.7%).
6. Gate times remain sums of single-station traversal times with the indexing stated above; kivs do not interact, as already established in G01-P01 and G01-P02.

## Limitations

The global law $C=1+0.012\bar s$ is established on `span60` for $\bar s$ up to 9.675 and one point at $\bar s=2.5$ with standard timing; its exact form at larger $\bar s$, and the precise station count of `span` entering $\bar s$, should be tested further. I could not test $s>60$ because instruments are not buildable above 60 per station.

## Data

Runs used: run_28b1112c6b86, run_ae550ff9466a, run_8764f6a88c34, run_bf6503dd4bcc, run_95db96719617, run_15f195a5dab9, and for comparison run_b8d197b6348f, run_11083ff40ef6, run_45fa9111e199, run_c93fcc5f7de8 (G01-P02).
