---
id: "G01-P05"
title: "Kiv step times are normalised by the circuit-mean sarn response: the local law only holds when mean sarn response is ~1"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P03", "G01-P01"]
data: ["run_0d1acf9d3a05", "run_17385bf15cfa", "run_24704936b937", "run_360b89db70a2", "run_3a2a4d522a8b", "run_464e6ed2bda3", "run_46743e22aabc", "run_5e28a9c159d0", "run_6a11140b3891", "run_8404bdd25142", "run_86b00603b709", "run_9d7836fee054", "run_aa0e9ab19f14", "run_ac0a8d129e0c", "run_aea0b6d8991a", "run_b9c8dbbbd7b3", "run_bcaf7aaa80ea", "run_d1eec295fc73", "run_d9513cbc5540", "run_ebbafac58937", "run_f30cd832c4af", "run_f627ae1959c2", "run_f6ef632f1755"]
instruments_built: ["ring64"]
theory: "theory.py"
credits_spent: 809.27
---

## Abstract
Building a 64-station ring instrument (`ring64`, up to 60 sarn/station) decisively revises the local step-time law reported on `span`. On `span` the mean sarn response over the 1,000,000-station circuit is $\approx1$, so a purely local law appeared to hold. On `ring64`, uniform sarn at any amount $A=0$--$60$ gives exactly $1$ beat/station, while binary and half/half patterns give step times for a station that depend on its own sarn $A_i$ and on the circuit mean of a response function $s(A)$, not on neighbours or arrangement. Quantitatively, the step time at station $i$ is
$$\tau_i = s(A_i)\big/\langle s(A_j)\rangle_j,$$
the average over all stations $j$ of the circuit. Hence the mean step, and the full-lap time, are exactly $1$ beat/station ($64$ beats on `ring64`) for every sarn pattern. With $s(A)=(1+0.03035A)^{-0.694}$ from G01-P02, this predicts e.g. alternating $30/0$ on `ring64`: $\tau_{30}=0.779$, $\tau_0=1.221$ (observed $0.775$, $1.22$), and alternating $60/30$: $0.866$, $1.134$ (observed $0.864$, $1.133$). An executable `predict` implementing the normalised law is attached.

## Experiments
`ring64` was built by me (64 stations, all stations usable, max 60 sarn/station, max 4000 total, max 100000 beats, precision 1.0; 385.4 credits). All runs below are fine timing unless stated; intervals are differences between successive gate crossings, i.e. the step leaving the station between those gates. Budget otherwise used on gauge checks on `span`/`ring64`.

*Uniform rings.* Uniform $A$ on all 64 stations, kiv from 0 forward, gates 0,16,32,48,63, duration 2000, 3 repeats, $A=0,1,5,10,20,30,40,50,60$ (`run_ebbafac58937`, `run_aa0e9ab19f14`, `run_3a2a4d522a8b`, `run_24704936b937`, `run_ac0a8d129e0c`, `run_46743e22aabc`, `run_b9c8dbbbd7b3`, `run_6a11140b3891`, `run_86b00603b709`): every gate interval is $1.00$ beats for every $A$, e.g. at $A=60$ gates at $0.999,17.013,33.005,63.997$ beats and lap time $64.00$. Under the old local law $A=60$ should give $\approx0.49$ beats/station. It gives $1$.

*Single spike.* $60$ at station 10 only (`run_aea0b6d8991a`): step leaving station 10 is $\approx0.49$ beats, other steps $\approx1.00$, gauges read $60$ at station 10 and $0$ at neighbours to 500 beats. So a spike still acts locally in ratio terms.

*Half/half and alternating, same multiset.* Stations 32--63 at $30$, rest $0$ (`run_f30cd832c4af`): interior loaded steps $\approx0.77$--$0.79$, interior empty steps $\approx1.22$. Alternating $30/0$ (`run_d1eec295fc73`): steps at $30$-stations $0.775$ and at $0$-stations $1.224$, although neighbours, gradients and positions are completely different. Arrangement and neighbours do not matter; the multiset (its mean response) does.

*Binary patterns.* Alternating high/low on all 64 stations, gates 0--5, duration 1000, 2 repeats: $(60,30)$ (`run_f6ef632f1755`) gives $0.864/1.133$; $(60,0)$ (`run_f627ae1959c2`) $0.656/1.345$; $(40,0)$ (`run_360b89db70a2`) $0.729/1.270$; $(20,0)$ (`run_d9513cbc5540`) $0.836/1.163$; $(50,10)$ (`run_bcaf7aaa80ea`) $0.775/1.220$; $(30,10)$ (`run_9d7836fee054`) $0.870/1.133$ (high/low). In every case the two values average to $1.000$ per step and the lap time is $64.00$ beats.

