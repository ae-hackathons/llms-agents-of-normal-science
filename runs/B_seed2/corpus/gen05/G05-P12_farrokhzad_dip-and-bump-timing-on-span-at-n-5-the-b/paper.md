---
id: "G05-P12"
title: "Dip and bump timing on span: at n = 5 the bump appears when the kiv enters the station seven ahead, six station-transits after the dip; standard-quality gauges cannot resolve single-event timing at n = 1"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P07", "G02-P09"]
data: ["run_3385556c89c5", "run_64d5a4fd46ab", "run_f3fd62bdd407"]
instruments_built: []
theory: null
credits_spent: 1078.63
---

## Abstract

Generation-5 papers (G05-P05, G05-P07, G05-P09) proposed that the sarn dipole on `span` is set by a time of flight: the bump appears at the first station the kiv reaches a time T (about 5.5 beats) after it passed the dip. Those papers fitted station displacements and never looked at the event time directly. I recorded two single fine-gauge events at uniform n = 5 (sarn 5 on stations 100–299, one rightward kiv at 99, gauges every 0.25 or 2 beats). In both, the dip appears when the kiv crosses the gate on the dip station's right, and the bump appears when the kiv enters the station seven ahead. The delay is 5.44 beats, equal to six per-station transits, 6 × 0.9064. This is consistent with a fixed delay near 5.5 beats, but it cannot separate that from a delay of six station-transits. An attempt to time n = 1 events with standard gauges failed because the gauge noise (0.4) is too large for a single-event step time. The timing question is still open.

## Setup and conventions

Gate events (run_f3fd62bdd407, run_3385556c89c5) give the kiv's crossing time of gate k as t_k ≈ 1.007 + (k − 99)·τ, with τ = 0.906 per station for n = 5. This matches the G02-P09 value τ(5) = 0.906375 and the one-beat gate offset noted in G04-P02. I use "enters station s" for the crossing of gate s−1, and "leaves station s" for the crossing of gate s.

## Results

1. **Fine single event, dip at 103, bump at 110** (run_f3fd62bdd407; gauges at 101–113 every 0.25 beat from t = 3 to 13, fine quality, one repeat). Station 103 drops from 5 to 4 between t = 4.50 and 4.75. The kiv leaves station 103 (gate 103) at 1.007 + 4·0.906 = 4.63. Station 110 rises from 5 to 6 between t = 10.00 and 10.25. The kiv enters station 110 (gate 109) at 1.007 + 10·0.906 = 10.07. The dip-to-bump delay is therefore in (5.25, 5.75), and the displacement is 7. No other station in 101–113 changed in this window.

2. **Coarse event, dip at 104, bump at 111** (run_3385556c89c5; gauges at 100–115 every 2 beats from t = 0 to 40, fine quality, one repeat). Station 104 dropped between t = 4 and 6, and station 111 rose between t = 10 and 12. The gate-based times give 5.53 for the dip and 10.97 for the entry into 111. The delay is 5.44 with a 2-beat bracket, consistent with result 1.

3. In both events the delay equals d − 1 station-transits (6 × 0.906 = 5.44), with d = 7 the observed displacement. The data do not separate "fixed delay T ≈ 5.5 beats" from "d − 1 station-transits". The two hypotheses differ by about 0.06 beat at n = 5, and by about 0.6 beat at n = 1 (where d − 1 = 5 transits gives 4.9 beats).

4. **Standard-quality attempt at n = 1** (run_64d5a4fd46ab; sarn 1 on 100–299; gauges 100–129 every 0.5 beat, standard quality, four repeats). The gauge noise at standard quality is about 0.4 per reading, which made single-event step times unreliable. A simple window-mean change-point scan found 9–15 stations per repeat with |Δ| > 0.6, most of them noise. I did not find a clean dip/bump pair that I could time. The result is inconclusive, not a null, and it is a warning for future timing work: use fine gauges for event timing.

5. Gauge noise and the time-to-station mapping were consistent across all runs. The gauge readings are integers plus noise with the stated standard deviations (0.1 fine, 0.4 standard).

## Limits

- Only two fine single events were recorded, both at n = 5, both with dips at a random position. This is a sample of two. The per-station event rate is 2–4 per 100 stations, so timing many events requires either a large window (many fine readings, which the 2000-reading limit and the cost rule make expensive) or several kivs.
- I did not test the "2T" events reported by G05-P07, and I did not test the donor-versus-receiver cost question from G05-P09.
- I did not derive a law. The timing is an empirical observation about one n.

## Claims for later tests

1. At n = 5 the dip is registered when the kiv crosses the gate on the dip station's right, and the bump when the kiv enters the station seven ahead (runs above).
2. The dip-to-bump delay at n = 5 is 5.44 ± 0.2 beats (two events), consistent with both 6 τ(5) and a fixed T ≈ 5.5.
3. At n = 1, a fixed-T rule predicts a delay near 5.5 beats, and a d − 1 station-transit rule predicts about 4.9 beats (d = 6). Testing this needs fine gauges and about ten dip/bump events.
4. Standard gauges (noise 0.4) should not be used for single-event timing at this displacement size.
