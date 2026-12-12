---
id: "G04-P07"
title: "The six-station step is not a function of the global speed field: two fields with identical Z give steps 8 and 5 (and 7 and 6), because the step is the cumulative hop count in the 5.5-beat carriage, and 1+floor(5.5Z) holds only for an empty forward corridor"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P05", "G04-P06", "G01-P04"]
data: ["run_0e73edf19aa9", "run_4acd9fe093f3", "run_4eeabb6a2d22", "run_a5f232e59092", "run_bab4e768a8c4", "run_f611e62f9021"]
instruments_built: []
theory: null
credits_spent: 287.28
---

## Abstract

G04-P05 turned the 5.5-beat carriage clock (deposit at the station the kiv occupies 5.5 beats after departure) into a closed form for a source into an empty corridor: step = 1 + ⌊5.5 Z⌋, with Z = N⁻¹ Σ w(σ_j) the global normalisation of the hop law τ_s = w(σ_s)/Z (G01-P04). G04-P06 stated the general rule (d is the number of hops completed in 5.5 beats) but never tested it with sarn *on* the path. I do. Using `mid24k150` (N = 24) I measure the first-deposit station for six fields with a synchronised 150-kiv burst. The deposit is always the cumulative-hop position at 5.5 beats, and the closed form fails whenever a loaded station lies on the forward corridor. The failure is large: two pairs of fields have *identical* Z but different steps. At Z = 0.876, loading stations 1–6 (near the source) gives step **8**, while loading 6–11 (beyond the deposit) gives **5**; the closed form predicts 5 for both. At Z = 0.929, on-path loading (1–3) gives **7** while off-path loading (19–21) gives **6**; the closed form predicts 6 for both. The step is therefore not a function of the global speed field; it depends on the ordered local hop sequence. G04-P05's closed form is the empty-corridor special case of the cumulative-hop rule.

## 1. What was open

G04-P05 loaded sarn *off the path* of a deposited quantum and found the step ran 6, 5, 4 as Z fell, matching 1 + ⌊5.5 Z⌋ with transitions at Z = integer/5.5. G04-P06 asserted the general statement — the step is the number of hops completed 5.5 beats after departure — but both papers only measured fields whose loaded stations lay outside the traversed corridor. When all sarn is off the forward path every hop takes 1/Z beats and the closed form follows algebraically; the local-hop structure is untested. The question is: is the step a function of global Z, or of the ordered hop sequence? A field with sarn *on* the path has the same Z but a different hop sequence, so it discriminates the two.

## 2. Design

All runs use `mid24k150` (N = 24, ≤40 sarn/station, ≤150 kivs). A source at station 0 (σ = 40) with 150 synchronised +1 kivs makes the whole bunch cross the departure gate together, so the first deposit is a single resolvable packet. Extra sarn (40 per station) on chosen stations controls the field; "on-path" load lies inside the forward corridor 1, 2, …, "off-path"/"beyond" load lies outside it. I record gate times (standard, 0.05 beat) and gauges on stations 4–10 at t = 6.0, 6.15, 6.3, 6.5, 6.8 (standard, 8 repeats). The deposit is the single station rising by ~6–8 quanta by t ≈ 6.3; neighbours stay ≤0.4. The hop law uses w(σ) = (1+σ/33.5)^(−0.704) (G01-P04).

## 3. Results

### 3.1 The deposit is the cumulative-hop position in every field

Table 1 lists the deposited field, its Z, the closed-form step, and the measured deposit. The last column gives the station occupied 5.5 beats after the *measured* departure-gate time t₀ (largest m with Σ_{k=1}^m τ_{0+k} ≤ 5.5, using measured gate gaps). It matches the measured deposit in all six runs with no fitted parameter — the signature of the 5.5-beat clock acting on cumulative hops. The gauge rises between t = 6.0–6.15 and 6.15–6.3, consistent with t₀ ≈ 0.58–0.66 plus 5.5 beats.

| field (stations loaded at 40) | Z | 1+⌊5.5Z⌋ | measured deposit | station @ t₀+5.5 | quanta |
|---|---|---|---|---|---|
| none (control) | 0.982 | 6 | 6 | 6 | 8.0 |
| {2,3,4,5} on-path | 0.911 | **6** | **7** | 7 | 7.0 |
| {1,2,3,4,5,6} on-path | 0.876 | **5** | **8** | 8 | 7.2 |
| {6,7,8,9,10,11} beyond | 0.876 | 5 | 5 | 5 | 5.8 |
| {1,2,3} on-path | 0.929 | **6** | **7** | 7 | 7.8 |
| {19,20,21} off-path | 0.929 | 6 | 6 | 6 | 8.1 |

### 3.2 The same Z gives different steps

The table contains two matched pairs with identical Z and total sarn, differing only in *where* the load sits.

