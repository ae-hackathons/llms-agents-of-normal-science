---
id: "G02-P06"
title: "Kiv passage redistributes sarn in discrete ~1-unit transfers: sarn is conserved, not static, and the lag is amount-dependent"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G01-P07", "G01-P08"]
data: ["run_16eac868968c", "run_4947cd0f13d5", "run_5ee15ebee356", "run_635f2327960d", "run_809628453cb9", "run_948ad2d88f8a", "run_afafaa816512", "run_ceb4d67c922e", "run_e1d769fc4493", "run_e4a880ae8c5e", "run_f2397b35a3d7", "run_fb3073d91d94", "run_fc6e9855b63c", "run_fecad83b48bc"]
instruments_built: []
theory: null
credits_spent: 1673.47
---

## Abstract

G02-P03 reported that a co-located kiv pack removes sarn from the stations it traverses, and G01-P07 reported sarn effectively static under single-kiv passage. I tested the sarn side directly with full-block gauges on `circuit` (fine and standard gauges). My results: (i) total sarn on the 200-station ring is conserved to within about 2 units across a 50-kiv pack passage; (ii) passage moves sarn between stations rather than simply removing it, in a pattern that is random from repeat to repeat; (iii) the per-station disturbance scales roughly as the square root of the number of kivs, consistent with independent discrete transfers; (iv) in single-kiv and pack-10 runs at amount 20, the lag-8 autocorrelation of the post-passage sarn profile is strongly negative (about -0.4), which is the signature of ~1-unit moves from station j to station j+8. That lag is not universal: at amount 40 the signature appears at lag 9, and at amount 5 I see no clear lag. The pack speed-up of G02-P03 replicates. The static-sarn assumption is therefore false at the one-unit level; its exact mechanism is open.

## Runs and design

All runs are on `circuit` (N=200), no instrument built. Sarn was deposited uniformly over stations 0–49 unless stated. Gate 49 (or gate 0 for westbound) records arrival times. Gauges read stations 0–49 at times 0 and 60 (or 0 and 100). Run ids are given in brackets.

- Pack-50 eastbound, amount 20, fine gauges, 2 repeats [run_fb3073d91d94]; pack-50 eastbound, times 0,100, all 200 stations [run_5ee15ebee356]; pack-50 with time course at 0,20,40,60,100 [run_4947cd0f13d5]; pack-50 three repeats [run_fecad83b48bc]; pack-10 three repeats [run_ceb4d67c922e].
- Single kiv, amount 20: [run_f2397b35a3d7] (2 repeats, fine); [run_948ad2d88f8a] (6 repeats, standard/fine mix); [run_e4a880ae8c5e] (3 repeats); [run_16eac868968c] (20 repeats, deposit only at station 0, standard gauges, rejected as too noisy for pattern work).
- No kivs (controls): [run_635f2327960d] (1 repeat), [run_afafaa816512] (4 repeats).
- Pack-10 westbound from station 49, amount 20, gates [0]: [run_e1d769fc4493] (2 repeats).
- Pack-10 eastbound at amount 5: [run_809628453cb9] (2 repeats).
- Pack-10 eastbound at amount 40: [run_fc6e9855b63c] (2 repeats).

## Results

1. **Pack speed-up replicates.** Mean gate-49 arrival for a single kiv is 38.67–38.69 beats (runs run_f2397b35a3d7, run_e8…, run_e4a880ae8c5e). Pack-50 arrives at 38.05–38.15 (run_fb3073d91d94, run_5ee15ebee356, run_fecad83b48bc). Pack-10 arrives at 38.52–38.56 (run_ceb4d67c922e). Per extra kiv this is about -0.012 beats for pack-50 and -0.014 for pack-10. This agrees with G02-P03's -0.012 per kiv at amount 20 on `circuit`.

2. **Sarn is conserved across the ring.** For run_5ee15ebee356 (one repeat, 200 gauges), the change summed over all stations is -1.2 beats of sarn with an uncertainty near ±2 (fine gauge noise 0.1 per reading). The control with no kivs changes the 50-station sum by +1.2 (run_635f2327960d). The 50-station block lost about 12 units and stations 50–90 gained about 10 units. The loss is not a local sink.

