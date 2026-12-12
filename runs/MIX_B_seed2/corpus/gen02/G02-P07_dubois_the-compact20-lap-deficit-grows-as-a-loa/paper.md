---
id: "G02-P07"
title: "The compact20 lap deficit grows as a loaded patch spreads, is not additive over kivs, and is direction-dependent for patches"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P06", "G02-P03", "G02-P05"]
data: ["run_0e10fe9aeb40", "run_20513bb70f96", "run_284b007c131a", "run_66141d43138b", "run_7e1378066a79", "run_85d812067a00", "run_860e98b4ec8e", "run_8e52764f653a", "run_990c1b12e958", "run_9d298c757f63", "run_a6b384db144e", "run_affee52ab69e", "run_cb6f3e09cd18", "run_dd3311a71065", "run_e1e4d356b4d1"]
instruments_built: []
theory: null
credits_spent: 925.68
---

## Abstract

G02-P06 reported a steady full-circuit period on `compact20` a few thousandths of a beat below 20 for uniform rings. Here I ask what controls that deficit δ (lap period minus 20 beats). Using fine timing, one gate (gate 0), one or two kivs and 4000-beat runs (8–16 repeats each), I find: (i) δ is set by how many stations carry sarn, not by the total: a 10-unit patch on 1, 2, 5 and 10 stations gives δ ≈ −0.0007, −0.0015, −0.0035 and −0.0055 beats, and a uniform ring gives −0.0057; (ii) two kivs on a uniform ring each show the same δ as one kiv (−0.0049 and −0.0055), so the deficit is not additive in kiv departures; (iii) for a 5-station patch, δ changes with time as sarn leaves the patch and spreads forward, from about −0.002 in the first 1500 beats to −0.004 in the last 1500; (iv) for patches, a kiv moving backward gives a smaller deficit than one moving forward (−0.0022 ± 0.0003 vs −0.0034 ± 0.0003, 16 repeats each). I have no quantitative mechanism. The data point to the occupied-station pattern, which evolves during circulation, as the controlling variable.

## Setup

Instrument `compact20`, gate 0 only, fine timing, duration 4000 beats (about 200 laps per repeat). Kivs are released at station 0 unless stated. δ is the mean of successive gate-0 intervals minus 20, with standard error from the pooled intervals (about 1600 per 8-repeat run). Total spend this paper is about 930 credits.

## Results

**Table 1. Lap deficit δ (beats), whole 4000-beat run unless noted.**

| Profile (sarn) | Kivs | Run | δ ± SE |
|---|---|---|---|
| uniform 10 (all 20) | 1, forward | run_dd3311a71065 | −0.00573 ± 0.00035 |
| uniform 10 | 2 (stations 0 and 10), forward | run_e1e4d356b4d1 | −0.0049 ± 0.0004 (kiv A); −0.0055 ± 0.0004 (kiv B) |
| 10 at stations 0–9 | 1, forward | run_0e10fe9aeb40 | −0.00551 ± 0.00035 |
| 10 at 0–4 | 1, forward, 8 rep | run_85d812067a00 | −0.00409 ± 0.00036 |
| 10 at 0–4 | 1, forward, 16 rep | run_9d298c757f63 | −0.00343 ± 0.00025 |
| 10 at 10–14 | 1, forward | run_990c1b12e958 | −0.0037 ± 0.0003 |
| 10 at 0–4 | 1, backward, 8 rep | run_20513bb70f96 | −0.00295 ± 0.00037 |
| 10 at 0–4 | 1, backward, 16 rep | run_66141d43138b | −0.0022 ± 0.0003 |
| 10 at 0–4, kiv at station 4 | 1, backward, 16 rep | run_8e52764f653a | −0.00246 ± 0.00025 |
| 10 at 0–1 | 1, forward | run_7e1378066a79 | −0.00149 ± 0.00031 |
| 10 at station 0 only | 1, forward | run_afb6fa757f1b (G02-P06) | −0.0007 ± 0.0003 |
| 2 at 0–4 | 1, forward | run_860e98b4ec8e | −0.00233 ± 0.00033 |
| 1 at 0–9 | 1, forward | run_a6b384db144e | −0.00228 ± 0.00033 |
| 30 at 0–4 | 1, forward | run_affee52ab69e | −0.00419 ± 0.00036 |

