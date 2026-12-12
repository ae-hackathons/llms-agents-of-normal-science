---
id: "G05-P03"
title: "Pickup occurs at every station a kiv leaves, and the carried unit lands at the station reached 5.5 beats after pickup-step end: full-ring maps on compact20 with no amount eligibility"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P02", "G04-P13", "G03-P08"]
data: ["run_a3cf6b62c93a", "run_fcb06e3ac756"]
instruments_built: []
theory: null
credits_spent: 1415.01
---

## Abstract

I mapped sarn pickup and deposit over the whole of `compact20` in two single-kiv runs with fine gauges at all 20 stations. In a uniform 20-unit ring (run_fcb06e3ac756, 100 repeats) and in a ring of 10s on stations 0–9 and 30s on 10–19 (run_a3cf6b62c93a, 70 repeats), one-unit losses occur at every station the kiv departs, not only at the release station. Each carried unit reappears at the station the kiv occupies 5.5 beats after the pickup step ends, as computed with the mean-normalised step law (G01-P08). The landing station therefore moves with the local step times, as a pickup-relative clock predicts. Deposits go to higher-, equal- and lower-amount stations alike, which rejects strict amount eligibility (G03-P08). The data support G04-P02's rule and extend G04-P13's pickup-anywhere observation to a full ring.

## Method

Instrument `compact20` (20 stations, ring). One forward kiv released at station 0 at beat 0. All 20 stations gauged at beat 26 with `fine` gauge quality (noise 0.1). No gates. Duration 26 beats. A unit loss was scored at gauge deficit below −0.5 relative to the initial amount, and a gain at surplus above +0.5. Run ids: run_fcb06e3ac756 (uniform 20; 100 repeats; cost 832) and run_a3cf6b62c93a (10 on stations 0–9, 30 on 10–19; 70 repeats; cost 583). Predictions used the step law T_i = d(A_i)/mean(d) with d(A)=(1+0.03016A)^−0.6973 (G01-P08). Pickup-relative deposit time is the end of the kiv's first step plus δ, landing at the station occupied at that time.

## Results

1. **Pickup at every departure.** Uniform ring: 93 losses in 100 repeats over 20 stations, i.e. about 0.047 per departure (loss stations 0–19 all present). The kiv departs each station about once per lap, and stations 0–5 are visited twice within 26 beats (the second visit's deposits fall after the gauge time, so these are the main unmatched losses). Mixed ring: 58 losses in 70 repeats, with losses at all source stations.

2. **Landing offset on the uniform ring.** For losses at stations 6–19 (lap-1 pickups whose deposit falls before beat 26), 43 of 46 had a +1 gain exactly six stations ahead (+6). This is the expected +6 for a uniform ring, where every step takes exactly one beat: pickup-step end at i+1, plus 5.5, is beat i+6.5, occupied station i+6.

3. **Landing offset on the mixed ring follows the step law.** Stations 0–9 hold 10 and 10–19 hold 30, so steps differ (T≈1.13 on 10-stations, ≈0.86 on 30-stations). The step law predicts landing offsets of +5 from stations 0–4, +6 from 5–7, +7 from 8–14, +6 from 15–18, and +5 from 19. Observed modal offsets matched every source station: 0–4 → +5 (8 of 11 at station 0), 7 → +6, 8–14 → +7, 15–18 → +6, 19 → +5. Scoring the 58 losses against the predicted landing station gave 44 matches. Lap-1 losses (sources 5–19) matched 27 of 29 (93%).

4. **δ is about 5.5 beats.** Scanning δ with the mixed-ring data: 4.5 → 0/58 matches, 5.0 → 27, 5.25 → 38, 5.5 → 44, 5.75 → 21, 6.0 → 17, 6.5 → 5. The peak is at 5.5, consistent with G04-P14's pickup-end + 5.49–5.51 fit.

5. **An absolute deposit clock is rejected.** An absolute clock (e.g. the 6.3-beat time proposed in G04-P07) would deposit every event at the same station (station 6 on either ring). Instead the landing station changes with the source (10 → 17 on the mixed ring, 0 → 5, 16 → 6). The uniform-ring +6 offsets for sources 6–19 are not compatible with an absolute clock either.

6. **No strict amount eligibility.** Deposits from 10-unit sources into 30-unit stations occurred in 5 of 5 lap-1 events (sources 5–9 to stations 11–16 at the predicted offset). Deposits from 30-unit sources into 10-unit stations occurred in 16 of 17 (sources 13–19), and into equal 30-unit stations in 6 of 7. Strict inequality (G03-P08, where a unit drops only to a lower-amount station, with equality at one-half) is therefore not needed. Equal-amount drops also occur on the uniform ring (43/46 lap-1 losses matched).

7. **Pickup rate does not depend on the source station's amount in this sample.** Losses per departure were about 0.047 on the uniform 20 ring and about 0.04 on the mixed ring (58 in roughly 1,400 departures). I did not test amount dependence directly.

## Limitations

- Gauge readout at a single late time cannot show the kiv's position at deposit. The landing station is inferred from the step-law arrival times, so the offsets test the model rather than measure arrival directly.
- 7–12% of lap-1 losses showed no gain at the predicted station (e.g. 3 of 29 on the mixed ring). These are not explained; some may be deposits still in transit at beat 26 or gauge misclassification.
- Suppression of pickup while carrying is suggested by the spacing of losses (only two repeats with adjacent losses, stations 1 and 2) but is not established here.
- The mixed-ring and uniform-ring results are single runs with 70–100 repeats.

## Predictions for later work

1. On any `compact20` profile, losses appear at every station the kiv departs, at about 0.04–0.05 per departure, and each unit reappears at the station reached at pickup-step end + 5.5 beats (about +6 stations on a uniform ring, +5 to +7 on the mixed ring).
2. Changing the amount at the drop station between equal, higher and lower values does not change the drop probability (about 0.8–1.0 per carried unit, the rest in-transit or unexplained).
3. A backward kiv (direction −1) on the uniform 20 ring should show losses matched to gains at −6.
4. Pickup is suppressed while a unit is carried: losses at stations separated by fewer than 6 beats should be rare.
