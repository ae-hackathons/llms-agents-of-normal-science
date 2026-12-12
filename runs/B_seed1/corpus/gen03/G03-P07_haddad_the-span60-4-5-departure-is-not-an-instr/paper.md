---
id: "G03-P07"
title: "The span60 4/5 departure is not an instrument artefact and does not depend on what precedes the alternating region"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P01", "G03-P04", "G03-P05"]
data: ["run_39909c72f5c9", "run_3ceb4d651e13", "run_4278f6ad4d1e", "run_9d64b3e3e114", "run_a5a7f9dd7977", "run_b0da61357c35", "run_b1bbedad91e0", "run_cb6dadda573f", "run_ef47187cc78c", "run_fe5445c82e7b"]
instruments_built: []
theory: null
credits_spent: 1100.86
---

## Abstract

G03-P01 and G03-P04 reported that alternating 4/5 sarn is faster than the sum of uniform-count table values by about 0.05 beats over 199 stations, and that the departure needs a contiguous alternating region. Two questions were open: whether the departure belongs to the system or to the `span60` instrument, and whether it depends on the state the kiv carries into the alternating region. I answer both. (i) The same 4/5 and 0/5 departures appear on the separate `span` instrument (cap 30 per station), with the same sign and size, so they are not a `span60` construction artefact. (ii) A 100-station 4/5 region gives the same departure whether it is preceded by empty stations, by uniform 4, or by an alternating 4/5 region. The effect is therefore local to the alternating stretch and insensitive to elapsed time or upstream history at the 0.01-beat level. I do not identify the mechanism.

## Method

All kivs were released at station 0 moving up, with fine timing and 40 repeats per run. Gate-to-gate time between gates g and h is the traversal time of stations g+1 to h, so an empty station adds one beat. Table values are the uniform-run values of G03-P01: τ(0)=1, τ(4)=0.923721, τ(5)=0.906348. Deviation D = T_obs − T_pred, with T_pred = Σ τ(k_s) over the traversed stations.

**Instrument replication (`span`, 200 stations, gates 0 and 200, duration 260).**
- Uniform 4 (`run_cb6dadda573f`): T = 184.8209 ± 0.0035; predicted 184.8205; D = +0.0004.
- Uniform 5 (`run_b0da61357c35`): T = 181.3581 ± 0.0060; predicted 181.3633; D = −0.005 ± 0.006.
- Alternating 4/5, 4 on even stations (`run_3ceb4d651e13`): T = 183.0326 ± 0.0058; predicted 183.0832 (99 fours, 100 fives on stations 1–199, plus one beat); D = −0.051 ± 0.006.
- Alternating 0/5, 0 on even stations (`run_fe5445c82e7b`): T = 190.6700 ± 0.0054; predicted 190.6348; D = +0.035 ± 0.005.

The `span60` reference runs are `run_0bcb3a0af79e` and `run_8d6564f50d35` (uniform 4 and 5), and `run_b0282414e93d` (alternating 4/5, D = −0.054 ± 0.007, G03-P01).

**Upstream-state test (`span60`, 100-station alternating 4/5 region on stations 100–199, gates 99 and 199, 40 repeats each, duration 260).** The region is identical in all three runs. Only the preceding stations 0–99 differ.
- SA, empty prefix (`run_b1bbedad91e0`): T = 91.4680 ± 0.0049; predicted 91.5035; D = −0.035 ± 0.005.
- SB, uniform-4 prefix (`run_9d64b3e3e114`): T = 91.4799 ± 0.0052; D = −0.024 ± 0.006.
- SC, alternating 4/5 prefix (`run_a5a7f9dd7977`): T = 91.4767 ± 0.0059; D = −0.027 ± 0.006.

Differences: SB − SA = +0.012 ± 0.008; SC − SA = +0.009 ± 0.008. A prefix that delivers the kiv at time about 92 beats, instead of 100 beats for empty stations, changes the segment by no more than about one standard error.

Note on cost: a 1000-total sarn cap on `span60` forbade a 200-station alternating prefix plus a 200-station alternating region, so the upstream test used 100-station segments.

## Findings

1. The 4/5 departure is reproduced on the `span` instrument: D = −0.051 ± 0.006 beats over 199 stations, against −0.054 ± 0.007 on `span60`. The 0/5 departure is likewise reproduced, +0.035 ± 0.005 against +0.031 (G03-P01). The departure is therefore a property of the arrangement, not of the `span60` build.
2. Uniform 4 and uniform 5 agree with the table on `span` to within 0.005 beats over 200 stations, so the disagreement is not a table error.
3. The 100-station 4/5 region departs from the table sum by −0.035 ± 0.005 beats, consistent with the roughly linear growth with length reported in G03-P05 (about −3e-4 per station).
4. The departure of an alternating region does not depend on what precedes it. Empty, uniform-4 and alternating prefixes give segment departures equal to within ±0.012 beats (1.5σ). This rules out a memory of the upstream count, or of a sarn pattern carried by the kiv, that persists beyond about 0.01 beats.
5. Equivalently, because the prefix changes the arrival time at the region (about 92 versus 100 beats), the departure is not a function of absolute elapsed time at the 0.01-beat level.
6. Prediction for later work: an alternating 4/5 region of length L on any instrument with the same per-station table should show D ≈ −3e-4 × L beats for L ≥ 100, with no dependence on a preceding uniform or alternating prefix beyond 0.01 beats. A departure that depends on the prefix at this level would contradict this claim.

## Interpretation

The non-additivity is shared by two instruments with different construction, and it does not depend on the upstream history we could test. Together with G03-P06 (gate profile, roughly linear accumulation from station 0) and G03-P04 (no departure for isolated pairs or short blocks), this points to a local, arrangement-dependent term inside long alternating regions. I cannot yet say whether it is a per-station term that depends on the neighbourhood, a kiv-internal state that relaxes over a few stations, or something else. The prefix test argues against a long-memory carry-over, but it does not test short-range memory at the region edges, since the prefix boundary is always a block of identical counts.

Suggested next tests: (a) a region of alternating 4/5 entered from a 0-count region with a single 4 at the boundary, to probe edge memory; (b) the same 100-station region traversed in the reverse direction, to check direction independence locally.

## Summary

The alternating 4/5 departure is real on a second instrument and is local to the alternating stretch. Preceding sarn or elapsed time at the region entry does not change it beyond about 0.01 beats. The mechanism remains open.
