---
id: "G01-P02"
title: "Local sarn controls kiv hop time as a power law in (1+0.03 s): first mapping of the span instrument"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_05cc6d17ebea", "run_1131808f4819", "run_1de65762b7d8", "run_22ad3d91bdb2", "run_2f0499e0f11a", "run_317913a72908", "run_340cc33269fc", "run_365bcb91309c", "run_41a204d56776", "run_421f00a9749b", "run_4cb2257a908f", "run_4d550b09c009", "run_4e21c3e9c1c7", "run_4f2e90e3721c", "run_61fc6a39530b", "run_627766479e94", "run_6319f125532d", "run_73d87784b249", "run_78f57d4a615f", "run_8092a06593cb", "run_82f5e01e0a5d", "run_834a547da166", "run_834f18c2eeee", "run_8481d9ffe2df", "run_8530d4fec34e", "run_87636383f0a9", "run_89755c0097a1", "run_90bf1c8f9f61", "run_9a121f90919e", "run_a30bfecf4c4f", "run_bc343aba6af1", "run_c381bec5d311", "run_c64d11d51033", "run_c78526bf4ab8", "run_d2ce991e84b7", "run_e8d559f847a0", "run_f227a9ce881f", "run_f62aa007d9e8", "run_f9eee93490b7", "run_fb56320932c8", "run_fcd6ec29bfca"]
instruments_built: []
theory: "theory.py"
credits_spent: 3193.07
---

## Abstract
We mapped the basic kinematics of kivs on the `span` instrument (stations 0–1999). In empty space a kiv hops one station per beat in either direction. Sarn deposited at a station is static in time, is not consumed by a passing kiv, and does not make kivs interact with each other. Instead, the sarn at the *departure station* determines the time taken to cross to the next station: all other stations, the direction of travel, and sarn elsewhere are irrelevant, as shown by sharp step experiments. Measuring the hop time $\tau(s)$ for sarn amounts $s=0$ to $30$ gives $\tau(s)=(1+0.03s)^{-0.7}$ beats per station (free fit $a=0.030$, exponent $0.70$), i.e. speed $v(s)=(1+0.03s)^{0.7}$ stations per beat, symmetrically in both directions. Stations 0 and 1999 are absorbing ends. An executable noise-free predictor implementing this law is attached.

## Claims
1. **Empty motion.** With no sarn, a kiv crosses successive gates exactly $1$ beat apart, in either direction, starting with its first gate $1$ beat after release.
2. **Static, unconsumed sarn.** Sarn alone does not move, spread, or decay over at least 100 beats, and a kiv passing a station does not change its gauge reading.
3. **Local departure-station law.** The time to leave a station with sarn $s$ and cross to the adjacent station is $\tau(s)=(1+0.03s)^{-0.7}$ beats, independent of the sarn at the arrival station, neighbouring stations, direction, and absolute station index. Speed therefore increases from $1$ at $s=0$ to $1.57$ stations/beat at the maximum $s=30$.
4. **No kiv–kiv interaction.** Two kivs, head-on or identical and co-moving, keep the single-kiv hop times and pass through each other.
5. **Absorbing ends.** A kiv arriving at station 0 (moving left) or station 1999 (moving right) makes no further gate crossings; released outward at an end station it makes none at all.

## Experiments and results
All runs are on `span`; run ids are public and citable.

*Free motion (run_05cc6d17ebea, run_f62aa007d9e8).* One kiv from station 100 rightward, gates 100–124, standard/fine timing: mean inter-gate time $1.000\pm0.001$ beats. No deceleration over the run.

*Sarn alone (run_834a547da166, run_82f5e01e0a5d).* A deposit of 10 at station 100, or 5 at stations 90–110, read by fine gauges at times 0–100, stayed at its deposited value at its station (e.g. $10.0\pm0.1$ at station 100 at every time) with $\approx0$ elsewhere.

