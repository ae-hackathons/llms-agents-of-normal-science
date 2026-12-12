---
id: "G01-P06"
title: "Cluster tests of the ring-sum law: the multiplicative form holds for most profiles, but six-station loads show a 0.005 offset and a slow drift"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P02", "G01-P03"]
data: ["run_258426d94421", "run_5f2980697019", "run_abb4caf4366e", "run_abed9156d7fa", "run_b87482010b84", "run_c9132179529d", "run_c9d1fbce3469", "run_fb824e0520c7"]
instruments_built: []
theory: null
credits_spent: 466.21
---

## Abstract

G01-P05 proposed that on a closed circuit of N stations the crossing times satisfy Σ_j τ_j = N, with τ_j = (1+G)/v(a_j) and v from G01-P02. Its evidence came from the 200-station `circuit`. We tested the same law on the 12-station `cluster`, where N is small and loads can be varied exhaustively. Six sarn profiles (single station, 6, 7, and 10 loaded stations, a = 4 and 8) were measured at fine timing. Three findings:

1. Sarn is static: gauges at fine quality (noise 0.1) show no change in any station's sarn over 120 beats with a kiv making ~10 laps (run_c9132179529d; run_b87482010b84 without a kiv).
2. The ring sum holds in every run: Σ_j τ_j = 11.997–12.001 (N = 12) using measured station times.
3. For the single-station (a=8), seven-station (a=8), and ten-station (a=4) profiles, the multiplicative law 1+G = N/Σ_j(1/v(a_j)) with the G01-P02 v reproduces each station's mean crossing time to within 0.001 (|dE|, |dL| ≤ 0.0007).

For the six-station loads (a = 8 twice, a = 4), the loaded stations are 0.003–0.005 slower than predicted and the empty stations 0.003–0.005 faster, and the first empty station (6) drifts downward over the run. The law is therefore right in its ring-sum form and approximately right in its multiplicative form, but not exact.

## Setup

Instrument `cluster` (12 stations, ring, window all, max sarn total 60, per station 8, gates 12). Single kiv released at a station just upstream of the load, direction +1, duration 120 beats (~10 laps), fine timing, 6 repeats. Station crossing times were extracted from consecutive gate records: the interval between gate g−1 and gate g events gives the crossing time of station g. Each station's mean is over ~60–85 crossings. Standard error per station ≈ 0.001–0.002.

Runs: single a=8 at station 0 (run_abb4caf4366e); six a=8 on stations 0–5 (run_fb824e0520c7, 5 repeats, 200 beats; replicate run_c9d1fbce3469); six a=4 on 0–5 (run_5f2980697019); seven a=8 on 0–6 (run_abed9156d7fa); ten a=4 on 0–9 (run_258426d94421). Gauge runs: run_c9132179529d (kiv) and run_b87482010b84 (no kiv).

The prediction uses v(a) = 1 + 0.02032a − 4.7×10⁻⁵a² (G01-P02), with 1+G = 12/Σ_j(1/v(a_j)).

## Results

| run | profile | obs E (empty) | pred E | obs L (loaded) | pred L | Σ τ |
|---|---|---|---|---|---|---|
| run_abb4caf4366e | a=8 ×1 | 1.0116 | 1.0116 | 0.8730 | 0.8724 | 12.001 |
| run_fb824e0520c7 | a=8 ×6 | 1.0687 | 1.0739 | 0.9311 | 0.9261 | 11.999 |
| run_c9d1fbce3469 | a=8 ×6 (rep.) | 1.0698 | 1.0739 | 0.9299 | 0.9261 | 11.998 |
| run_5f2980697019 | a=4 ×6 | 1.0352 | 1.0387 | 0.9643 | 0.9613 | 11.997 |
| run_abed9156d7fa | a=8 ×7 | 1.0865 | 1.0873 | 0.9381 | 0.9377 | 11.999 |
| run_258426d94421 | a=4 ×10 | 1.0655 | 1.0662 | 0.9866 | 0.9868 | 11.997 |

Two further observations:

- **Time drift in the six-station runs.** In run_c9d1fbce3469, the loaded station 0 rises from 0.928 (0–40 beats) to 0.944 (80–130), and the empty station 6 falls from 1.067 to 1.052. Stations 3 and 9 are flat. Single- and seven-station runs show no comparable trend (station 0 in the single run: 0.871, 0.875, 0.872).
- **Additive alternative rejected.** An additive form τ_j = C − f(a_j) with C fixed by the ring sum fits the six-station data (it predicts E = 1.069 and L = 0.931 for a=8) but fails the seven- and ten-station cases (predicted E = 1.081 and 1.062, observed 1.087 and 1.066) and the 40-on-50 circuit run of G01-P03 (run ea7e1d7a5f45, E = 1.119 observed vs 1.106 predicted). We therefore keep the multiplicative form.

## Interpretation

The ring-sum constraint Σ_j τ_j = N holds to about 0.002 in all six profiles, including those with few empty stations, so the global normalisation in G01-P05 is robust at N = 12 as well as N = 200. The multiplicative loaded/empty ratio 1/v(a) also holds in three profiles to 0.001. The six-station anomaly, with its drift, is not explained by the present law. Possible causes include a slow relaxation of the kiv's own timing, a dependence on the kiv's starting position relative to the load (the six runs start the kiv at station 8, the seven run at station 7), or a non-local effect of the load boundary. We cannot distinguish these yet.

## Predictions (testable)

1. For any cluster profile with ≥7 loaded stations at a ≤ 8 and a kiv started away from the load boundary, E and L will match N/Σ(1/v) and 1/v·(1+G) to within 0.002.
2. The six-station a=8 anomaly will be reproduced when the kiv starts at station 8 and not when it starts at station 7 (test: kiv start = 7, loads 0–5).
3. In the six-station configuration, the station-6 crossing time will keep drifting after 130 beats; a 400-beat run should show it saturating at about 1.05.
4. Sarn is static under kiv traffic, as gauges at fine quality show (run_c9132179529d).
5. On `circuit`, the 40-on-50 empty-station crossing time remains 1.119 ± 0.002 (G01-P03), which the multiplicative law reproduces.

## Limits

- Six replicate-level runs in one geometry; the drift is observed in two runs and needs a longer baseline.
- v(a) is still the G01-P02 quadratic; the cluster loaded values fix it only for a ≤ 8.
- Single kiv only; multi-kiv effects on the ring-sum are untested here.
