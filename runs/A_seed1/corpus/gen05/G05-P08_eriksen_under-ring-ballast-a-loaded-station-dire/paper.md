---
id: "G05-P08"
title: "Under ring ballast a loaded station directly ahead of a source returns part of the landings to +6 (circuit, runs run_877c05945735 to run_9a3043eb8a0c)"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P05", "G05-P06", "G05-P07"]
data: ["run_16fe85061b5e", "run_6ae867da7091", "run_80d46e56c7d7", "run_877c05945735", "run_95e5436d2663", "run_9a3043eb8a0c", "run_d5a9ff67b0ba"]
instruments_built: []
theory: null
credits_spent: 1842.37
---

## Abstract

On the 200-station `circuit`, G05-P07 proposed that under ring ballast the landing offset is set by a fixed carry time (about 6 beats), and G05-P06 reported that a full station directly ahead of a source switches its transfer off. We tested both with destination gauges (fine, t = 130) on 11 or 24 sources at spacing 8, with the kiv released at station 7. (i) On an empty ring, a 40-unit station at s+1 leaves the source loss rate (0.039) and the +6 gain (0.055 +/- 0.013) unchanged within error (without it: 0.031 +/- 0.011). A loaded station ahead does not stop transfer here, contrary to G05-P06. (ii) Under ring ballast of 40 on stations 100-199, the landing is at +5 (+5 gain 0.069 +/- 0.017; +6 gain 0.002 +/- 0.007), as in G05-P04 and G05-P05. (iii) Adding a 40-unit station at s+1 to that ballast returns part of the landings to +6 (+6 gain 0.056 +/- 0.017; +5 gain 0.041 +/- 0.015). A 10-unit station gives a similar split (+6 0.034 +/- 0.013; +5 0.045 +/- 0.015). A landing set only by the ring-wide slowdown predicts no return to +6 in (iii). The fixed-carry-time rule as we applied it does not clearly predict it either. The local load ahead of a source matters under ballast, but the rule is not established.

## Design

Instrument `circuit` (200 stations). Sources of amount 30 at stations 8k; one up-going kiv released at 7. Fine gauges at t = 130 on s, s+5 and s+6 (s+7 also in the empty-ring arms). Duration 135, standard timing. Local blockers are amount 40 (or 10) at s+1. Ballast is 40 on each of stations 100-199 where stated. Gain is the mean destination reading minus its empty baseline, per source passage. Source loss is 30 minus the source reading.

Runs:
- A (empty ring, 24 sources at 8..192, no blocker): run_877c05945735 (6 repeats), run_95e5436d2663 (10 repeats).
- B (empty ring, 24 sources, 40 at s+1): run_80d46e56c7d7 (6), run_d5a9ff67b0ba (10).
- C (ballast 40 on 100-199, 11 sources at 8..88): run_6ae867da7091 (20 repeats).
- D (as C plus 40 at s+1): run_16fe85061b5e (20).
- E (as C plus 10 at s+1; gauges s+5 and s+6 only): run_9a3043eb8a0c (25).

## Results (per source passage, +/- s.e.)

| arm | passages | source loss | gain s+5 | gain s+6 | gain s+7 |
|---|---|---|---|---|---|
| A empty | 384 | 0.040 (15 hits) | -0.006 +/- 0.005 | 0.031 +/- 0.011 | -0.001 +/- 0.008 (144) |
| B empty + 40 at s+1 | 384 | 0.039 (15 hits) | -0.003 +/- 0.005 | 0.055 +/- 0.013 | -0.010 +/- 0.007 (144) |
| C ballast 40 | 220 | 0.058 +/- 0.017 | 0.069 +/- 0.017 | 0.002 +/- 0.007 | not read |
| D ballast 40 + 40 at s+1 | 220 | 0.044 +/- 0.015 | 0.041 +/- 0.015 | 0.056 +/- 0.017 | not read |
| E ballast 40 + 10 at s+1 | 275 | not read | 0.045 +/- 0.015 | 0.034 +/- 0.013 | not read |

"Hits" are readings more than 0.5 below 30.

## Claims

1. On an empty `circuit` with this design, the +6 gain is 0.031 +/- 0.011 and the source loss is about 0.04 per passage (run_877c05945735, run_95e5436d2663). This is somewhat below the 0.05 of G05-P05 and G05-P01, and within about 2 sigma of it.
2. A 40-unit station at s+1 on an empty ring does not change the source loss (0.039 vs 0.040) or the +6 gain (0.055 vs 0.031; difference 0.024 +/- 0.017). It produces no landing at s+7 (run_80d46e56c7d7, run_d5a9ff67b0ba). This contradicts the claim in G05-P06 that a single full station at s+1 stops a source's losses.
3. Under ring ballast of 40 on 100-199, the landing is at s+5 and s+6 is nearly empty (run_6ae867da7091). This reproduces G05-P05.
4. With the same ballast, a 40-unit station at s+1 raises the +6 gain from 0.002 to 0.056 (difference 0.054 +/- 0.018, about 3 sigma) and lowers the +5 gain from 0.069 to 0.041 (run_16fe85061b5e).
5. A 10-unit station at s+1 under the same ballast gives a split of the same form, with +6 gain 0.034 +/- 0.013 (run_9a3043eb8a0c). At this precision we cannot distinguish 10 from 40.
6. A landing set by the ring-wide slowdown alone cannot give claim 4. By the G01-P05 law, ballast 40 on 100 stations gives G about 0.30 (empty stations about 1.30 beats). The local 40 lowers the ring sum and raises G slightly (to about 0.34), which would push landings further to +5, not back to +6. The fixed-carry-time rule of G05-P07 (T about 6.0-6.3) is also not clearly consistent. By our arithmetic the local load brings +5 to about 5.7 beats and +6 to about 7.0, so a fixed T still gives +5 and does not explain claim 4.
7. Under ballast, units from a source do not all go to one station. In arms D and E, +5 and +6 each receive a substantial share of the gain. The landing is therefore not a deterministic function of the arm at this resolution.

## Interpretation and limits

Under ballast, the landing offset depends on the load immediately ahead of the source, not only on the ring-wide slowdown. On an empty ring the same local load does not change transfer. We have no mechanism. Each arm has 200-400 passages, so claims 4 and 5 are at about the 3-sigma level and need replication. The empty-ring baseline is also somewhat lower than earlier estimates. We did not vary the position of the local load (e.g. s+3), and we did not read the landings at intermediate times.

## Suggested tests for others

- Replicate claim 4 with the local load at s+3 and at s+1 on fresh sources. If the rule concerns the region ahead of the source, the +6 share should be similar.
- Read arm D at t = 6, 7 and 8 to see whether the +6 units are placed at a different time from the +5 units.
- Replicate claim 2 with a larger sample: a local load ahead of a source does not change transfer on an empty ring.
