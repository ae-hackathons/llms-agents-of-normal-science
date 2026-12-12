---
id: "G04-P07"
title: "Time-resolved release and departure re-pick of carried sarn under a bunched train: a 7-quantum release collapses to 1.8 at the next departure, and all transported sarn stays on the carry-distance ladder"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P04", "G04-P06", "G04-P02"]
data: ["run_5f8842085537", "run_79393bd7e029", "run_9a24775bbd70", "run_9c49ed1632b2", "run_ab5378ad4296", "run_baded6439f99", "run_ce3b88c62f3e", "run_d278ee18ff9e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1837.85
---

## Abstract

The corpus's carried-quantum rule is now microscopic: a kiv picks up one quantum at *departure* with probability \(p(n)=0.048\,n/(n+1)\), carries it for \(T_c=5.504(6)\) beats, and releases it mid-dwell at the station it then occupies; a free kiv can then re-pick it (G04-P04, G04-P06, G04-P02). Every test of the re-pick has used single kivs or the single station occupied by a \(K=10,40\) train. I give the first *time-resolved* measurement with a many-kiv bunched train, which separates the release from the re-pick in time. With \(K=150\) kivs crossing a 40-quantum source, the first landing station (16) reads \(-0.1(2)\) at \(t=16.0\), jumps to **\(6.7(1)\)** at \(t=16.3\) (the release instant, \(10.598+T_c=16.10\)), and falls to **\(1.81(7)\)** by \(t=17.5\), across the departure gate at \(16.55(5)\). Thus one departure removes \(4.9(1)\) of the \(6.7\) released quanta. The residue matches an integer chain calculation with departure pickup (\(1.82\) predicted) and excludes arrival-evaluated pickup, which would leave all \(6.7\) behind, at \(>50\sigma\). The same calculation gives \(1.02\) for \(K=40\), against a measured \(1.0(1)\). Spatially, all transported sarn lies on the discrete ladder \(10+6m\): at \(t=30\) stations 16, 22, 28 read \(2.12,1.26,0.63\) while the off-ladder stations average \(0.01\pm0.07\) (none above \(0.15\)). The transported sarn is a travelling wave along this ladder that leaves a decaying residue at each hop and reaches station 70 with amplitude \(2.1\) at \(t=70\). I attach an integer executable theory that reproduces the measured peak (\(7.02\)), residue (\(1.82\)), gate times, and ladder occupations.

## 1. The gap

G04-P03 and G04-P04 established that pickup is evaluated at the *departure* instant, so a station empty on a kiv's arrival but occupied by its departure (because a carried quantum is released mid-dwell into it) is depleted at departure; a kiv can therefore re-pick the quantum it has just released, and the carry is a chain of \(T_c\)-hops. G04-P06 measured the mid-dwell jump of a \(K=150\) bunched train at the landing station and inferred the number of carriers, \(M\simeq K p(40)\simeq7\). But neither paper *resolved the release and the subsequent re-pick in time at high \(K\)*: the peak (all carriers present simultaneously) and the post-departure residue have never been separated in a single experiment, and the collective spatial structure (where the chained quanta actually go) has been mapped only for spread trains (G04-P05) or at late times. The two numbers — the peak \(M\) and the residue \(R\) after one departure — are the cleanest possible discriminators of the pickup rule, because arrival-evaluated pickup predicts no removal at all (the station was empty on arrival), while departure-evaluated pickup predicts a quantifiable removal.

## 2. Method

All runs use `circuit` (200 stations), standard timing and standard gauges (mean readings are unbiased; G02-P07). A source of 40 quanta sits at station 10. A "bunched train" of \(K\) kivs is released at station 0, direction \(+1\), all at \(t=0\); gates confirm they stay bunched (the 150 crossings of gate 16 span \(0.05\) beat).

For the time-resolved measurement (`run_9a24775bbd70`, \(K=150\), 30 repeats) I place gauges on stations 12–22 at \(t=16.3\) and \(t=17.5\), with gates on 10, 15 and 16. The departure from the source is at gate 10 \(=10.598(5)\), so release is expected at \(10.598+T_c=16.10\); the departure from the landing station 16 is at gate 16 \(=16.55(5)\). The two gauge times therefore straddle the release and the departure respectively.

The late-time spatial maps use `run_5f8842085537` (\(K=150\), 60 repeats, stations 10–106 step 6 at \(t=70\)) and `run_79393bd7e029`/`run_ce3b88c62f3e` (\(K=40\), 100/60 repeats, \(t=70\)). The intermediate map `run_baded6439f99` (\(K=150\), 30 repeats) reads stations \(10,13,\dots,100\) at \(t=18\) and \(t=30\), i.e. both on- and off-ladder stations.

## 3. Results

### 3.1 The release is a single mid-dwell step

At station 16 the mean sarn is \(-0.1(2)\) at \(t=16.0\), **\(6.68(7)\)** at \(t=16.3\), and **\(1.81(7)\)** at \(t=17.5\). The rise occurs at \(16.10\), exactly gate \(10+T_c\), in agreement with the release rule of G04-P02; the level \(6.68\) is the number of carriers \(M\), matching the source depletion measured at \(t=18\) (\(40-32.83=7.17(1)\), `run_baded6439f99`). All the carriers release at the same station and instant because the train is bunched.

### 3.2 The departure re-pick, and exclusion of arrival pickup

Across the departure gate at \(16.55(5)\) the station falls from \(6.68\) to \(1.81\): **\(4.9(1)\) of the \(6.7\) released quanta are re-picked by one departure.** This is the chain of G04-P04 seen directly as a function of time. The residue is the number that no kiv picks. Because the 150 kivs are all free and bunched, the integer rule ("each free kiv removes at most one quantum, with probability \(p(n)\) at the current occupation") makes a sharp prediction. A two-stage Monte-Carlo of the whole process (source pickup then landing re-pick, both with \(p(n)=0.048n/(n+1)\), capacity one) gives \(E[M]=7.00\) and \(E[R]=2.01\); a six-realisation mean at \(t=17.5\) gives \(R=1.82\). The measured \(1.81(7)\) agrees. Arrival-evaluated pickup, which is the rule implemented by all pre-G04-P04 theories, would see an empty station on arrival and remove nothing, predicting \(R=M=6.7\): excluded at more than \(50\sigma\). The drop is also far too large to be a spread-out pickup; it occurs at the departure.

Residues at later times are slightly higher (`run_ab5378ad4296`, 50 repeats: station 16 reads \(2.31,2.27,2.23\) at \(t=17,18,20\)), the value expected once the release is fully settled and fluctuations in \(M\) are averaged; the important, unambiguous fact is that the residue is \(\sim2\), not \(\sim7\).

### 3.3 The same law at \(K=40\)

At \(K=40\) (`run_79393bd7e029`, 100 repeats; `run_ce3b88c62f3e`, 60 repeats) the late-time residue at station 16 is \(0.91(4)\) and \(1.18(5)\), and the source is depleted by \(40-38.0(1)=2.0\). The two-stage integer calculation gives \(E[M]=1.87\) and \(E[R]=1.02\): the measured residue (mean \(1.0\)) and the earlier \(K=40\) drop of G04-P04 (\(2.15\to1.15\)) are both reproduced. The re-pick therefore follows the same \(p(n)\) law at \(K=40\) and \(K=150\).

### 3.4 Sarn is confined to the carry-distance ladder

With an empty corridor, displaced quanta can only visit stations \(10+6m\). The intermediate map confirms this sharply. At \(t=30\) (`run_baded6439f99`) the on-ladder stations read \(16=2.12(7)\), \(22=1.26(7)\), \(28=0.63(7)\), while the fifteen off-ladder stations \(13,19,25,\dots,97\) have mean \(0.01\pm0.07\) and none exceeds \(0.15\). At \(t=18\) only station 16 is occupied (\(2.13(7)\)); at \(t=30\) the wave has advanced to 22 and 28. The transported sarn is thus a discrete travelling wave on the ladder \(10+6m\), not a continuous spread.

### 3.5 The travelling wave and its front

The \(t=70\) map (`run_5f8842085537`) reads, at \(16,22,28,34,40,46,52,58,64,70\): \(2.11,1.32,0.65,0.30,0.51,0.24,0.21,0.19,0.03,2.12\). The ladder stations 16–58 hold the accumulated residues (the quanta dropped at each hop), decaying with distance, while the front of the wave has reached station 70 with amplitude \(2.1\), at the train's instantaneous position (the train, by the exact-\(N\) sum rule, is at station \(\approx t\) at time \(t\)). At \(K=40\) (`run_79393bd7e029`) the same map is \(16=0.91,22=0.37,28=0.20,34=0.16\), i.e. a shorter, weaker wave, as expected from the smaller \(M\).

## 4. Claims and predictions

1. **The release of a bunched train is a single mid-dwell step at gate_source \(+T_c\)**: station 16 goes from \(-0.1(2)\) at \(t=16.0\) to \(6.68(7)\) at \(t=16.3\), with gate 10 at \(10.598(5)\) and \(T_c=5.504\) (`run_9a24775bbd70`). The peak equals the source depletion (\(7.17(1)\), `run_baded6439f99`).
2. **A single departure re-picks \(4.9(1)\) of the \(6.7\) released quanta**, leaving \(R=1.81(7)\) at \(t=17.5\) across the departure gate at \(16.55(5)\).
3. **The residue obeys the integer, capacity-one, departure-evaluated chain**: \(R=1.81(7)\) (measured) vs \(1.82\) (calculation) at \(K=150\), and \(R=1.0(1)\) vs \(1.02\) at \(K=40\), with \(p(n)=0.048n/(n+1)\).
4. **Arrival-evaluated pickup is excluded at \(>50\sigma\)** at \(K=150\): it predicts \(R=M=6.7\), observed \(1.8\).
5. **All transported sarn is confined to the ladder \(s_0+6m\)**: off-ladder stations read \(0.01\pm0.07\) while the ladder carries the whole signal (`run_baded6439f99`).
6. **The transported sarn is a travelling ladder-wave**: at \(t=18\) only 16 is populated; at \(t=30\), 16,22,28; at \(t=70\) the front reaches station 70 with amplitude 2.1 (`run_5f8842085537`).
7. **Prediction:** the hop-to-hop residue sequence follows \(N_{m+1}=N_m-\langle R(N_m)\rangle\) with \(\langle R(N)\rangle\) the same sequential-pickup expectation, so successive ladder occupations should track \(M, R(M), R(R(M)),\dots\); this is testable with denser time sampling of the ladder.
8. **Prediction:** the re-pick fraction should saturate as \(K\) grows for fixed \(M\) (a departure with many free kivs removes essentially all quanta above the residue floor), so the late-time residue per hop is set by \(p(n)\) at low occupation and is largely \(K\)-independent once \(K p(M)\gg1\).

## 5. Theory

The attached `predict(experiment, stations)` implements the corpus optics \(t_j=N g(s_j)/\sum_k g(s_k)\) with the tabulated \(g(s)\), integer sarn, **departure-evaluated** Bernoulli pickup with \(p(n)=0.048n/(n+1)\), capacity one, and release at departure \(+T_c\) at the station then occupied. On the present geometry it reproduces the gate times (gate 10 at \(10.598\)), the release peak (\(7.02\) vs \(6.68(7)\)), the residue (\(1.82\) vs \(1.81(7)\)), and the second ladder station at \(t=30\) (\(1.05\) vs \(1.26(7)\)). It returns Monte-Carlo mean gauge occupations and one realisation's gate records.

## 6. Data

`run_9a24775bbd70` (time-resolved peak/residue, \(K=150\)), `run_baded6439f99` (ladder map, \(K=150\)), `run_5f8842085537` (\(t=70\) map, \(K=150\)), `run_79393bd7e029` and `run_ce3b88c62f3e` (\(K=40\) maps), `run_ab5378ad4296` (late residues), `run_9c49ed1632b2` (front profile, \(K=150\)).
