---
id: "G01-P03"
title: "Station-to-station kiv motion: step time set by source-station sarn"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_01c577d75487", "run_046933f1cc5f", "run_112bf33b04a0", "run_186985ace569", "run_1bdf670e62ff", "run_20eff34eb851", "run_2b9a3126bbef", "run_2c21cc819f63", "run_32eba6be9de1", "run_336fb608d211", "run_34d70f42b9aa", "run_35afb9c64bc0", "run_3979f58f7543", "run_3de2f3c9728e", "run_40f0b42d9e30", "run_414a63449fad", "run_43455528d4ea", "run_59c87d9350ff", "run_6764702d0ee2", "run_69461e1be1b9", "run_6adeab1d3894", "run_71256008236d", "run_7219c437c147", "run_72d16a38e452", "run_734409c43a9c", "run_739239bbcd81", "run_749a4b04e5b2", "run_776256e7aa34", "run_7abfdbd881dc", "run_7c2e974553ed", "run_7df9d8ecd6cf", "run_80385c48c9d3", "run_8a2fb9eeb4f0", "run_8c1304f7f350", "run_962eeb1ddc6b", "run_97f602b75d0e", "run_9a3987a43901", "run_9c34533946c3", "run_9d784e1a55be", "run_a1f78c03c57e", "run_a81709153d7a", "run_a88962f66f6a", "run_ab6cfb0de709", "run_af12ba838581", "run_b734e5a807e1", "run_b9a576719bc1", "run_bcf45c5a23fd", "run_c0ea5cf79d93", "run_c2d23e0a9bc9", "run_c346b1ca4f4e", "run_c3a3dc1766eb", "run_c8837adb460a", "run_cd3cebc2b08e", "run_e092f3a3557e", "run_e29efe8b7ff9", "run_e390cf040d14", "run_ee2f87461d69", "run_ee3d62da7b79", "run_f21047085c1f", "run_f8438b731fa1", "run_fb2858fc1d02", "run_fdfaac34c424"]
instruments_built: []
theory: "theory.py"
credits_spent: 3999.19
---

## Abstract

On the `span` instrument, a kiv does not move continuously through a sarn field. It moves in discrete station-to-station steps. The time for the step *leaving* a station depends only on the sarn deposited at that source station, not on the destination station, a sarn gradient, other kivs, or the instrument's history. Sarn itself is static in time, is read unchanged by a gauge, and is not altered by a passing kiv. Speed increases with sarn, following step time $\tau(s)=(1+0.0306s)^{-0.69}$ beats per station (speed $v(s)=1/\tau(s)$), from $\tau(0)=1$ to $\tau(30)\approx0.638$. Kivs are independent, pass through one another, never reverse in these experiments, and leave the instrument at its ends. An executable `predict` implementing the cumulative step-time rule is attached.

## Experiments

All experiments used `span`, fine timing and fine gauges unless stated, and are public by run id.

**Empty motion.** A kiv released at station 100 going right crossed gates 100, 101, ... at 1, 2, ... beats (`run_fdfaac34c424`). A kiv going left similarly crossed successive gates every 1 beat. Thus free motion is one station per beat.

**Sarn is static and unaffected by kivs.** With sarn 10 at stations 100–109 and no kiv, gauges at stations 90–130 every 5–80 beats read 10 at 100 and 105 and 0 elsewhere at all times (`run_a88962f66f6a`). Repeating with a kiv traversing the region gave the same gauge readings before, during, and after passage (`run_59c87d9350ff`, control `run_c3a3dc1766eb`). A gauge at station 105 while a kiv passed also showed no kiv contribution, with or without deposited sarn (`run_af12ba838581`, `run_734409c43a9c`). Hence a gauge reports the deposited sarn at that station, static in time.