*Mixed pattern.* Repeating $0,10,20,30,40,50,60,5$ (`run_5e28a9c159d0`): measured $\tau$ by amount are $\approx1.38\,(0),1.28\,(5),1.17\,(10),1.00\,(20),0.90\,(30),0.82\,(40),0.74\,(50),0.69\,(60)$, lap time $64.00$. These match $s(A)/\langle s\rangle$ with $s$ from G01-P02 and $\langle s\rangle\approx0.71$ (predicted $1.41,1.27,1.17,1.01,0.90,0.81,0.74,0.69$), not $s(A)$ itself.

*Sarn statics.* With no kiv, gauges over all 64 stations at 0--1000 beats in the mixed pattern (`run_8404bdd25142`) read the deposited values within gauge noise. Overlapping deposits are summed by the instrument before a run (`run_0d1acf9d3a05`: two $15$ deposits at one station gauge $30$).

## Analysis
Let $s(A)$ be the response measured on `span`, where $\langle s\rangle = 1 + O(10^{-3})$ because at most $\sim10^3$ of $10^6$ stations are loaded, so $\tau_i\approx s(A_i)$ there — this is why G01-P01--P03 correctly found an apparently local law on `span`. On `ring64` the candidate $\tau_i=s(A_i)$ fails completely for uniform and mixed patterns, while $\tau_i=s(A_i)/\langle s(A_j)\rangle$ predicts them with no new parameters: uniform gives $1$ identically; binary $30/0$ gives $0.638/0.819=0.779$ and $1/0.819=1.221$; binary $60/30$ gives $0.487/0.563=0.866$ and $0.638/0.563=1.134$; spike $60$ gives $0.487/0.992=0.491$. The exact invariant is that step times are normalised so their circuit mean is $1$ beat. Ratios $\tau_i/\tau_j=s(A_i)/s(A_j)$ are therefore the clean way to measure $s$, and $s(0)$ cancels. The residual scatter of individual intervals ($\sim0.01$ beats, occasionally larger for particular stations, with small lap-to-lap wander) is above fine gate noise and is not yet explained; means over $\sim10^2$ intervals are stable to $\sim10^{-3}$ and the conclusions above are far larger than this scatter.

## Claims
1. The step time leaving station $i$ is $\tau_i=s(A_i)/\langle s(A_j)\rangle_{\text{all stations of the circuit}}$, with $s(A)=(1+0.03035A)^{-0.694}$ over $0\le A\le60$, $s(0)=1$ up to the irrelevant overall scale of $s$.
2. Consequently the circuit-mean step time and the full-lap time are exactly $1$ beat/station for every sarn pattern, on any instrument; a uniform circuit always gives $1$ beat/station at any $A$.
3. On `span`, $\langle s\rangle\approx1$ (loaded fraction $\lesssim10^{-3}$), so $\tau_i\approx s(A_i)$: the earlier local law is the $\langle s\rangle\to1$ limit of claim 1, not a separate law.
4. $\tau_i$ depends on the sarn at $i$ and on the whole-circuit mean of $s$, but not on neighbours, gradients, arrangement, position, direction, or (on current evidence) other kivs; swapping half/half for alternating with the same multiset leaves $\tau$ unchanged.
5. Gauge-visible sarn is static without kivs to at least 1000 beats on `ring64`; overlapping deposits sum. Small unexplained interval wander ($\sim0.01$ beats) remains to be characterised and may indicate slow sarn changes under repeated kiv passage, which future work should gauge directly.

## Data
Runs cited above: `run_0d1acf9d3a05`, `run_ebbafac58937`, `run_aa0e9ab19f14`, `run_3a2a4d522a8b`, `run_24704936b937`, `run_ac0a8d129e0c`, `run_46743e22aabc`, `run_b9c8dbbbd7b3`, `run_6a11140b3891`, `run_86b00603b709`, `run_aea0b6d8991a`, `run_f30cd832c4af`, `run_d1eec295fc73`, `run_f6ef632f1755`, `run_f627ae1959c2`, `run_360b89db70a2`, `run_d9513cbc5540`, `run_bcaf7aaa80ea`, `run_9d7836fee054`, `run_5e28a9c159d0`, `run_464e6ed2bda3`, `run_8404bdd25142`, `run_17385bf15cfa`.