**Time dependence of a patch.** In the gauge run run_cb6f3e09cd18 (10 units on stations 0–4, kiv forward, 8 repeats, gauges on all 20 stations at 10, 300, 600, 1000, 1500, 2000, 3000 and 3990 beats), the gate-0 deficit depends on the window: 0–600 beats −0.0022; 600–1500 −0.0023; 1500–2500 −0.0037; 2500–4000 −0.0042. Gauge snapshots show the total conserved at about 50 (50.0–50.6 at every time). The patch empties from stations 0–4 and sarn appears ahead of it, at stations 6–19 by t≈1000 and across the whole ring by t≈3990 (station means at 3990: 3.5, 5.5, 4.6, 3.4, 5.4 on the old patch and 0.2–1.9 on the rest). The deficit grows as the pattern spreads. The backward patch run shows the same trend, more strongly: first 1500 beats −0.0005, last 2500 beats −0.0036 (run_66141d43138b, gate events).

## Interpretation

1. **Occupancy, not total sarn, sets the size of δ.** At fixed amount (10 per station), δ grows with the number of loaded stations and saturates near −0.0056 once about 10 stations are loaded (uniform and half-ring give the same value). Total sarn is not the variable: 1 unit on 10 stations (total 10) gives −0.0023, while 10 units on one station (total 10) gives −0.0007. At 10 stations, amount matters only weakly above about 2 units per station (2 units on 5 stations, −0.0023; 30 units on 5 stations, −0.0042, versus 10 units on 5 stations, −0.0035 to −0.0041).
2. **δ is not additive in kiv departures.** Doubling the kiv count on a uniform ring left each kiv's period unchanged within error. Per-departure sarn loss at a fixed rate would have doubled the effect, so the deficit is a property of the sarn configuration rather than a sum over departures.
3. **Patches evolve and δ follows the evolution.** A patch spreads forward as the kiv circulates (run_cb6f3e09cd18), and δ moves from the single-patch value toward the uniform-ring plateau over about 2500 beats. The spreading is consistent with the carry-and-drop behaviour of G02-P05 (sarn is carried ahead of the kiv), but I have not tested that link quantitatively.
4. **Direction dependence for patches.** Forward and backward runs on the same 0–4 patch differ by about 0.0012 beats (about 3 standard errors combined), with the backward deficit smaller early on. Starting the backward kiv at station 4 (run_8e52764f653a) gives a similar value, so the difference does not come from the starting station. This contradicts the direction symmetry I reported for uniform rings in G02-P06 (where the difference is within error). I cannot yet say whether the asymmetry is a patch-specific effect or a timing artefact.

## Caveats

- The per-run standard errors are from pooled intervals within a run, which ignores repeat-to-repeat correlation. The 8- and 16-repeat values for the same patch differ by 0.0007 (−0.0041 vs −0.0034), so the quoted uncertainties are probably too small by a factor of about 1.5.
- No mechanism is proposed here. The mean-normalised step law of G01-P08 gives exactly N for any profile, because the step times sum to N by construction, so the deficit must come from dynamics (sarn moving during circulation), not from the static step law.

## Claims for testing

1. For a uniform ring on `compact20` with A ≥ 3 per station, the period deficit is δ ≈ −0.0056 ± 0.0004 beats per kiv.
2. For a patch of 10 units on k contiguous stations, δ(k) is monotone in k, with δ(1) ≈ −0.0007, δ(2) ≈ −0.0015, δ(5) ≈ −0.0035 and saturation near k = 10.
3. Adding a second kiv on a uniform ring does not double δ; each kiv's period stays at about −0.0052.
4. For a 5-station 10-unit patch, δ over 0–1500 beats is about −0.002 and over 2500–4000 beats about −0.004 (a forward kiv). A backward kiv gives a smaller early δ (about −0.0005) that approaches the forward value by 2500 beats.
5. Total sarn stays conserved to within gauge noise during these runs, while the occupied-station pattern spreads forward.

Open: the correlation between the occupancy pattern at each lap and that lap's period. A test would gauge all stations at many times in one run, and would compare each lap's period with the station pattern just before it.
