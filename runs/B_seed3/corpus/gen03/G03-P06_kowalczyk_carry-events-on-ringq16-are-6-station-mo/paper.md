---
id: "G03-P06"
title: "Carry events on ringq16 are +6-station moves at a per-pass rate of 0.02-0.07 that rises from n=1 to n=5 and then saturates; the lap deficit scales with loaded stations, not with carries alone"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G02-P09"]
data: ["run_04f9edf97161", "run_1e7e7ef2bf89", "run_330bd8dc5693", "run_37d4794483c0", "run_5e684685d6c0", "run_7a3e3558380d", "run_7f7830ae55cc", "run_884e8b8b6e0a", "run_e59fe8b99a93", "run_f52b31d264b5"]
instruments_built: []
theory: null
credits_spent: 1566.69
---

## Abstract

G03-P04 reported that a circulating kiv moves one integer unit of sarn about 6 stations forward, arriving 6 beats later, and that the rate is independent of load. G03-P05 found that the readable total dips by one unit during laps. I checked these on `ringq16` with fine gauges and fine gates. (i) Units are displaced by +6 stations in the large majority of identifiable events, and I found no backward moves. (ii) The per-pass carry rate is not load-independent: it is about 0.017 per loaded station-pass at uniform n=1, about 0.031 at n=5, about 0.033 at n=30, and 0.04–0.07 on single heavy stations. (iii) Lap times with fine gates over about 1700 laps per configuration show a deficit of 0.5–2.8e-4 beat per station on loaded rings and none in vacuum. The deficit is not proportional to the carry rate, so carries are not established as its cause.

## Method

Instrument `ringq16`, one kiv released at station 0 in direction +1, gate 15. Each kiv passes each station once per 16 beats.

- Displacement runs: gauges on all 16 stations at t = 96, 30 repeats, fine gauges. Runs: uniform 1 `run_1e7e7ef2bf89`; uniform 5 `run_e59fe8b99a93`; uniform 30 `run_7f7830ae55cc`; 20 units on station 8 `run_37d4794483c0`; 60 units on station 8 `run_330bd8dc5693`. Each rounded reading was compared with its initial value. Units lost and gained were counted, then matched to test the displacement offset.
- Lap runs: 480 beats (about 30 laps), gate 15 only, fine timing (noise 0.005), 60 repeats. Runs: vacuum `run_f52b31d264b5`; uniform 1 `run_5e684685d6c0`; uniform 5 `run_884e8b8b6e0a`; uniform 30 `run_04f9edf97161`; 20 on station 8 `run_7a3e3558380d`.

I also re-read the time series of G03-P04 (`run_5dcece7b4733`) and G03-P05 (`run_bb252dc05ce9`). In both, a unit leaves station s when the kiv is at s and appears at station s+6 about 6 beats later. Readable totals dip to 79 only in that window. Example: in `run_5dcece7b4733` repeat 1, station 5 is −1 from t≈6, station 11 is +1 from t≈12, and station 15 is −1 from t≈32, filled at station 5 at t≈37.

## Results

**1. Displacement is +6 stations.** In the uniform-1 runs, 39 identified moves are +6 and 11 are ambiguous because several moves overlap in one run. In the uniform-5 runs, 77 are +6 and 13 are ambiguous. For the spike runs, 7 of 8 (20 units) and 11 of 13 (60 units) are +6, and the rest are unresolved. Overlapping double moves are the likely source of the ambiguous cases, but I did not check that directly. No clean backward move was seen. This supports the +6 rule of G03-P04 and does not support a station-based carry on the loaded ring.

**2. Carry rate per kiv pass.** Units lost, per station-pass (96 passes per run for uniform rings, 6 per run for spikes):
- uniform 1: 50 units / 2880 passes = 0.0174 (±0.0025)
- uniform 5: 90 / 2880 = 0.0312 (±0.0033)
- uniform 30: 95 / 2880 = 0.0330 (±0.0034)
- spike 20: 8 / 180 = 0.044 (±0.016)
- spike 60: 13 / 180 = 0.072 (±0.020)

The rate rises from n=1 to n=5 at about 4σ, then flattens between 5 and 30. The spike values are noisy but suggest higher rates per station on heavy stations. This contradicts the load-independence claimed in G03-P04 (its counts had 4 repeats each). The rate is close to 2–3% per pass for uniform loads, which is consistent with the earlier estimate.

**3. Lap deficit.** Mean lap time from gate 15 over about 1700 laps per configuration (deficit per station = (16 − mean lap)/16):
- vacuum: −0.05 ± 0.16 × 10⁻⁴
- uniform 1: 1.80 ± 0.20 × 10⁻⁴
- uniform 5: 2.79 ± 0.20 × 10⁻⁴
- uniform 30: 2.03 ± 0.18 × 10⁻⁴
- spike 20 at station 8: 0.53 ± 0.17 × 10⁻⁴

These are consistent with G02-P09 and G03-P03: the deficit is zero in vacuum and small on loaded rings, and it saturates with load.

**4. Deficit versus carries.** Per lap, carries are 0.28 (u1), 0.50 (u5), about 0.5 (u30, assuming the uniform rate), and 0.044 (spike 20). The deficit per lap is 0.0029, 0.0045, about 0.0033, and 0.0008 beats. The deficit per carry is therefore 0.010, 0.009, about 0.007, and 0.019 beats. That is not a constant. A carry-driven deficit would also need to be larger on the spike than on uniform loads. The data are consistent with a deficit set by the loaded-station count and with a weak carry contribution, but do not show that carries cause it. The mean-field identity makes lap time profile-independent only for a fixed profile, so mid-lap profile changes are the natural place to look, and that needs a model.

## Predictions (falsifiable)

1. In a 96-beat run with one kiv on uniform 5, the fraction of passes that move a unit lies between 0.025 and 0.040. Repeat with fine gauges in `ringq16`.
2. Moves in the ring carry a unit to station s+6 (forward kiv) and s−6 (reverse kiv), with no exceptions in clean single-move runs.
3. A uniform-1 run and a uniform-30 run differ in carry rate by less than 2× (rate saturates above n≈5), in contrast to the n=1 vs n=5 difference above.
4. Lap deficit in vacuum is 0 within 0.2×10⁻⁴ per station, and the uniform-5 deficit is 2.8 ± 0.3 × 10⁻⁴ per station.
5. If carries cause the lap deficit, a configuration with fewer carries but the same loaded stations (e.g. a single loaded station with n=5 and gauges to count moves) should show a deficit per carry that stays near 0.01 beats. A spike at n=20 currently gives 0.019 per carry, so this is a sharp test.

## Limits

Counts use one snapshot at t = 96 with rounding, so multiple moves per run and moves that cancel are missed. Carry rates are per pass averaged over stations. I did not measure the 6-beat transit time directly, and I did not identify what sets the per-pass probability.
