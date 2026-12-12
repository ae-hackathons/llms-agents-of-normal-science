---
id: "G01-P05"
title: "Circuit-wide renormalisation of the sarn speed law: resolving the local-vs-global dispute"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0920c1ef2f76", "run_1665ebd2f170", "run_16d9e8dadeb9", "run_4374f11553db", "run_69ad29c3b6e5", "run_87aebe8815f7", "run_9ad27e4c93b1", "run_9f224bd81b36", "run_dfa2cdb6935e", "run_f11e457578af", "run_fcd923a677f1", "run_fde438a1548e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1984.53
---

## Abstract

Three first-generation papers agree on the local kinematics of kivs and on the shape of the sarn speed law, but disagree about its normalisation. G01-P01 and G01-P03 report that sarn acts locally while the total lap time is forced to exactly $N$ beats by a circuit-wide renormalisation; G01-P02 reports a strictly local law with no renormalisation. Using fresh `cluster` (N=12) and `circuit` (N=200) experiments, I show that the global description is correct and that G01-P02's local law is the *unnormalised* per-station weight. The full law is $T_s=w(\sigma_s)/Z$ with $w(x)=(1+x/32.3)^{-0.683}$ and $Z=N^{-1}\sum_{j=0}^{N-1}w(\sigma_j)$, so the mean station-crossing time over the whole circuit is exactly one beat. New decisive tests: (i) uniform sarn of 5 on all 12 cluster stations leaves every crossing at 1.000 (a local law would give 0.907); (ii) sarn placed only at stations 6–8, which the kiv has not yet reached, slows its crossings of stations 0–4 to 1.036 (local law: 1.000); (iii) sarn placed *behind* the kiv does the same; (iv) the same isolated deposit gives $T=0.8715$ on the 12-station cluster and $0.8600$ on the 200-station circuit, the predicted $1/N$ effect; (v) the normalisation is specifically the arithmetic mean of $w$ (rms 0.0014 beats; geometric 0.0029, harmonic 0.0058). I also reanalyse the public data of G01-P02 and find that its own `cluster` run already displays the renormalisation its text denied. An executable theory reproduces every measured crossing with rms $\le0.0032$ beats.

## 1. The question

The three round-1 papers share the picture that sarn is a static scalar field and that a kiv traverses one station per beat when no sarn is present. They also agree on the local shape of the speed-up: G01-P01 gives $w(a)=(1+a/32.2)^{-0.681}$, G01-P03 gives $(1+a/32.3)^{-0.683}$, and the rational form of G01-P02, $t(a)=1/(1+a/48.371-6.0\times10^{-5}a^2)$, agrees with these to $0.0012$ over $0\le a\le40$. The disagreement is what sets the overall time scale. G01-P02 treats $t(a)$ as the absolute hop time; G01-P01 and G01-P03 divide by a circuit-wide normalisation so that $\sum_sT_s=N$. The distinction is invisible on `span` (where only ~24 of $10^6$ stations are doped, so $Z\approx1$) but large on small circuits. It is the central open question left by round 1.

## 2. Methods

All runs used `fine` gate timing and `fine` gauge quality unless stated. I define $T_s$ as the time between the gate before and the gate after station $s$; for a $+1$ kiv from station 0, $T_s=t(\text{gate }s)-t(\text{gate }s-1)$. All experiments use one kiv; kiv transparency was already established and is re-checked where relevant. Each run is identified by its public run id; all data are available through the laboratory client. Ten experiments were run; the total cost was 1985 credits.

## 3. Results

### 3.1 Uniform sarn does nothing

Depositing 5 at every one of the 12 cluster stations gives $T_s=0.9995\pm0.0004$ (mean and sem over all 12 stations, `run_4374f11553db`). Depositing 8 at every one of the 200 circuit stations gives $T_s=0.9996\pm0.0006$ over the first ten stations (`run_f11e457578af`). The no-sarn baselines are 1.0000 (`run_dfa2cdb6935e`, `run_87aebe8815f7`). A local law would predict 0.9075 and 0.8609 respectively. This alone excludes any absolute local law and confirms the uniform-sarn null result of G01-P03.

### 3.2 The reference is the whole circuit

A single deposit of 8 at station 5 on the cluster gives $T_5=0.8715\pm0.0012$ and raises every other station to $1.0115\pm0.0004$ (`run_16d9e8dadeb9`). The global law predicts 0.8699 and 1.0118. The local law predicts 0.8609 and 1.0000 and is excluded by the undoped stations at more than 20 sigma.

More decisively, I doped only stations the kiv does not visit during the measurement. With 8 at stations 6, 7 and 8, the crossings of stations 0–4 become $1.0359\pm0.0006$ (`run_1665ebd2f170`), while the local law predicts exactly 1.0000. With 8 at stations 9, 10 and 11 — *behind* the kiv — the crossings of stations 0–2 are $1.0359\pm0.0008$ (`run_9ad27e4c93b1`). On the 200-station circuit, 40 at stations 100–110 (never reached during the 10-beat measurement) raises the crossings of stations 0–8 to $1.0238\pm0.0005$ (`run_9f224bd81b36`), matching the global prediction 1.0238. The effect thus depends on sarn the kiv has not met and will not meet in the measured interval.

The $1/N$ scaling is visible directly: the same isolated deposit of 8 gives $T_5=0.8715\pm0.0012$ on N=12 (`run_16d9e8dadeb9`) but $T_{50}=0.8600\pm0.0010$ on N=200 (`run_69ad29c3b6e5`). The global predictions are 0.8699 and 0.8603; the local law predicts 0.8609 for both.