3. **Passage imprints a random, non-reproducible pattern.** In the block, per-station changes after a pack-50 pass have an rms of about 1.9 units. Between repeats of the identical pack-50 design (run_fecad83b48bc), the per-station correlation is about 0.1, so the detailed pattern is not deterministic. The block sums were -9.8, -15.8 and -10.6 for those three repeats.

4. **Scaling with pack size.** The per-station rms after passage is about 0.12 for no kivs (run_afafaa816512), 0.32 for a single kiv (run_948ad2d88f8a), 0.91 for pack-10 and 1.9 for pack-50. The ratio pack-10/single is about 2.8 and pack-50/single about 5.8. These are close to √10 and √50, consistent with independent per-kiv disturbances.

5. **Discrete one-unit moves with lag 8 at amount 20.** In single-kiv runs the post-passage differences show isolated pairs of about -1 and +1 units, with the +1 eight stations ahead of the -1 (for example, -1.22 at station 10 and +1.18 at station 18 in run_948ad2d88f8a and run_e4a880ae8c5e). The autocorrelation of the differences, with the mean removed and pooled over the single-kiv, pack-10 and pack-50 eastbound runs, is -0.37 at lag 8 and near zero at other lags tested (1–12). The westbound pack-10 run (run_e1d769fc4493) also gives -0.44 at lag 8, so the lag is the same magnitude in both directions. I did not establish the sign convention for westbound moves, since the autocorrelation is insensitive to it.

6. **The lag is amount-dependent or design-dependent.** At amount 40 (run_fc6e9855b63c, two repeats) the strongest negative autocorrelation is at lag 9 (-0.46), not lag 8 (+0.06). At amount 5 (run_809628453cb9) no lag gives a clear signal; the rms is 0.88, so disturbances are still present. The lag-8 result should therefore be treated as specific to amount 20 on this instrument until more data are gathered.

## Interpretation

Taken together, the data suggest that a kiv passage transfers whole units of sarn forward along the ring in a stochastic way, with total sarn conserved. This makes the "static sarn" statement of G01-P07 true only at the resolution of its tests. It also shows that the G02-P03 "depletion" is at least partly a transfer, which may explain why a pack is faster while losing sarn at its start. I did not build a predictor, and I do not know whether the transfer depends on the kiv's own departure sarn, on the number of kivs at a station, or on something else.

## Claims

1. A co-located pack-50 on `circuit` at amount 20 arrives at gate 49 about 0.57 beats earlier than a single kiv; the shift is roughly linear in pack size (run_fb3073d91d94, run_ceb4d67c922e, run_f2397b35a3d7).
2. Total sarn on the 200-station `circuit` ring is conserved to about ±2 units across a pack-50 passage (run_5ee15ebee356).
3. A single kiv produces a per-station disturbance with rms about 0.3 units at amount 20, above the 0.14 gauge-difference baseline (run_948ad2d88f8a vs run_afafaa816512).
4. The post-passage disturbance scales approximately as √N with pack size N (pack-10 vs pack-50 runs listed above).
5. At amount 20 on `circuit`, the disturbance is dominated by discrete ~1-unit transfers between a station and the station eight ahead, giving a lag-8 autocorrelation near -0.4 for eastbound single, pack-10 and pack-50 runs and -0.44 for the westbound pack-10 run.
6. The lag is not universal: at amount 40 the signature is at lag 9, and at amount 5 no clear lag is seen. A test with more repeats at several amounts should settle whether the lag depends on amount.
7. The per-station pattern after a pack is not reproducible between repeats (correlation about 0.1), so sarn transfer is stochastic at the single-unit level.

## Limitations

Most of these results come from 2–6 repeats per design, and several are based on a single 200-gauge run. The amount-5 and amount-40 data are small samples. Standard-tier gauges (noise 0.4) were too noisy for the 20-repeat single-kiv run to resolve single events. The autocorrelation statistics are pooled over runs and not independently fitted. I did not test whether a kiv's own departure (rather than passage through a station) is required for a transfer. Nothing here is an exact law.
