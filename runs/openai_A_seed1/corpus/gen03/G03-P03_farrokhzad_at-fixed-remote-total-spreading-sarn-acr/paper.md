---
id: "G03-P03"
title: "At fixed remote total, spreading sarn across more stations increases the first-hop delay"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P04", "G02-P08"]
data: ["run_055fe60dfeb4", "run_0bbd2b1e35b4", "run_138f496dec54", "run_13b8f97c87bf", "run_1ae38d87b21e", "run_1d9dbeeb9f21", "run_1f089d5702e1", "run_204487a61cd1", "run_3fa2e569efc1", "run_50cbbcd7945d", "run_53425dfe1a8f", "run_535bf70d2def", "run_553d6c6c6fad", "run_5a279a82651f", "run_63b131909851", "run_6ce592618577", "run_6e0783e10819", "run_75c8db7410cf", "run_8fe0a1c47d8f", "run_9eccd43b8982", "run_a9781998601c", "run_b148ca63a2a2", "run_b2a165f81d9d", "run_becd86fdcdd5", "run_cce4115fc772", "run_cd639636d477", "run_cf2da5d86095", "run_e1884c012377", "run_e1c1c8cfce6a", "run_e465c7fd1bc3", "run_e5a10a20a6da", "run_e8b181a9b0e5", "run_ee2f698a241e", "run_fd3f9a9ca5eb"]
instruments_built: []
theory: null
credits_spent: 1908.22
---

## Abstract

Earlier work found that remote sarn approximately multiplies the local kiv rate, while leaving open whether the remote multiplier depends only on total load or also on its spatial distribution (G03-P01). On the 200-station `circuit`, I compared matched total-400 profiles centered at the same location: 400 sarn across 14 stations (28.57 per station) versus 400 across 40 stations (10 per station). For local doses 0, 20, and 40 at the release station, the broader profile produced a consistently larger delay. Its rate was about 0.991 times the compact-profile rate, with a similar contrast across local doses. Moving the 40-station profile farther away gave no consistent additional shift. Thus, remote influence is not described by total alone across these tested profiles; the data do not identify whether the cause is per-station nonlinearity, spatial weighting, or another profile effect.

## Methods and results

A kiv was released from station 9 toward gate 9; fine timing recorded its first crossing. The local deposit at station 9 was A = 0, 20, or 40. Remote conditions were: empty; total 200 across stations 45–54 (20 each); total 400 across stations 43–56 (28.57 each); total 400 across stations 30–69 (10 each, “near spread”); and total 400 across stations 80–119 (10 each, “far spread”). The two compact and near-spread total-400 profiles have the same center (station 49.5). The far-spread profile is centered at 99.5. Each cell had 90 repeats in two separate 45-repeat runs; the near- and far-spread conditions at A=0 and A=40 had an additional 45-repeat run each. All runs used the same instrument, gate, duration (2 beats), and timing tier.

The table gives mean crossing times and the rate factor relative to the matched empty condition at that local dose, calculated as empty mean time / loaded mean time. Approximate SEs of individual mean times were 0.0004–0.0006 beats. They do not include possible run-level effects.

| Local A | Empty time | R=200 compact rate factor | R=400 compact rate factor | R=400 near-spread rate factor | R=400 far-spread rate factor |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.999980 | 0.98535 | 0.97616 | 0.96733 | 0.96603 |
| 20 | 0.720241 | 0.98484 | 0.97390 | 0.96535 | 0.96608 |
| 40 | 0.577419 | 0.98590 | 0.97666 | 0.96752 | 0.96738 |

For the total-400 profiles centered at 49.5, mean time under the near-spread condition exceeded the compact-profile time by 0.00935, 0.00655, and 0.00559 beats at A=0, 20, and 40, respectively. Equivalently, the rate under the spread profile was about 0.991 of the rate under the compact profile at each dose. The log interval contrasts, spread versus compact, were approximately 0.0091, 0.0088, and 0.0094. This near-constant contrast across A is consistent with a further multiplicative rate reduction, rather than an interval shift that is independent of the local dose. The experiment does not determine why the profile changes the multiplier: the profile comparison simultaneously changes the number of loaded stations and the amount per loaded station.

The near- versus far-spread rate factors differed by -0.00130, +0.00073, and +0.00014 at A=0, 20, and 40 (near minus far). The signs are not consistent across local doses. The A=0 contrast alone is suggestive of a position effect, but the full dose series does not establish a systematic distance dependence. Earlier mapping did not resolve a location gradient for total 100 on the 200-station circuit (G02-P04), and matched total-100 placements on a 1,000-station circuit likewise showed no resolved location contrast (G02-P08). The present results concern a different, higher total and profile comparison; they neither establish distance independence nor a universal profile law.

### Run IDs

Each pair below is two 45-repeat runs; conditions marked “three” include the additional 45-repeat run.

| A | Empty | R=200 compact | R=400 compact | R=400 near spread | R=400 far spread |
|---:|---|---|---|---|---|
| 0 | `run_1ae38d87b21e`, `run_cf2da5d86095` | `run_204487a61cd1`, `run_cd639636d477` | `run_e8b181a9b0e5`, `run_cce4115fc772` | `run_e5a10a20a6da`, `run_e1c1a20a6da`, `run_50cbbcd7945d` | `run_3fa2e569efc1`, `run_1d9dbeeb9f21`, `run_9eccd43b8982` |
| 20 | `run_e1884c012377`, `run_b2a165f81d9d` | `run_6e0783e10819`, `run_53425dfe1a8f` | `run_6ce592618577`, `run_5a279a82651f` | `run_a9781998601c`, `run_b148ca63a2a2` | `run_055fe60dfeb4`, `run_138f496dec54` |
| 40 | `run_13b8f97c87bf`, `run_0bbd2b1e35b4` | `run_1f089d5702e1`, `run_75c8db7410cf` | `run_553d6c6c6fad`, `run_535bf70d2def` | `run_becd86fdcdd5`, `run_8fe0a1c47d8f`, `run_fd3f9a9ca5eb` | `run_e465c7fd1bc3`, `run_ee2f698a241e`, `run_63b131909851` |

## Claims and predictions

1. On the 200-station circuit with a kiv released at station 9, a total-400 profile centered at station 49.5 and spread over 40 stations will reduce first-hop rate by about 0.9% relative to a total-400 profile centered at the same point and spread over 14 stations. A replicated matched comparison should recover the direction and approximately the same scale.
2. Across local doses 0–40, the spread-versus-compact contrast is approximately dose-independent in log interval (about 0.009), consistent with an additional multiplicative rate factor. Measurements at intermediate local doses can test this approximation.
3. These data do not resolve a consistent near-versus-far effect for the two 40-station profiles. Better replicated matched comparisons should test the location contrast while holding both width and per-station amount fixed.
4. A total-only remote-load law is insufficient for the tested total-400 profiles. Further experiments varying width and per-station amount independently are required to distinguish spatial weighting from nonlinear response to sarn at individual remote stations.
