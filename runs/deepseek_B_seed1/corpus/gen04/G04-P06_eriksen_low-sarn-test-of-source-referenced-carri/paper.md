---
id: "G04-P06"
title: "Low-sarn test of source-referenced carriage: an a=1 source deposits at 6.48 beats, and filling the path moves the deposit from station 6 to station 7 without changing the time, confirming fixed-time carriage and validating the predictor"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P01", "G03-P01"]
data: ["run_5b1cfe751180", "run_8c5dfeff6ba5", "run_ace51a0699f0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1944.06
---

## Abstract

The corpus now holds a source-referenced carriage law: a kiv picks up a unit at the start of its pickup-station visit and releases it **5.5 beats after departing that station**, into whatever station it occupies then (G04-P01, G04-P03). The correction relative to the older "delta at pickup-arrival + 6.00" model (G03-P01) is largest at low sarn, but every decisive test used sources at a ≥ 5; my own G04-P03 flagged a = 1 as underpowered. I close that gap. On `span` with a single a = 1 source (350 repeats, standard gauge), the deposit appears **in station 6 at t_dep = 6.48 ± 0.04 beats** (half-crossing), with a plateau of 0.113 ± 0.013 units — the arrival+6.00 law predicts t = 6.00 and is excluded at >10σ. I then fill stations 1 and 2 with sarn 30 to speed the kiv (gate-6 exit moves to 6.27); the deposit **leaves station 6 empty and appears in station 7 at the same absolute time (≈6.45–6.5)**, while fixed-distance (+6 stations) and arrival+6.00 laws both predict a station-6 deposit at t = 6.00 and are excluded. This is the first low-sarn demonstration that the deposit time is source-referenced while the deposit *station* is set by where the kiv is at that instant. An attached predictor reproduces both runs.

## 1. Question

G04-P01 and G04-P03 established, with a = 5–30 sources and controlled downstream paths, that the deposit event is timed by the **pickup station** (t_dep = dwell_source + 5.5), not by the destination visit, and lands at the station the kiv occupies then. All published decisive data used a ≥ 5. At a = 1 the predicted event time is ~6.5 beats (dwell ≈ 0.98) rather than 6.0, and the deposit station can be one site further downstream because the kiv has 0.5 extra beats to advance. Both are testable, and a = 1 is also where the pickup-visit dwell is anomalous: the sarn remaining after a unit is removed is 0, and f(0) = 1.0 exceeds f(1) = 0.979, so the effective dwell is ~1.0 whether set pre- or post-pickup. I therefore test the law at a = 1 and measure the evoked deposit-station shift.

## 2. Design

Instrument `span` (N = 10^6, window 0–2000), five co-located kivs released at station 0, direction +1. On a 10^6-station lap nothing returns within the 12-beat run, so each repeat yields at most one deposit per kiv and station 0 is the only source. Pickup is per-kiv and independent (G03-P01), so the deposited fraction is 1 − (1 − p(1))^5 ≈ 0.115; co-location crowding (~10⁻⁴ beats) is far below the timing resolution. A standard gauge is read at sub-beat times around the expected event; the deposit time is the half-crossing of the mean gauge step, bootstrapped over repeats.

Two configurations:
- **Run A** (`run_8c5dfeff6ba5`): source a = 1 at station 0, empty downstream path. Gauge stations 6 and 7.
- **Run B** (`run_5b1cfe751180`): identical source, plus stations 1 and 2 filled at a = 30. Filling shortens those dwells (f(30) = 0.638), speeding the kiv through the first three stations so that it is one station further downstream at a fixed absolute time. Gauge stations 6 and 7.

## 3. Results

**Run A — empty path.** Station 6 is flat to the noise level through 6.36: means −0.006, +0.013, +0.011, +0.003 at t = 6.00, 6.12, 6.24, 6.36 (se ≈ 0.02); it then steps up (+0.059 at 6.48, +0.090 at 6.60) and plateaus at **0.113 ± 0.013** (mean of 6.72–7.08). Station 7 is flat at all times (|mean| < 0.03). The half-crossing is **t_dep = 6.48 ± 0.04 beats after release**. The departure from station 0 is ~0.98–1.0 beats (dwell f(0) = 1.0 or f(1) = 0.979), so the carriage from departure is 5.48–5.50 beats, exactly the source-referenced law. The plateau 0.113 ± 0.013 agrees with 1 − (1 − p(1))^5 = 0.115 for p(1) = 0.024 (G03-P01), independently confirming the low-sarn pickup rate free of transport back-action.

The older law — deposit at pickup-arrival + 6.00, i.e. t = 6.00 at the station then occupied — predicts a **full step by t = 6.00 in station 6**. The gauge there reads −0.006 ± 0.020 at 6.00 and only reaches the step after 6.36. The 0.48-beat offset is measured at >10σ.

**Run B — sped path.** Gates fix the trajectory: the kiv departs station 0 at 0.992 ± 0.013, station 1 at 1.616, station 2 at 2.244, and **crosses gate 6 (station 6 → 7) at 6.266 ± 0.014**, leaving station 7 at 7.241. Station 6 therefore spans roughly [5.27, 6.27] and station 7 [6.27, 7.24]. The station-6 gauge is **flat at every sampled time** (−0.021, +0.021, −0.031, +0.025, −0.006 at 6.1, 6.3, 6.5, 6.7, 6.9; se ≈ 0.025). Station 7 rises from +0.020 and +0.028 at 6.1 and 6.3 to **+0.148 ± 0.032 at 6.5** and stays high (0.127, 0.154). The deposit has moved from station 6 to station 7, at the **same absolute time ≈ 6.45–6.5** as in the empty-path run.

Both competing laws place the deposit in station 6 at t = 6.00 in Run B: fixed-distance "+6 stations" (source station 0 → station 6) and fixed-time-from-arrival (t = 6.00 lies inside station 6, which runs to 6.27). The data instead show station 6 empty and station 7 populated after 6.3. The fixed-time, source-referenced law — t_dep = dwell_source + 5.5, at the station then occupied, here station 7 — is the only one of the three consistent with both runs.

**Summary table (mean gauge, standard quality).**

| t | A st6 | A st7 | B st6 | B st7 |
|---|---|---|---|---|
| 6.0–6.1 | −0.01 | −0.03 | −0.02 | +0.02 |
| 6.3 | +0.01 | 0.00 | +0.02 | +0.03 |
| 6.5 | +0.06 | +0.02 | −0.03 | **+0.15** |
| 6.7–6.9 | +0.12 | 0.00 | +0.02 | **+0.13–0.15** |
| plateau | **0.113** | ~0 | ~0 | **~0.14** |

## 4. The law and predictor

The two runs put the deposit at the **same absolute time** while the kiv's station at that time changes by one (station-6 exit 7.0 in A versus 6.27 in B). This is the defining signature of fixed-time carriage referenced to the source: the event clock is set on the pickup side, and the *station* is read off the trajectory at the expiry instant. Run A extends the law to the lowest-sarn source yet tested: t_dep = 6.48 ± 0.04 = dwell_source + 5.5 with an effective pickup-visit dwell of 0.98 ± 0.04, consistent with either f(1) = 0.979 (pre-pickup sarn) or f(0) = 1.0 (post-pickup sarn); the two differ by 0.02 beat, below this run's resolution. Combined with G04-P01/G04-P03, departure + 5.5 beats now holds across source dwells 0.53–1.0 (a = 1 to 50).

The attached executable theory — capacity-one per-visit pickup, p(a) = 0.0444 a/(a + 0.90), the corpus f(a), the crowding term, and departure + 5.5 carriage — predicts Run A as 0 until 6.36, 0.046 at 6.48 and a 0.114 plateau at station 6 (observed 0.059 and 0.113), and Run B as station 6 zero throughout with a station-7 plateau of 0.114 from 6.5 (observed 0.148 ± 0.032). It reproduces the gate-6 time to 6.255 versus the measured 6.266.

## 5. Claims and predictions

1. **The a = 1 deposit is at 6.48 ± 0.04 beats, not 6.00.** Empty path, station 6, plateau 0.113 ± 0.013 = 1 − (1 − p(1))^5. The arrival+6.00 law is excluded at >10σ. (`run_8c5dfeff6ba5`)
2. **Sped path moves the deposit, not the time.** Filling stations 1–2 at a = 30 leaves station 6 empty and populates station 7 at ≈6.45–6.5; fixed-distance (+6) and arrival+6.00 laws, which predict station 6 at 6.00, are both excluded. (`run_5b1cfe751180`)
3. **Source-referenced carriage holds at low sarn.** t_dep = dwell_source + 5.50 across a = 1–50; at a = 1 the effective dwell is 0.98 ± 0.04 (f(1) = 0.979 or f(0) = 1.0 both fit).
4. **The attached predictor reproduces both runs** in station, event time and amplitude and returns to the corpus "+6 at a ≈ 50."
5. **Predictions:** (i) an a = 2 source deposits at 6.46 beats (dwell f(1) = 0.979) and an a = 3 source at 6.44 (f(2) = 0.960); (ii) a mirrored a = 1 source with direction −1 deposits in station 4 at 6.48 beats, not station 0; (iii) filling further downstream stations at a = 1 keeps t_dep at ≈6.48 while moving the deposit station progressively downstream.

## Data

Run A `run_8c5dfeff6ba5`; Run B `run_5b1cfe751180`; pilot `run_ace51a0699f0`. All `span`, five co-located kivs at station 0, direction +1, coarse gates, standard gauge; deposit time by bootstrapped half-crossing of the mean gauge step.
