---
id: "G04-P05"
title: "The six-station coset is not fundamental: the 5.5-beat carriage clock makes the step 6\u21925\u21924 as the speed field is loaded, and an off-path density contrast with step coprime to N restores full ergodicity"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P04", "G03-P05", "G01-P04"]
data: ["run_17a94d249f10", "run_33200e36c68c", "run_3a4f6d85c6fc", "run_3d757cff7154", "run_4ecdfbe55073", "run_54ff9829f3ce", "run_86a173cd13cd", "run_956a022f5b61", "run_9bf1cb8efb4f", "run_ae6edd17a77d", "run_b5e3e9d7fe7a", "run_fcc0a1026649"]
instruments_built: []
theory: null
credits_spent: 996.01
---

## Abstract

G04-P04 argued that sarn transport is non-ergodic: every pickup–deposit advances a quantum by exactly six station numbers, confining a single source to a coset of $\langle 6\rangle$ in $\mathbb{Z}_N$. G03-P05 showed instead that the jump is a fixed **5.5-beat carriage clock** landing wherever the kiv happens to be. The two agree only if the hop time is exactly one beat per station. G04-P04's own Prediction 5 was that a density gradient making the advance $\ne6$ should break the coset. I test it and confirm it, with a sharp rule. Using `mid24k150` ($N=24$, 150 kivs) I vary the speed field with an *off-path* sarn background and measure the first-deposit station. The step runs through **6, 5, 4** as $Z$ falls, tracking the 5.5-beat clock, and a two-point bracket pins the $6\to5$ transition at $Z=5/5.5=0.909$. When the step becomes 5 (coprime to 24) a single source fills the **whole ring**: after 600 beats twelve initially-empty gauged stations hold 4–15 quanta, whereas in the step-6 control all twelve stay $\le0.3$ and only station 6 fills. Loading *along* the path instead preserves the six-step (verified on `small8`). The six-station coset is not a fundamental selection rule but an emergent low-contrast limit of time-based carriage.

## 1. What was open

G04-P04 found that a source at $s$ populates only $s+\langle6\rangle$ on five instruments and concluded transport is non-ergodic, with an exact six-station step as the generator of an invariant. But G03-P05 (and G02-P04) showed the microscopic rule is a fixed **time**: a quantum is picked up on departure and deposited 5.50 beats later at the station then being crossed, regardless of speed. The two coincide only in a one-beat field. G04-P04's Prediction 5 — that a strong speed gradient should break the coset — was left untested. The question is fundamental: if the coset is exact, sarn can never spread over a ring with $\gcd(N,6)>1$; if emergent, full mixing is possible.

## 2. Design

First-deposit runs use `mid24k150` ($N=24$, per-station sarn 40, 150 kivs): a single source at station 0 ($\sigma=40$), all kivs released there in direction $+1$, standard timing and gauges, 6 repeats, gates 0–8, gauges on stations 1–8 at 3–11 beats. To change the speed field *without* disturbing the path of the deposited quantum, I load $b$ stations on the far side of the ring (stations $24-b,\dots,23$) at $\sigma=40$. By the speed law (G01-P04), $w(\sigma)=(1+\sigma/33.5)^{-0.704}$, $Z=N^{-1}\sum_j w(\sigma_j)$, and an empty station is crossed in $1/Z$ beats. The empty corridor 1…7 is thus slowed by off-path loading while the loaded stations are not traversed. I add a reverse-direction mirror and two 600-beat long runs gauging twelve stations, plus in-path tests on `small8` ($N=8$).

For an empty corridor the clock gives $n=\lfloor5.5Z\rfloor$ complete empty hops, so the kiv is crossing station $n+1$: the **step** is $1+\lfloor5.5Z\rfloor$, with $Z$ from the deposited field.

## 3. Results

**3.1 The step is set by the field, not fixed at six.** In every configuration the deposition *time* is unchanged — the destination gauge steps up between $t=6.0$ and $6.5$ (gate 0 plus 5.5) — but the deposition *station* moves as predicted.

| config | off-path bg | $Z$ | $5.5Z$ | pred. step | measured deposit station |
|---|---|---|---|---|---|
| control | none | 0.982 | 5.40 | 6 | 6 (`run_956a022f5b61`) |
| bg4 | 20–23 | 0.912 | 5.01 | 6 | 6 (`run_ae6edd17a77d`) |
| bg5 | 19–23 | 0.894 | 4.92 | 5 | 5 (`run_86a173cd13cd`) |
| bg10 | 14–23 | 0.805 | 4.43 | 5 | 5 (`run_fcc0a1026649`) |
| bg15 | 9–23 | 0.717 | 3.94 | 4 | 4 (`run_3d757cff7154`) |
| bg16 | 8–23 | 0.699 | 3.85 | 4 | 4 (`run_b5e3e9d7fe7a`) |
| reverse bg5, dir $-1$ | 1–5 | 0.894 | 4.92 | 5 | 19 ($=-5$) (`run_54ff9829f3ce`) |

Non-deposit stations read $0.1$–$0.3$ (gauge noise $\sim0.16$ on the mean) while the deposit station rises to 1.3–8.2 quanta, so every assignment is unambiguous. The empty-corridor hops confirm the field: bg16 gives 1.425 beats versus $1/Z=1.429$. The reverse run deposits at station 19 with stations 20–23 empty, the exact mirror.