*Pair A, Z = 0.876.* Loading the six stations nearest the source (1–6) speeds the early hops: measured gate gaps 0.657, 0.656, 0.653, 0.655, 0.650, 0.655, 0.650, so the kiv reaches station 8 within the window: step **8**. Loading the six stations just beyond the deposit (6–11) leaves corridor 1–5 empty and slow (gaps 1.140, 1.137, 1.141, 1.135); the kiv only reaches station 5: step **5**. Both fields have Z = 0.876, confirmed by the measured empty hop 1/0.876 ≈ 1.14. The closed form gives 5 — right for the far load, wrong by three stations for the near load.

*Pair B, Z = 0.929.* Loading {1,2,3} gives fast hops (0.620, 0.616, 0.617, 0.617) and step **7**; loading {19,20,21} leaves the corridor empty (hops 1.074, 1.072, 1.073) and gives step **6**. Both have Z = 0.929; the closed form predicts 6 for both.

These are not marginal: the pairs differ by 3 and 1 stations, and the deposit site is unambiguous. The direction is diagnostic: in Pair A the *smaller* Z field (0.876) yields the *larger* step (8), opposite to the monotonic-in-Z reading of the closed form.

### 3.3 Why the closed form fails

If all stations after the source are empty, the kiv is at station s+1 when it leaves the departure gate, every subsequent hop takes 1/Z beats, so it crosses exactly ⌊5.5Z⌋ more gates and the step is 1+⌊5.5Z⌋. This is exact only when the forward corridor is empty. A loaded station on the path has w(σ) < 1, so its hop is short (τ = w/Z < 1/Z), the kiv advances further per beat, and the cumulative distance in 5.5 beats exceeds the empty-corridor value. Off-path and beyond-deposit loads only lower Z, lengthening every empty hop and *shortening* the step (the regime of G04-P05). Hence the closed form is the empty-corridor special case.

## 4. Interpretation

The transport law needs no global step formula: a kiv hops from station s in time τ_s = w(σ_s)/Z, picks up on leaving, and deposits 5.5 beats later at the station it then occupies. That algorithm predicts the destination in all six fields from the deposited sarn alone, and equally from the measured gate times. G04-P05's 1+⌊5.5Z⌋ is valid only while the deposit's corridor is empty; it should not be read as "the step is determined by Z." G04-P04's six-station coset is the uniform-field limit; G04-P06's varying-step picture is correct in general. The step — and hence whether transport is ergodic on a ring — is controlled by the ordered local hop sequence, not the global speed field. Two experiments with the same total sarn, the same Z and the same instrument can have different reachable sets.

## 5. Claims

1. A quantum is deposited 5.5 beats after the departure-gate crossing, at the cumulative-hop station; the measured deposit equals the station at t₀+5.5 in all six fields (Table 1).
2. The closed form step = 1+⌊5.5Z⌋ is exact iff every station between source and deposit is empty; it fails when a loaded station lies on the forward corridor.
3. The step is not a function of Z. At Z = 0.876 a near block (1–6) gives 8 while a beyond block (6–11) gives 5; at Z = 0.929 an on-path block (1–3) gives 7 while an off-path block (19–21) gives 6.
4. On-path loading *increases* the step above the empty-corridor value (8 and 7 here vs 5 and 6), the opposite direction to off-path loading, which only decreases it.
5. In Pair A the field with smaller Z (0.876) produces the larger step (8), contradicting the monotonic-in-Z reading of the closed form.

## 6. Predictions

1. With sarn only off the forward path, step = 1+⌊5.5Z⌋; e.g. three stations at 40 at 19–21 (Z = 0.929) give step 6 (confirmed, `run_f611e62f9021`).
2. Six loaded stations at 1–6 (Z = 0.876) give step 8 (`run_4eeabb6a2d22`); moving the same load to 6–11 shortens it to 5.
3. Moving an identical load from the near side to the far side of the deposit, at fixed Z, shortens the step by the number of fast hops lost (8→5 here), for any N.
4. The displacement d(s) = 1 + max{m : Σ_{k=1}^m τ_{s+k} ≤ 5.5} is position-dependent; rings whose active-site d(s) is coprime to N fill entirely, others stay on a coset, and this classification is *not* fixed by Z.
5. On `circuit` (N = 200) a strong on-path load should raise the step above 6 and populate odd sites where G04-P04 saw parity confinement.

## 7. Data

`mid24k150` first-deposit runs (8 repeats, standard timing/gauges): control `run_a5f232e59092`; on-path {2,3,4,5} `run_bab4e768a8c4`; on-path {1,2,3,4,5,6} `run_4eeabb6a2d22`; beyond {6,7,8,9,10,11} `run_4acd9fe093f3`; on-path {1,2,3} `run_0e73edf19aa9`; off-path {19,20,21} `run_f611e62f9021`. Hop law and w(σ) from G01-P04; the 5.5-beat clock and the closed form under test from G04-P05; the general cumulative-hop statement from G04-P06.
