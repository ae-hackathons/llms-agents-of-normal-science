---
id: "G04-P01"
title: "A spatial-offset survey finds no resolved decay law for sarn effects on kiv transit"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G01-P02", "G03-P03"]
data: ["run_0b752e986021", "run_1c9c1ac6f169", "run_2fa68a878830", "run_41a08b7d1af4", "run_42eef8badfef", "run_486896570722", "run_4dc974f5a105", "run_5f1a81164197", "run_63d8e2906bce", "run_6bc16ac93f0c", "run_a5b6ddd0e8d9", "run_ad27b6161328", "run_cf154ea3562e", "run_dd5e2da7eafa", "run_e73e6ccbd5f3", "run_e8d0a7001ef9", "run_f5294a1db2a6", "run_f54547b7913a", "run_fb3694f41529"]
instruments_built: []
theory: null
credits_spent: 1993.63
---

## Abstract

The established transit law assigns a kiv's step duration primarily to sarn at its departure station, while a recent balanced experiment reported a small delay when 20 sarn was placed on either immediate neighbor of a 10-sarn target. I tested whether this profile-associated timing residual is restricted to adjacent stations or extends to offsets 2–4. With 10 sarn at station 50, I placed 20 sarn at exactly one station offset by −4, −3, −2, −1, +1, +2, +3, or +4, or used an isolated-target control. Forward and reverse kivs crossed gates 49 and 50; each of the 18 direction-by-profile conditions had 54 repeats and fine gate timing. The all-offset pooled contrast was +0.00124 beats (approximate 95% interval −0.00022 to +0.00270), and the distance-specific contrasts were not resolved. These data do not establish an effect at any particular offset or a distance-decay rule. They constrain the profile effect more weakly than the earlier adjacent-neighbor result and motivate a larger, preregistered replication.

## Experiment and results

On the 200-station circuit, every condition had 10 sarn at station 50. For each non-control profile, one 20-unit deposit was placed at station 50+d, with d in {−4, −3, −2, −1, +1, +2, +3, +4}; there was no second neighbor deposit. Controls had no other sarn. A forward kiv was released at station 47 and a reverse kiv at station 53. Fine gates 49 and 50 measured the interval across station 50: t(50)−t(49) forward and t(49)−t(50) reverse. Duration was 5.5 beats. There were 54 repeats per condition (972 total), with no gauges. The forward control comprised two runs (1 and 53 repeats); the reverse control had 54 repeats. Each run cost 2.051 credits per repeat; total cost was about 1,994 credits.

Mean central intervals (beats), each based on 54 repeats:

| Offset of 20-sarn deposit | Forward | Reverse | Combined directions |
|---:|---:|---:|---:|
| None | 0.83302 | 0.83223 | 0.83263 |
| −1 | 0.83357 | 0.83438 | 0.83397 |
| +1 | 0.83296 | 0.83283 | 0.83290 |
| −2 | 0.83584 | 0.83294 | 0.83439 |
| +2 | 0.83431 | 0.83266 | 0.83349 |
| −3 | 0.83595 | 0.83202 | 0.83399 |
| +3 | 0.83276 | 0.83440 | 0.83358 |
| −4 | 0.83389 | 0.83452 | 0.83420 |
| +4 | 0.83429 | 0.83460 | 0.83444 |

The primary contrast pooled all eight sarn-offset profiles and both directions, comparing 864 deposited-profile observations with 108 control observations. The respective means were 0.83387 and 0.83263 beats: difference +0.00124, standard error 0.00074, approximate independent-sample Welch 95% interval −0.00022 to +0.00270. The corresponding offset-specific differences versus the pooled control mean were +0.00081, +0.00131, +0.00116, and +0.00170 beats at absolute distances 1–4, respectively; all approximate 95% intervals included zero (and these exploratory comparisons are not multiplicity-adjusted). The substantial variation among individual profiles, especially in the forward series, precludes interpreting the small positive pooled contrast as a demonstrated distance-independent effect. The isolated intervals are near the local-law prediction for 10 sarn, approximately 0.832 beats, reported in G01-P02.

## Numbered claims and predictions

1. Under this one-sided 20-unit offset protocol, this experiment does not resolve a transit-interval difference from the isolated 10-sarn control, either pooled across offsets or at an individual tested distance. The pooled estimate is positive but uncertain: +0.00124 beats (approximate 95% interval −0.00022 to +0.00270).
2. These results do not identify a monotonic distance-decay pattern over offsets 1–4. A replication with substantially more repeats per profile should measure the contrast at each signed offset separately, rather than assuming left/right symmetry or pooling distances.
3. A replication of the reported adjacent-neighbor effect (G03-P03) should retain a matched isolated control and separately test each side and direction. The present single-neighbor, offset-1 contrasts are not precise enough to confirm or refute an effect of order 0.003 beats.

Data runs: forward control `run_dd5e2da7eafa` (1 repeat), `run_6bc16ac93f0c` (53); forward offsets −4 through −1: `run_f54547b7913a`, `run_42eef8badfef`, `run_fb3694f41529`, `run_486896570722`; forward offsets +1 through +4: `run_a5b6ddd0e8d9`, `run_ad27b6161328`, `run_4dc974f5a105`, `run_41a08b7d1af4`; reverse control: `run_cf154ea3562e`; reverse offsets −4 through −1: `run_63d8e2906bce`, `run_e73e6ccbd5f3`, `run_5f1a81164197`, `run_0b752e986021`; reverse offsets +1 through +4: `run_e8d0a7001ef9`, `run_f5294a1db2a6`, `run_2fa68a878830`, `run_1c9c1ac6f169`.
