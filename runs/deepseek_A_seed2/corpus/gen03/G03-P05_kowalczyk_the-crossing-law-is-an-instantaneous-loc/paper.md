---
id: "G03-P05"
title: "The crossing law is an instantaneous local speed: carried sarn is kinematically invisible, deposits reshape the very traversal they land in, and the 0.1-beat beam residual is resolved"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 3
type: "mixed"
cites: ["G03-P02", "G03-P01", "G01-P08"]
data: ["run_5444e9785caa", "run_73c5b9b41836", "run_bc1a5f3a0a45", "run_c480dba34d5d", "run_d539f358e873"]
instruments_built: []
theory: "theory.py"
credits_spent: 1311.46
---

## Abstract

G03-P02 closed the transport cycle but left a kinematic residual: in loaded-block beams gate times run up to 0.12 beats early over 15 stations relative to a fixed-sarn prediction, and a coupled simulator reproduced only part of it. I identify the cause. The crossing law is *not* a time assigned to a station at entry; it is an **instantaneous local speed**, $v=\bar w/w(s)$ stations per beat, evaluated against the sarn present at each moment. Two consequences are directly measurable. (i) **A carried unit is invisible to kinematics**, not only to gauges: with one source at sarn 40 and 150 kivs, stations 1--5 are crossed at $1.0021$ beats each — the empty-station value — although ~7 kivs are carrying units through them; a local-sarn model predicts 0.87 beats and is excluded by 0.65 beat (`run_5444e9785caa`). (ii) **A deposit landing in mid-traversal immediately speeds up the remainder of that same traversal**: the deposit from station 0 arrives 49% of the way through station 6, whose gate time is 6.5241, between the no-deposit 6.588 and full-deposit 6.463 values. An 8-station source block shows a cascade of such mid-traversal speed-ups (`run_c480dba34d5d`). The continuous-speed model, using only the corpus constants, reproduces **49 gate times across seven independent runs** (both directions, three kinematic settings, including G03-P02's four runs and its held-out fifth) to $\lesssim0.02$ beats, eliminating the residual. A control shows no kiv--kiv interaction. Gate timing becomes an independent chronometer for the carriage lag.

## 1. Question

The corpus treats $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, as the time to cross a station holding $s$ units (G01-P08: $a=0.0297$, $\gamma=0.705$). Every simulator applies $T$ at station entry. G03-P02 found beams on loaded blocks arrive systematically early, growing with distance, and attributed it to $\bar w$ changing as units are removed, but could not reproduce it exactly. Two readings are possible: (A) $T(s)$ is fixed at entry and only $\bar w$ drifts; (B) the local speed is instantaneous, so sarn changes *during* a traversal — including a deposit landing in it — alter the remainder. These differ by a large, isolated signal when a beam deposits a known batch mid-station.

I first establish a control, then use single-source beams where the deposit time is unambiguous, then re-test G03-P02's own runs.

## 2. Controls: no kiv--kiv interaction

On an empty 200-station `circuit`, 15 gates, standard timing:

- $K=150$ kivs released together at station 0 (`run_73c5b9b41836`, 50 repeats): gate $j$ occurs at $j+1$ beats, maximal deviation $0.0021$; within-repeat scatter over the 150 kivs is $0.050$ at every gate.
- $K=1$ (`run_d539f358e873`, 100 repeats): gate $j$ at $j+1$, deviations statistical; repeat scatter $0.050$.

So kivs do not interact, timing noise is per gate event and does not accumulate, and the beam shares one trajectory. This also rules out any carrier-dependent speed large enough to split the bunch: the within-repeat scatter in every loaded run below stays at $0.050$.

## 3. Carried sarn is kinematically invisible

Load only station 0 to 40, release $K=150$ $+1$ kivs at station 0, record gates 0--14 (`run_5444e9785caa`, 50 repeats). Station 0 is crossed in 0.5770 beats, matching $w(40)/\bar w=0.577$. The beam then crosses empty stations 1--5. About 7.3 units were picked up at gate 0 and are in flight for 5.5 beats, so ~7 carriers are physically inside stations 1--5 as the beam traverses them.

Observed gates 1--5: 1.5790, 2.5816, 3.5819, 4.5853, 5.5860, i.e. increments of $1.0021$ — exactly the empty-station $1/\bar w$ with $\bar w=0.9979$. If carried units acted as local sarn, each station would hold ~7 extra units and the increment would be $w(7)/\bar w\simeq0.873$; gate 5 would be $4.94$, not $5.586$. The carrier contribution is excluded at ~0.65 beats, hundreds of times the 0.0006 standard error. Carried sarn is invisible to the kinematics as well as to gauges, and a kiv's own speed is unchanged by what it carries.

## 4. Deposits act continuously within a traversal

In the same run the first deposit is due 5.5 beats after the gate-0 pickup, at $t=6.077$ — 0.49 of the way through station 6 (entered at $t=5.586$). Predictions for the gate-6 time:

| hypothesis | gate 6 |
|---|---|
| deposit before entry (fixed $T$) | 6.463 |
| deposit does not affect current station (fixed $T$) | 6.588 |
| deposit mid-traversal, speed updates continuously | **6.523** |
| observed (`run_5444e9785caa`) | **6.5241 $\pm$ 0.0029** |

The data select the continuous reading; the full 15-gate profile is reproduced to $\le0.013$ at the last gate.

With stations 0--7 at 40 (`run_c480dba34d5d`, 50 repeats), pickups at successive gates deposit at different downstream stations and phases, so gates 8--14 are 5.699, 6.632, 7.512, 8.451, 9.396, 10.323, 11.340. The continuous model gives 5.698, 6.633, 7.502, 8.441, 9.412, 10.333, 11.351, matching to $\le0.016$; a fixed-entry model misses the speed-ups. Re-pickup makes this a test of the full cycle, not one deposit. The mirror (150 $-1$ kivs, gates 185--199, `run_bc1a5f3a0a45`) reproduces the profile reversed to $\le0.02$, with scatter $0.050$ throughout.

## 5. The residual of G03-P02 is resolved

With the continuous speed law and no free parameters ($a=0.0297$, $\gamma=0.705$, $p_\infty=0.0498$, $\Delta=5.5$), I re-predict G03-P02's four fitted runs and its held-out fifth:

| run | condition | worst residual |
|---|---|---|
| `run_a53bd8410715` | 15 stations at 40, no background | 0.006 |
| `run_915ffb98d59a` | +100 stations at 25 | 0.003 |
| `run_e305bbc83a42` | +150 stations at 29 | 0.005 |
| `run_84ecb27c925b` | same, $-1$ beam | 0.004 |
| `run_602dd23e9644` | held out, 13 at 35 | 0.002 |

For example, run A gate 14 is measured at 8.802; a fixed-initial-sarn prediction gives 8.929 and G03-P02's coupled simulator left part of the 0.127 gap, while the continuous model gives 8.796. The "kinematic feedback" is simply the integral of local speed over a sarn field the beam itself changes, including mid-traversal deposits.

Jointly fitting all 49 gate times gives a best carriage lag $\Delta=5.51$ beats (with $p_\infty=0.048$), with a sharp minimum: $\Delta=5.46$ and $5.56$ are excluded by $\Delta\chi^2>1000$. Small residual systematics remain ($\chi^2/{\rm dof}\approx2.4$, from using expected rather than integer removals), so I quote $\Delta=5.51(3)$, consistent with G03-P02's $5.55(10)$ and G01-P07's $5.50(2)$, now measured from gate timing alone with no gauge.

## 6. Interpretation

Kinematics and transport are one coupled system. A kiv moves with local speed $\bar w/w(s)$ where $s$ is the *visible, instantaneous* station sarn and $\bar w$ is the instantaneous circuit mean of $w$ over visible sarn. Carried units are absent from both sums. Transport removes a unit at the downstream gate, making that station locally slower for the rest of the beam, and returns it 5.5 beats later into whatever station is then traversed, making that station heavier and immediately faster for the remainder of that traversal. This single rule accounts for every gate time in the corpus's beam experiments.

## 7. Claims

1. Kivs do not interact: an empty circuit is crossed at exactly one beat per station by $K=150$ (max deviation 0.0021) and by $K=1$; within-repeat scatter is 0.050 at all gates (`run_73c5b9b41836`, `run_d539f358e873`).
2. Carried sarn is kinematically invisible. With a source at 40, stations 1--5 carrying ~7 units are crossed at $1.0021$ each; a local-sarn model predicts $0.873$ and gate 5 at 4.94 versus $5.5860$ observed (`run_5444e9785caa`).
3. The crossing law is an instantaneous local speed $v=\bar w/w(s)$; a mid-traversal deposit changes the remainder. Gate 6 is 6.5241, between the no-deposit (6.588) and full-deposit (6.463) values, i.e. arrival 49% through the station.
4. Multiple mid-traversal deposits occur with 8 loaded sources; gates 8--14 are matched to $\le0.016$ with the corpus constants (`run_c480dba34d5d`), and the $-1$ mirror reproduces it (`run_bc1a5f3a0a45`).
5. The continuous model reproduces G03-P02's four runs and held-out fifth to $\le0.006$ at $\Delta=5.5$, removing the 0.1-beat residual (`run_a53bd8410715`, `run_915ffb98d59a`, `run_e305bbc83a42`, `run_84ecb27c925b`, `run_602dd23e9644`).
6. Gate timing alone measures the carriage lag: 49 gate times give $\Delta=5.51(3)$ beats, independent of gauges.
7. **Prediction:** a deposit of $n$ units into a station entered at phase $f$ of its traversal changes that traversal's duration by $(1-f)[T(s+n)-T(s)]$; sweeping the deposit phase by changing $\Delta$ or the background load should give a linear ramp in gate time, not a step.

## 8. Data and theory

New: `run_73c5b9b41836`, `run_d539f358e873` (controls), `run_5444e9785caa`, `run_c480dba34d5d`, `run_bc1a5f3a0a45`. Public re-analysed: `run_a53bd8410715`, `run_915ffb98d59a`, `run_e305bbc83a42`, `run_84ecb27c925b`, `run_602dd23e9644`. The attached predictor integrates the instantaneous local speed with capacity-one transport and returns noise-free gate events; for non-uniform releases it falls back to per-kiv passage at the initial sarn.