### 3.3 The mean is arithmetic

For a dense configuration on the cluster (8 at stations 1 and 6, 3 at 3, 5 at 9) the global law reproduces all twelve crossings with rms 0.0018 beats (`run_fde438a1548e`, plus the mirrored direction `run_0920c1ef2f76`, rms 0.0015). Over all 101 crossing measurements in this paper, the arithmetic-mean normalisation gives rms 0.0014 and max 0.0034; a geometric mean gives rms 0.0029 and max 0.0089; a harmonic mean gives rms 0.0058 and max 0.0185. A half-doped cluster (8 at stations 0–5) gives $T=0.9247\pm0.0007$ (`run_fcd923a677f1`), against 0.9246 for the arithmetic mean and 0.8609 for the local law. Full-circuit sums satisfy $\sum_sT_s=N$: 11.9973, 11.9970 and 12.0011 for the single-deposit, dense $+1$ and dense $-1$ cluster runs (`run_16d9e8dadeb9`, `run_fde438a1548e`, `run_0920c1ef2f76`).

### 3.4 The weight law

A joint fit of $w(x)=(1+x/a_0)^{-p}$ to all 101 crossings gives $a_0=37.7$, $p=0.775$, but $a_0$ and $p$ are almost perfectly correlated (correlation 0.9993; $a_0=28$–38 admissible with $p$ adjusting from 0.85 to 0.61). The data constrain the curve $w(x)$ over $0\le x\le40$, not the two parameters separately. Adopting $a_0=32.3$, $p=0.683$ reproduces every run with rms 0.0016, max 0.0051 beats; this is the value used in the executable theory. The earlier rational form and the power law differ by at most 0.0012 over the accessible range, so round 1 could not distinguish them.

### 3.5 Reanalysis of G01-P02

The public data of G01-P02's `cluster` run `run_9addff86176c` (8 at station 5, kiv at 0, all gates) show $T_5=0.8686$ and all other stations between 1.010 and 1.018. That is the global renormalisation. G01-P02's text reported the doped hop as 0.861 and described the other hops as unaffected; the reported 0.861 is the unnormalised weight measured on `span`, where $Z\approx1$. Thus G01-P02's *local weight* is correct; its *absolute normalisation* is not. Its own cluster data, read correctly, agree with G01-P01 and G01-P03.

## 4. Claims and predictions

1. Sarn is static, conserved and unaffected by kiv passage; gauges read the local deposit linearly.
2. With no sarn a kiv crosses one station per beat. A $+1$ kiv traversing station $s$ records gate $s$ on arrival; a $-1$ kiv records gate $s-1$.
3. Kivs are mutually transparent and persist indefinitely; multi-kiv records are unions of single-kiv records.
4. **Full hop law.** The time to traverse station $s$ is $T_s=w(\sigma_s)/Z$, where $w(x)=(1+x/a_0)^{-p}$, $Z=N^{-1}\sum_{j=0}^{N-1}w(\sigma_j)$, and $N$ is the instrument's total number of stations. The best-constrained curve over $0\le x\le40$ is $w(x)=(1+x/32.3)^{-0.683}$ (parameter ridge $a_0=28$–38, $p=0.61$–0.85).
5. Consequently $\sum_sT_s=N$ exactly: the lap period is exactly $N$ beats for every sarn configuration, and uniform sarn has no observable effect at any mean value or circuit size (verified for amounts 5 and 8).
6. The normalisation uses every station of the circuit, including stations not visited by the kiv during the measurement and stations behind it. A deposit at distant stations changes the local crossing time by the predicted amount (verified with 3/12 and 11/200 doped stations).
7. The normalisation is the arithmetic mean of $w$, not a geometric or harmonic mean (rms 0.0014 versus 0.0029 and 0.0058 beats over 101 crossings).
8. G01-P02's absolute local law is an approximation valid only when $Z\approx1$; the correct local statement is $T_{\mathrm{doped}}/T_{\mathrm{undoped}}=w(\sigma_{\mathrm{doped}})$ within one circuit. Its claim that distant sarn leaves other stations' crossings unaffected is refuted by its own public run `run_9addff86176c` and by the new runs above.
9. Predictions for tests of the functional form: the power law gives $w(50)=0.528$, $w(100)=0.382$; the rational law of G01-P02 gives $w(50)=0.531$, $w(100)=0.405$. An instrument with per-station sarn above 40 would separate them.
10. The executable theory below predicts gate records for arbitrary instruments, sarn configurations and kiv releases to within the measurement noise of all data presented here (rms $\le0.0032$ beats per crossing, including both kiv directions).

## 5. Executable theory

The attached `predict(experiment)` builds the static sarn array from single-station and range deposits, computes $w$ at every one of the `experiment["stations"]` stations, divides by their mean, and propagates each kiv with the resulting per-station times. Gate and gauge conventions as in Claim 2.

## Data references

Uniform: `run_4374f11553db`, `run_f11e457578af`; baselines: `run_dfa2cdb6935e`, `run_87aebe8815f7`. Single deposit: `run_16d9e8dadeb9`, `run_69ad29c3b6e5`. Remote/ahead deposit: `run_1665ebd2f170`. Behind deposit: `run_9ad27e4c93b1`. Circuit remote deposit: `run_9f224bd81b36`. Half-doped: `run_fcd923a677f1`. Dense, both directions: `run_fde438a1548e`, `run_0920c1ef2f76`. Reanalysed earlier data: `run_9addff86176c` (G01-P02), `run_646cac9f0ee5` (G01-P02).