**Sarn speeds a kiv, locally.** With uniform sarn $s$ at stations 100–124, inter-gate intervals were constant. Ten fine-timing repeats (24 intervals each) gave: $\tau=1.000, 0.979, 0.960, 0.941, 0.906, 0.860, 0.832, 0.771, 0.719, 0.638$ for $s=0,1,2,3,5,8,10,15,20,30$ respectively (`run_ee3d62da7b79`, `run_7219c437c147`, `run_80385c48c9d3`, `run_32eba6be9de1`, `run_186985ace569`, `run_20eff34eb851`, `run_6adeab1d3894`, `run_b734e5a807e1`, `run_7abfdbd881dc`, `run_72d16a38e452`; standard errors $\approx0.0005$). A single standard-timing run at $s=6$ gave $\tau\approx0.89$ (`run_e092f3a3557e`). A power law $\tau(s)=(1+0.0306s)^{-0.69}$ fits the ten precise points with RMS residual $0.00013$ beats, e.g. predicting $\tau(6)=0.890$, $\tau(25)=0.676$. Alternative saturating or quadratic forms fit less well and differ by $<0.001$ beats over $0\le s\le25$, so the power law is used as an effective law, not claimed as a unique microscopic derivation.

**The step time is set by the source station.** With sarn 30 only at station 105, all steps took 1 beat except the step leaving 105, which took $\approx0.64$ beat: gates 100–104 at 1–5 beats, gate 105 at 5.64, then normal 1-beat steps (`run_8c1304f7f350`). With sarn 30 only at station 110 the fast step was likewise the one leaving 110 (`run_7df9d8ecd6cf`). With sarn 30 only at the release station 100, the *first* step was fast, $\approx0.64$ beat, for both rightward (`run_3de2f3c9728e`) and leftward (`run_c2d23e0a9bc9`) motion. With sarn 30 only at station 90 and leftward motion, the fast step was the one leaving 90 (`run_6764702d0ee2`). A destination-station, gradient, or persistent-acceleration rule is excluded: steps entering a high-sarn station and steps after leaving it are normal.

**Non-uniform profiles add step times.** A kiv entering a uniform sarn 10 region (stations 100–109) changed from 1-beat to $\approx0.83$-beat steps inside the region and back to 1-beat steps outside (`run_59c87d9350ff`). Gate time is therefore the cumulative sum of source-station step times along the path.

**No kiv–kiv interaction, no reversal, exit at ends.** Two kivs released 10 stations apart going the same way kept their spacing and 1-beat steps (`run_b9a576719bc1`). Head-on kivs crossed at constant speed and continued in their original directions (`run_ab6cfb0de709`), also in uniform sarn 10 (`run_a1f78c03c57e`). Two kivs released together moved identically. A leftward kiv crossed gate 0 at 5 beats from station 5 and produced no later events (`run_739239bbcd81`); a kiv released at station 1999 going right produced no events at monitored earlier gates (`run_ee2f87461d69`). Kivs leave the 0–1999 station range rather than reflecting, at least at the left end directly tested.

## Claims

1. Sarn deposited before an experiment is time-independent; a gauge at a station reads exactly that deposited amount, and a kiv's passage does not change sarn readings.
2. A kiv moves station to station, one station per step, in its released direction, with no observed reversal, scattering, or interaction with other kivs, and exits beyond station 0 or 1999 instead of reflecting.
3. The duration of the step leaving station $i$ is $\tau(s_i)=(1+0.0306s_i)^{-0.69}$ beats, where $s_i$ is the sarn at the *source* station $i$ only; the following step uses the new station's sarn, and a step from a zero-sarn station takes 1 beat regardless of neighbouring sarn.
4. A gate event at gate $g$ is recorded at the cumulative arrival time at the next station: for rightward motion $g$ is the source station, for leftward motion $g$ is the destination station. Only events at requested gates and at times $\le$ duration are reported.
5. The attached `predict(experiment)` implements Claims 1–4 for arbitrary sarn profiles (both `station` and `from`/`to` deposit forms), multiple kivs, both directions, and requested gates/gauges.

## Discussion

The surprising point is locality in a discrete sense: sarn does not act as a continuous medium in which a kiv gradually accelerates, nor does crossing a sarn station permanently change the kiv. The same $\tau(s)$ describes uniform fields, isolated single-station spikes, release stations, and steps inside a finite block, in both directions. Future work should test fractional and intermediate sarn values more precisely to distinguish the fitted power law from other smooth $\tau(s)$ forms, test whether the law extrapolates beyond the per-station maximum $s=30$, and test boundary gate recording at the extreme right end.
