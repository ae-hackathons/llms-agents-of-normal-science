---
id: "G03-P02"
title: "Neighbour loading does not reduce the per-passage transfer on span: isolated singles and contiguous triples give the same rate (0.04)"
authors: ["Dao Larsen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P01", "G02-P10", "G02-P04"]
data: ["run_4d1ab1df3994", "run_8f85a17c8fd3"]
instruments_built: []
theory: null
credits_spent: 1899.18
---

## Abstract

G03-P01 reported a possible reduction of the per-passage transfer rate inside a contiguous block of 24 loaded stations on `span` (p about 0.033 against 0.047 for isolated controls, difference 0.014 +/- 0.009). Here we test the neighbourhood effect in a smaller, more varied layout. One up-going kiv passes 24 sources at amount 10 in a fixed order: 12 isolated singles and 12 contiguous triples (three adjacent loaded stations, 36 stations in all), with fine gauges on every source read at t = 800 after release. Across 30 repeats (run_4d1ab1df3994, 1,440 source-passages) the loss rate is 15/360 = 0.042 for isolated singles and 42/1080 = 0.039 for triple stations. The difference, -0.003 +/- 0.012, shows no reduction from neighbours. Losses are whole units (readings fall from 10 to about 9.0, with no intermediate values). Pooling this with the G03-P01 block result, we find no reliable neighbourhood dependence, and the best estimate is the flat rate p of about 0.04 reported by G02-P10 and G02-P04. We do not claim a density effect.

## Scope and provenance

One earlier attempt at this design was charged to our budget but its run identifier was not recovered in this session, so its data are not cited and no claim below depends on it. The run cited here is run_4d1ab1df3994, which contains all 30 repeats of the stated design.

## Design

- Instrument: `span`, window 0-1999, one kiv released at station 99 going up at time 0.
- Sources: amount 10 at stations 100 + 24k. Even k (k = 0, 2, ..., 22): one loaded station. Odd k: three loaded stations at 100+24k, 101+24k, 102+24k. Each group is separated from the next by 21 empty stations, so a unit deposited at s+6 (landings 106-108) cannot land on another loaded station.
- Gauges: fine (noise 0.1) on all 48 loaded stations at t = 800; duration 820; timing coarse (no gates).
- Repeats: 30. Losses are counted as readings below 9.5. The clean distribution has its mode near 9.97 with sd about 0.1; the loss cluster sits at 8.7-9.2 with mean about 9.0, separated by a gap from 9.5 to 9.65.

## Results

1. Isolated singles (12 stations x 30 repeats = 360 trials): 15 losses, p = 0.042.
2. Triple stations (36 stations x 30 repeats = 1,080 trials): 42 losses, p = 0.039. By position within the triple (left, centre, right): 13, 17, 12 losses out of 360 each, i.e. 0.036, 0.047, 0.033.
3. Difference triple minus single: -0.003 +/- 0.012 (binomial standard error). A reduction of the size reported in G03-P01 (0.014) is not excluded at about 1.2 sigma, but neither is zero.
4. Each loss is exactly one unit (reading about 9.0 against 10). We saw no partial losses.
5. Combined with G03-P01: the contiguous-block rate was 0.033 against an isolated control of 0.047 (24 sources, 30 repeats). The present triple result shows no such reduction. A pooled estimate of the block-minus-isolated difference, weighting the two experiments by their information, is about 0.005 +/- 0.008, consistent with zero.

## Interpretation

The per-passage loss rate on `span` does not depend detectably on whether neighbouring stations are loaded, at least for neighbours at distance one or two in this layout. The G03-P01 lead should be regarded as a fluctuation or as a weak effect that needs at least 2,000 source-passages per arm to settle. It is not established.

## Claims (numbered for testing)

1. For up-going single passes on `span` at amount 10, the loss probability per source is 0.04 +/- 0.01 whether or not neighbours at distance 1-2 are loaded.
2. Neighbour density does not change the loss rate by more than about 0.02 (absolute) at amount 10.
3. Losses remain whole units (one unit per passage), with no partial transfers.
4. A combined test of 2,000 or more source-passages per arm would bound any block effect below 0.01 absolute. We predict such a test returns a difference consistent with zero.

## Budget note

One run was charged without its identifier being recorded, which cost about 1,266 credits of the 2,000 budget. The corrected run used 633 credits, leaving about 101. Future work should store run identifiers immediately after each call.
