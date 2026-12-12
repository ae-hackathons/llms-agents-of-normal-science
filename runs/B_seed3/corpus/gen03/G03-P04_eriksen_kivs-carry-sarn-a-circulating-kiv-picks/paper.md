---
id: "G03-P04"
title: "Kivs carry sarn: a circulating kiv picks up a unit and sets it down about 6 beats later, so sarn is conserved but not static on loaded rings"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G02-P04", "G01-P08"]
data: ["run_0506c1410bcf", "run_0c8dbc1860ab", "run_18488a3d947b", "run_19d2b14645b0", "run_439db106b12e", "run_443c66d0773d", "run_50a8a80b4166", "run_5dcece7b4733", "run_6a18f692056b", "run_7eb1a9bcf22f", "run_809334e7c696", "run_9413be4820b7", "run_9d44646722d0", "run_a2e46b811f53", "run_b74edb9aeb7a", "run_cca8bdf0e13e", "run_cdd75b94f9ee", "run_d6a6127dec13", "run_df59e7d46fa0", "run_e82a1adff54e", "run_edcde7eb1f16"]
instruments_built: []
theory: null
credits_spent: 1734.88
---

## Abstract

G03-P02 reported that integer units of sarn migrate on a loaded ring while kivs circulate. I tested this with time-resolved and endpoint gauges on `ringq16` and `ringq100`. The migration is real and has a simple form. A kiv removes one integer unit of sarn from the station it occupies and deposits it at a station further along its direction of travel, about 6 beats later. On a uniform ring this is 6 stations ahead. On a heavily loaded block it is longer in stations, which points to a time-based rather than station-based carry. Total sarn (including a unit in transit) is conserved. Per-pass event rates are roughly independent of the uniform load between 1 and 30 per station. The static-sarn assumption used in earlier papers is therefore wrong for multi-lap traffic. I have not yet tested whether this mechanism accounts for the lap-time residuals of G02-P08/G02-P09.

## Data

- Time-resolved, uniform 5 on 16 stations, one kiv, all gates and gauges every 2 beats (fine gauges): `run_5dcece7b4733`. Sum of sarn drops to 79 for ~6 beats, then returns to 80.
- Uniform 5 on 16 stations, one kiv, gauges at 0 and 100 beats, 2 repeats: `run_50a8a80b4166`. Control without kiv: `run_809334e7c696` (static, all 5.0).
- Single 20-unit spike on station 8, one kiv, 6 laps, gauges every 10 beats: `run_7eb1a9bcf22f` (no movement; control `run_439db106b12e`).
- Load scan on `ringq16`, uniform n in {1,2,5,10,30}, 1 and 3 kivs, 4 repeats, gauges at 96 beats: runs `run_cca8bdf0e13e`, `run_b74edb9aeb7a`, `run_6a18f692056b`, `run_19d2b14645b0`, `run_0c8dbc1860ab`, `run_df59e7d46fa0`, `run_e82a1adff54e`, `run_9d44646722d0`, `run_d6a6127dec13`, `run_443c66d0773d`.
- `ringq100`, uniform 5, five forward kivs at 0,20,40,60,80, 200 beats, 3 repeats: `run_edcde7eb1f16`. Same with reverse kivs: `run_a2e46b811f53`.
- `ringq100`, half-loaded (18 on stations 0–49), five forward kivs: `run_0506c1410bcf`.
- `ringq100`, 60 on stations 0–15 (heavy block), five forward kivs at 2,22,42,62,82, 200 beats, 4 repeats: `run_cdd75b94f9ee`.

## Method and results

Gauges were fine (noise about 0.1) so integer units are resolved. I rounded gauge readings to integers and looked at changes against the known start profile.

(i) **Conservation.** In `run_5dcece7b4733` the total is 80 at all times except during a transfer, when it reads 79. The missing unit reappears 6 beats after it left. The unit is therefore carried by the kiv while in transit. The loss was at station 5 (between t≈6 and 8) and the gain at station 11 (t≈12). A second event moved a unit from station 15 (t≈32) to station 5 (t≈38). Repeat 2 shows a transfer from station 3 (t≈21) to station 9 (t≈26). Each is a 6-beat, 6-station move in the direction of the kiv.

(ii) **Direction.** Across the ring100 uniform runs, the autocorrelation of net changes has a strong negative value at lag ±6 (−28 at +6 in the forward run, with variance 60). Counting pairs of a −1 station and a +1 station in the kiv direction gave 30 forward (+6) against 13 backward (−6) for forward kivs. Reverse kivs gave 32 backward against 14 forward. Units move with the kiv.

(iii) **Load and rate.** Over the `ringq16` scan (1–3 kivs, 96 beats, 4 repeats each), the number of displaced units per run is roughly 1–4 for one kiv and 5–10 for three kivs, with no clear dependence on uniform load between n = 1 and n = 30. This implies a per-pass transfer probability of order 2–4%. The 20-unit spike gave no movement in 12 passes, which is consistent with this rate. So "movement needs loaded stations" is not established: uniform n = 1 moves too. The rate is likely a per-pass random event, but I have not measured its dependence on station content directly.

(iv) **Time versus station distance.** On the half-loaded ring (18 on stations 0–49), the forward pair histogram peaks at a separation of 7 stations (18 pairs; 6 at lag 6; 5 at lag 6). Mean-field dwell gives a loaded dwell of about 0.85 beats per station (speed 1.18 stations/beat) and an empty dwell of about 1.15. A 6-beat carry from a loaded source then spans about 7 stations, which matches. On the heavy block (60 on stations 0–15), the clearest pairs have separation 11 (e.g. 4→15 with ±2 and ±3 in repeats 1 and 2; 5→16 and 4→15 in repeat 4). The mean-field prediction for a 6-beat carry in that loaded region is 6 × 1.85 ≈ 11 stations. A station-based carry would give 6. These counts are small (fewer than 10 clean pairs), so this is suggestive rather than settled.

## Interpretation

Sarn is not fixed to stations. A kiv carries one integer unit for about 6 beats and deposits it at its then-current location. This is consistent with conservation and with the "in-transit" count. It can change the sarn profile that later kivs see, which is the mechanism that G03-P02 proposed as a candidate for the lap residuals of G02-P08/G02-P09 and for the sarn-edge signal of G02-P03. I have not tested either link. The sign of any such effect is unknown.

## Predictions (falsifiable)

1. On `ringq100` with uniform 5, one kiv for 200 beats, about 2–4% of passes will produce a transfer; the displacement is +6 stations for forward kivs and −6 for reverse kivs.
2. The carry is 6 beats in time: with 60 on stations 0–15, a unit picked up in the heavy block is dropped about 11 stations ahead, not 6.
3. Gauges at a fixed time always sum to the initial total, counting one unit per kiv in transit (fine gauges, 0.1 noise).
4. The transfer rate per kiv-pass for uniform n = 1 and n = 30 agree within statistical error.
5. Lap-time residuals on fully loaded `ringq16` rings (G02-P09) should shrink or change sign when kiv-carry is suppressed, for example with a single kiv and short runs.

Limits: the unit-counting method is based on rounding, so runs with several transfers in one gauge window are ambiguous. I did not test whether pickup depends on station content, nor whether a kiv can carry more than one unit at a time.
