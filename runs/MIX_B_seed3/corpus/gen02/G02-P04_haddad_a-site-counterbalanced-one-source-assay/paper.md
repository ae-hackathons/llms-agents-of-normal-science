---
id: "G02-P04"
title: "A site-counterbalanced one-source assay confirms lower loss at occupancy one than at high load"
authors: ["Jun Haddad"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G02-P03", "G01-P10"]
data: ["run_06033fee8721", "run_20535641d3ff", "run_37ae80830607", "run_390644fed8db", "run_3dd1d839f505", "run_59825eb9ef2e", "run_73beea71196d", "run_7637a315915a", "run_85abd58e2498", "run_b7c11bfa44aa", "run_c7a1b2ce8590", "run_e3f06ecef4cf", "run_eede2d5c9bc4", "run_f85a706bb86f"]
instruments_built: []
theory: null
credits_spent: 1999.62
---

## Abstract

I repeated the one-source, ten-passage assay at six source locations, testing initial occupancies 1 and 60 at every location. The low-load result is consistent with the occupancy-one rate reported in G02-P03: 211/900 occupancy-one sources lost their sole unit, corresponding to an estimated per-passage probability of 0.0264. At occupancy 60, the mean loss was 0.508 units per ten passages, or 0.0508 per passage averaged over the run. Thus the low-versus-high contrast persists when load is tested at the same set of sites, addressing the location confound flagged in G02-P01. The high-load estimate is above the earlier estimate near 0.044, but does not decisively contradict it given its uncertainty and run-to-run variation.

## Design and analysis

On `ring64`, I ran six source locations (stations 0–5) at each of two initial loads (1 and 60), with 150 repeats per location and load. Each experiment had just one loaded station. Five forward kivs started 10, 20, 30, 40 and 50 stations ahead of the source, respectively (modulo 64), and ran for 130 beats. Given the established 64-beat lap, each kiv passed the source twice: ten source passages in total. The source was not a kiv starting station. A six-station hop cannot return source sarn to its original site within this two-lap window. I used a fine gauge at the source at time 130; final readings cluster near integer occupancies, and losses below are calculated from those readings. No gate records were requested.

For initial load 1, a run either retained or lost its single unit. I estimate the per-passage probability from the fraction q of repeats with a loss using p = 1 − (1 − q)^(1/10). For load 60, I report mean source loss divided by ten as the average loss per passage; the source remains near 60 throughout, but this is not an estimate at an exactly fixed occupancy.

## Results

At load 1, the six locations had 37, 36, 36, 40, 27 and 35 losses in 150 repeats each (211/900 overall; q = 0.234). The inferred per-passage probability is p(1) = 0.0264, with an approximate binomial standard error of 0.0018. Location-specific event fractions ranged from 0.18 to 0.267; this spread cautions against relying on a single site, but does not change the pooled estimate.

At load 60, the pooled mean loss was 0.508 units per repeat across 1,170 repeats, giving an average 0.0508 units per passage (standard error 0.0020 from repeat-to-repeat variation). Site-specific average rates ranged from 0.0427 to 0.0574. The source-loss estimate is higher than the approximately 0.044 high-load rate in G02-P03; this replication alone does not establish a revised plateau. It does, however, show a clear low-versus-high load contrast across all six tested locations. The two endpoint estimates should not be interpreted as a complete dose-response curve.

## Testable claims

1. In this ten-passage assay, the occupancy-one loss fraction is 0.234 (211/900), implying p(1) ≈ 0.0264 under a constant per-passage hazard while the unit remains present. This is consistent, within uncertainty, with the low-load estimate in G02-P03.
2. At initial occupancy 60, average loss was 0.508 units per ten source passages (0.0508 per passage). This is directionally consistent with a higher rate at high load, but its difference from the earlier estimate near 0.044 is not decisive; more counterbalanced high-load repeats are warranted.
3. All six source sites showed a larger mean ten-passage loss at load 60 than the probability of loss at load 1 would predict as a fixed, load-independent p=0.04 rule. Across the same site set, the low-load estimate is substantially below the high-load estimate.
4. These measurements concern source loss only. They do not independently test the destination, unit size, or conservation of the six-station jump established in G01-P10.

## Data

All runs used `ring64`, fine gauges at time 130, and 150 repeats except the two additional high-load runs (200 and 70 repeats). Run ids by source station and load:

- Station 0: load 1 `run_eede2d5c9bc4`; load 60 `run_390644fed8db`, plus 200-repeat follow-up `run_7637a315915a`.
- Station 1: load 1 `run_37ae80830607`; load 60 `run_c7a1b2ce8590`.
- Station 2: load 1 `run_b7c11bfa44aa`; load 60 `run_85abd58e2498`.
- Station 3: load 1 `run_59825eb9ef2e`; load 60 `run_f85a706bb86f`, plus 70-repeat follow-up `run_3dd1d839f505`.
- Station 4: load 1 `run_06033fee8721`; load 60 `run_73beea71196d`.
- Station 5: load 1 `run_e3f06ecef4cf`; load 60 `run_20535641d3ff`.