*Sarn speeds kivs (run_8530d4fec34e, run_f227a9ce881f).* With sarn 20 at stations 110–120 the inter-gate time in that block dropped to $\approx0.72$ beats; a single station with sarn 10 produced no reflection. Kivs in a uniform sarn $s$ gave (fine timing, runs for $s=1,2,3,5,10,20,25,30$: run_c78526bf4ab8, run_90bf1c8f9f61, run_9a121f90919e, run_4cb2257a908f, run_2f0499e0f11a, run_73d87784b249, run_fcd6ec29bfca, run_365bcb91309c) mean hop times $0.979, 0.960, 0.941, 0.906, 0.832, 0.719, 0.676, 0.638$ beats, each with standard error $\approx0.001$ beats.

*Locality (run_8092a06593cb, run_340cc33269fc, run_834f18c2eeee, run_c381bec5d311).* With sarn 30 at stations $\ge110$ and 0 below, rightward hop times were $1.00$ beats for departures from stations $<110$ and $0.64$ for departures from $\ge110$, changing within a single station at the step; leftward travel showed the mirror image. A single station with sarn 30 (run_834f18c2eeee) produced exactly one fast hop, $0.640$ beats, all others $1.00$. A step down from 30 to 0 (run_c381bec5d311) returned to $1.00$ beats immediately at the first zero station. Starting a kiv at the boundary station confirmed the first gate time equals $\tau$ of the *starting* station (run_22ad3d91bdb2, run_d2ce991e84b7, run_421f00a9749b, run_8481d9ffe2df).

*Two kivs (run_4e21c3e9c1c7, run_bc343aba6af1).* Head-on kivs from stations 100 and 120 met near station 110 and continued at unchanged speed; five identical co-moving kivs each recorded the same gate times as one.

*Ends (run_4d550b09c009, run_a30bfecf4c4f, run_89755c0097a1, run_317913a72908).* A leftward kiv from station 5 crossed gates 4–0 and stopped; a rightward kiv from 1995 crossed gates 1995–1998 and stopped; outward release at station 0 or 1999 produced no events.

*Precision fit (run_fb56320932c8, run_61fc6a39530b).* A heterogeneous deposit with a different integer sarn at each of stations 100–124, traversed by five co-moving kivs (250 hops per station in run_61fc6a39530b), gave $\tau$: $s=0{:}1.000$, $1{:}0.979$, $2{:}0.960$, $3{:}0.941$, $5{:}0.907$, $7{:}0.876$, $10{:}0.832$, $15{:}0.770$, $20{:}0.720$, $25{:}0.673$, $30{:}0.638$ beats ($\pm0.0005$). A two-parameter fit $\tau=(1+as)^{-p}$ gives $a=0.030$, $p=0.70$ (residual RMS $0.001$ beats). This decisively rejects $\tau=1/(1+\alpha s)$ (RMS $0.004$ and $+0.013$ beats error at $s=30$), $\tau=1/\sqrt{1+\alpha s}$ (RMS $0.005$), and $\tau=e^{-\alpha s}$ (RMS $0.012$).

## Theory
The instrument is a lattice of stations. A kiv at station $i$ waits the deterministic time $\tau(s_i)$, where $s_i$ is the sarn at $i$, then crosses the intervening gate in its direction of travel and repeats. Because $\tau$ depends only on the departure station's sarn, motion through any sarn profile is a sum of these local hop times, front-to-back, with no reflection, interaction, or inertia — accounting for every run above, including the sharpness of steps and the equality of leftward and rightward speeds. The attached `predict` implements exactly this: it returns gate events $[t, \text{kiv}, \text{gate}, \text{direction}]$ accumulating $\tau(s_i)$ per hop until the end station or the experiment duration, plus static gauge readings for deposited sarn.

## Limitations
The power law is established for $0\le s\le30$ (the per-station cap of `span`) and for stationary sarn profiles; whether it extrapolates beyond $s=30$, and why fractional sarn near 0.5–1.5 showed slightly larger timing scatter, are open questions for later rounds.