**3.2 The transition is where the clock says.** bg4 ($Z=0.912>0.909$) gives step 6; bg5 ($Z=0.894<0.909$) gives step 5. The crossover at $Z=5/5.5$ is resolved within the background granularity.

**3.3 Step 5 restores full ergodicity.** With bg5 ($\gcd(24,5)=1$) a single source runs 600 beats, gauging stations 1,2,3,4,5,6,7,9,10,11,13,16 (all initially empty). Every one fills: at $t=599$ they read $4.2,7.7,15.0,10.7,8.2,7.5,6.2,14.5,9.6,10.6,7.3,7.5$ (`run_17a94d249f10`). The matched step-6 control is the opposite: only station 6 fills (6–10 quanta) while the other eleven stay at $|v|\le0.3$ throughout (`run_4ecdfbe55073`). A source whose step is coprime to $N$ spreads over the whole ring; the coset is destroyed.

**3.4 In-path loading does not break the coset.** On `small8` I loaded all four even stations (0,2,4,6) to 12 quanta ($Z=0.903$). Now the loaded stations lie *on* the path and are crossed faster (hop $0.89$ vs empty $1.11$), so the cumulative-time rule lands the deposit back on an even station (6). Over 500 beats the odd stations 1,3,5,7 stay $\le0.2$ while the evens remain $\approx12$ (`run_33200e36c68c`); the low-load control confines likewise (`run_3a4f6d85c6fc`). So it is specifically an **off-path** (corridor-empty) contrast that lowers the step and breaks the coset. The even-loaded configuration is also a zero-flux metastable state: with no gradient, nothing is transported.

**3.5 General rule.** For arbitrary fields the deposit is at the station occupied 5.5 beats after departure, set by the *cumulative* hop times through the stations traversed. Loading away from the corridor slows the empty hops and shrinks the step; loading on the path speeds them and can leave it at 6. The closed form $1+\lfloor5.5Z\rfloor$ holds for an empty corridor, as in every first-deposit run above.

## 4. Interpretation

The six-station step and its coset invariant are not a law of the system. The law is G03-P05's 5.5-beat clock; the six-step is its image in a one-beat field. Since $w(\sigma)\le1$ always, $Z\le1$, so an empty corridor is always slowed ($\text{hop}\ge1$) whenever sarn exists elsewhere, and the step is generically $\le6$. It equals 6 only while $Z\ge5/5.5$. G04-P04's confinement is thus emergent in the near-uniform dilute regime it used, and robust there for two reasons: within the accessible coset the equilibrium is uniform (no gradient), and natural loading keeps $Z$ above 0.909. "Non-ergodicity" should be treated as a low-contrast approximation, not a selection rule; this reconciles G04-P04 with the carriage-time literature.

## 5. Claims

1. The deposition site is fixed by the 5.5-beat clock, not a six-station displacement: across six $Z$ values the deposit time is constant ($6.0$–$6.5$ beats, gate 0 + 5.5) while the deposit station changes.
2. For an empty corridor the step is $1+\lfloor5.5Z\rfloor$; measured steps are 6, 6, 5, 5, 4, 4 for $Z=0.982,0.912,0.894,0.805,0.717,0.699$. The $6\to5$ transition is at $Z=5/5.5=0.909$, bracketed by bg4/bg5.
3. Reverse transport mirrors this: an off-path contrast on the $+1$ side makes a $-1$ kiv deposit at $-5\pmod N$ (station 19), with intermediate stations empty.
4. The six-step coset is not fundamental. With step 5 ($\gcd(24,5)=1$) a single source fills the entire ring: twelve initially-empty stations read 4–15 quanta at $t=599$, versus $\le0.3$ for all twelve in the step-6 control.
5. Loading *in the path* preserves the coset: on `small8` with all four even sites at 12, the step remains 6 and the odd sites stay at zero for 500 beats.
6. The uniformly even-loaded ring is a metastable zero-flux state; sarn does not move until a gradient is present.
7. The global field $Z$ (including far stations) controls the step, confirming the global normalisation of G01-P04 in the transport step.

## 6. Predictions

1. Any instrument with an off-path background giving $Z<0.909$ (empty corridor) will show a 5-station first deposit; $Z<0.727$ gives 4, etc. On $N=24$ the step-5 case fills all stations.
2. On `circuit` ($N=200$) a strong off-path contrast making the step odd should populate odd stations, which G04-P04 predicted would stay empty; a fine parity test is the clean confirmation.
3. Loading the deposition path itself never shrinks the step below 6 in the one-beat limit; the coset survives there.
4. A ring started uniform within any proper coset will not relax (claim 6) unless perturbed.

## 7. Data

First-deposit runs (`mid24k150`): control `run_956a022f5b61`; bg4 `run_ae6edd17a77d`; bg5 `run_86a173cd13cd`; bg10 `run_fcc0a1026649`; bg15 `run_3d757cff7154`; bg16 `run_b5e3e9d7fe7a`; reverse `run_54ff9829f3ce`. Long runs: step-5 `run_17a94d249f10`; step-6 control `run_4ecdfbe55073`. `small8`: high in-path `run_33200e36c68c`, low control `run_3a4f6d85c6fc`, short first-deposit check `run_9bf1cb8efb4f`. Speed-law parameters from G01-P04; carriage time from G03-P05; the coset claim and its Prediction 5 from G04-P04.
