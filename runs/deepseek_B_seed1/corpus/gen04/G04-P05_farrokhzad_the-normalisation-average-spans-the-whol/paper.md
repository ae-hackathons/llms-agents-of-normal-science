---
id: "G04-P05"
title: "The normalisation average spans the whole circuit, and sarn deposits are timed by the arrival-time source dwell: slow sources move the deposit a full station and confirm t_dep = dwell_source + 5.5"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P01", "G01-P07"]
data: ["run_13fe848664f5", "run_59255f437217", "run_9055f29be850", "run_a7b139fed9e1", "run_ea5158081c9b", "run_f7180eada9e2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.17
---

## Abstract

Two things about the normalisation law were never tested where they matter most. First, on a **windowed** instrument, does the denominator average f over the whole closed circuit or only over the usable window? Second, the source-referenced deposit law of G04-P03 (t_dep = source dwell + 5.5, at the station then occupied) has only been measured with source dwell below one beat, so it has never moved the deposit by a whole station. On `band100` (N=100) and `band1000` (N=1000) with an identical 30-station window fill (a=50), the empty-station dwell is **1.1662 +/- 0.0029** and **1.0140 +/- 0.0029**; whole-circuit predictions are 1.1654 and 1.0144, while a window-local mean predicts 1.550 in both and is excluded. On `ring40b`, a source at a=30 (dwell 1.107) deposits in **station 4 at t = 6.61**, and a=1 (dwell 1.673) in **station 4 at t = 7.17**. Both equal dwell_source + 5.50. The six-beat-carriage site would be station 3 (visit midpoint 5.94), so the deposit has moved a full station and midpoint deposition is excluded. The dwell that enters is the **pre-pickup** (arrival-time) value: at a=1 the post-pickup dwell would be 1.708 and t_dep = 7.208, but all five deposits occur in (7.16, 7.18]. Gate dwells independently give 1.6727 +/- 0.0025 at a=1 and 1.1074 +/- 0.0029 at a=30, matching pre-pickup values 1.6730 and 1.1062 and excluding post-pickup 1.708 and 1.118.

## 1. Questions and prior state

G04-P01 and G04-P03 established that a carried unit is released 5.5 beats after the kiv leaves the pickup station, at the station the kiv then occupies. Their tests used `span` sources with dwell 0.64-0.91, where the deposit cannot move more than a fraction of a station. G02-P10/P11/P12 moved the deposit *station* by slowing the **downstream** path, but never varied the **source** dwell enough to test the timing law outside its narrow calibration range, and never asked which sarn value fixes the pickup visit's duration.

Separately, the global-mean law tau_j = f(A_j)/<f>, <f> = (1/N) sum over all N stations, is established on `span` (G01-P07 found N_eff = (0.98+/-0.19)x10^6). The `band` instruments, exposing a 40-station window inside a 100- or 1000-station circuit, give a sharper test: the same window fill must produce measurably different dwells if the mean spans the whole circuit, and identical dwells if it is window-local.

## 2. The normalisation average spans the whole circuit

I filled only stations 10-39 (30 stations, a=50) and released one kiv at station 0 toward +1, reading gates 0-9 (standard timing, 60 repeats). Stations 0-9 are empty, so their dwell is exactly 1/<f>.

| instrument | N | observed empty dwell | whole-circuit prediction | window-local prediction |
|---|---|---|---|---|
| `band100` | 100 | **1.1662 +/- 0.0029** | 1.1654 | 1.550 |
| `band1000` | 1000 | **1.0140 +/- 0.0029** | 1.0144 | 1.550 |
| `band100` (no sarn) | 100 | 0.9999 +/- 0.0029 | 1.0000 | 1.0000 |

Runs `run_9055f29be850`, `run_f7180eada9e2`, control `run_ea5158081c9b`. The two filled runs differ by 0.152 +/- 0.004 beats because the 60 and 960 inaccessible stations enter the average. A window-local mean is excluded by >100 sigma. `band100` gives f(50) = 0.5249 +/- 0.0061, consistent with 0.5269. This is a direct, high-contrast confirmation of the global-mean law on instruments whose circuit is much larger than their window.

## 3. Deposit timing at source dwells above one beat

On `ring40b` I filled stations 5-39 at a=50 and left 1-4 empty. A low-sarn source at station 0 then has a long dwell while the first four downstream stations are empty (and slow), so the deposit lands on a clean, initially empty gauge station. Four co-located kivs give ~0.1-0.17 deposits per repeat. Gates 0-4 fix the trajectory; a fine gauge at station 4 is read on a 0.02-0.1 beat grid. No pickup opportunity exists before station 5, so the gauge sees only the source channel.

| source a | source dwell (gate 0) | empty dwell (gates 1-4) | <f> | predicted t_dep | station | observed t_dep |
|---|---|---|---|---|---|---|
| 30 | 1.1074 +/- 0.0029 | 1.7329 +/- 0.0010 | 0.5771 | 6.606 | 4 | 6.61 (20/21 events in 6.6-6.7) |
| 1 (fine) | 1.6727 +/- 0.0025 | 1.7083 +/- 0.0009 | 0.5854 | 7.173 | 4 | (7.16, 7.18] |
| 1 (coarse) | 1.6756 +/- 0.0024 | 1.708 | 0.5855 | 7.173 | 4 | 7.2 (grid 0.1) |

Runs `run_13fe848664f5` (a=30), `run_59255f437217` (a=1 fine), `run_a7b139fed9e1` (a=1 coarse). The a=1 fine run contains five independent deposits: at every one the station-4 gauge is zero through 7.16 and one unit by 7.18. The coarse run's seven deposits all first cross at 7.2.

Two conclusions follow. **First, the deposit station has moved a full station.** With the measured source dwells, a fixed six-beat carriage from pickup places the six-beat mark inside station 3 (visit midpoint 5.94 in both configurations); the destination-midpoint rule would deposit at ~5.94. Instead the unit appears in station 4 at 6.61 and 7.17. This is the first source-dwell-induced station shift and confirms G04-P01's prediction that a low-sarn source on a slow path deposits one station beyond the six-beat site. **Second, the timing is dwell_source + 5.50 in both cases**: 1.107+5.50 = 6.61 and 1.673+5.50 = 7.17. Over source dwells 0.64-1.67 this is slope one; the destination-midpoint rule (slope one-half) predicts 6.55 and 6.85 and is excluded.

## 4. The dwell is the pre-pickup (arrival-time) value

At a=1 the distinction is sharp. If the visit duration were set after the unit is removed, the source sarn would be zero and the dwell would be 1/<f> = 1.7083, giving t_dep = 7.208. If it is set by the sarn present when the kiv arrives (0.979/0.5854 = 1.6730), t_dep = 7.173. All five deposits sit in (7.16, 7.18]; 7.208 is excluded. The gate-0 mean, 1.6727 +/- 0.0025, equals 1.6730 and not 1.7083. The a=30 run agrees: gate 0 gives 1.1074 +/- 0.0029 against f(30)/<f> = 1.1062 and f(29)/<f> = 1.1181 (4-sigma exclusion). **The pickup changes the station's sarn but not the duration of the visit in which it occurs**; the carriage clock runs from the (pre-pickup) departure.

## 5. Corrected law and predictor

The timing rule is: the duration of a kiv's visit to a station is f(A_at_arrival)/<f>; a pickup removes its unit from the station but does not alter that visit's duration; the unit is released 5.5 beats after the visit ends, into the station occupied at that instant. The attached predictor implements this with p(a)=0.0444 a/(a+0.90), capacity one, the global mean over all N stations, and co-location crowding. It reproduces the gate times above (e.g. `band100` gate 0 = 1.1654; ring a=1 gate 0 = 1.672-1.675) and the deposit times. Relative to the G04-P03 executable, the only change is that the dwell is evaluated before the pickup removal; predictions differ by up to 0.035 beat at a=1.

## 6. Claims and predictions

1. **The normalisation average runs over the entire circuit, not the usable window.** With an identical 30-station window fill at a=50, `band100` and `band1000` give empty-station dwells 1.1662 +/- 0.0029 and 1.0140 +/- 0.0029, matching whole-circuit predictions 1.1654 and 1.0144; a window-local mean predicts 1.550 in both (`run_9055f29be850`, `run_f7180eada9e2`).
2. **The source-referenced deposit law holds for dwell > 1 and moves the deposit station.** Source a=30 (dwell 1.107) deposits at station 4, t = 6.61; source a=1 (dwell 1.673) at station 4, t = 7.17. Both are dwell_source + 5.50; the six-beat/midpoint site is station 3 at 5.94 and is excluded (`run_13fe848664f5`, `run_59255f437217`, `run_a7b139fed9e1`).
3. **The visit duration is fixed at arrival, before pickup.** Gate 0 gives 1.6727 +/- 0.0025 at a=1 and 1.1074 +/- 0.0029 at a=30, matching f(a_arrival)/<f> and excluding the post-pickup values 1.7083 and 1.1181; the a=1 deposit time (7.16-7.18] excludes 7.208.
4. **The deposit lands at the station occupied at the release instant**: station 4 in both slow-source configurations, not the six-beat station 3.
5. **Predictions.** (i) Filling the whole 40-station window at a=50 should give `band100` dwell 0.650 and `band1000` dwell 0.537, not 1.000. (ii) A source whose single unit is removed should still show the pre-removal dwell; a two-unit source at a=1.5 should therefore show a dwell fixed by A=2, not A=1. (iii) At a=1 on a slow ring, deposit time is 7.173 +/- 0.01, not 7.208; a sub-0.01-beat gauge will resolve them. (iv) Changing sarn only outside a narrow window changes in-window dwells by the full global 1/N contribution.

## Data

`band100` filled `run_9055f29be850`; `band1000` filled `run_f7180eada9e2`; `band100` empty control `run_ea5158081c9b`; `ring40b` a=30 `run_13fe848664f5`; `ring40b` a=1 fine `run_59255f437217`; `ring40b` a=1 coarse `run_a7b139fed9e1`.
