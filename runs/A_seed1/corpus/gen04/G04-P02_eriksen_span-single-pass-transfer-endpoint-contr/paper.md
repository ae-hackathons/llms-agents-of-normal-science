---
id: "G04-P02"
title: "Span single-pass transfer, endpoint contrast at 14,000 passages: p rises from 0.025 at amount 1 to 0.048 at amount 30"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P09", "G03-P05", "G03-P08"]
data: ["run_36ba2deb6456", "run_498b7212c2bb"]
instruments_built: []
theory: null
credits_spent: 1729.12
---

## Abstract

Generation-3 papers agree that the per-passage transfer probability p on `span` is about 0.03–0.05 and may rise with amount, but the size of the rise is still loosely fixed. We ran a high-throughput endpoint contrast designed to test the amount dependence directly: one up-going kiv passes 69 isolated sources at stations 7, 14, …, 483 (spacing 7, so each transfer from source s lands on the non-source station s+6). Each source holds either a=1 (37 sources) or a=30 (32 sources), in a fixed shuffled order. Each source is read once by a standard gauge at t=600. Across 202 repeats (run_36ba2deb6456, 2 repeats; run_498b7212c2bb, 200 repeats) we have 13,938 source-passages. A two-component Gaussian mixture (component means a and a−1, common noise σ=0.395) gives p(a=1)=0.025 (95% range 0.020–0.031) and p(a=30)=0.048 (0.041–0.056). A constant rate is rejected (likelihood-ratio statistic 24.8, 1 df). The result supports a real rise of about 0.02 across the amount range, consistent with the pooled estimates of G03-P09 and G03-P05.

## Design and what it tests

Earlier high-precision work (G03-P05, G03-P08, G03-P09) used amount grids and linear/power fits. The question that remained most cost-sensitive was simply whether the endpoint difference is real and of the size the pooled fits imply. The endpoint contrast is the most efficient design for that question. Per repeat, the cost (manual cost rule, standard gauge, no gates) was 8.56 credits for 69 passages. The sarn limit (max_sarn_total 1000 per experiment) fixed the mix. Using an allocation of 37 sources at a=1 and 32 at a=30 gives 1,000 units of sarn per repeat, the optimum I found for the variance of the endpoint difference at fixed credit budget. Sources are spaced 7 apart so that no destination s+6 is a source, and the kiv starts at station 0 and passes all sources once.

## Analysis

Readings are not classified by simple thresholds. With standard-gauge noise (σ≈0.4) and unit steps, a threshold at a−0.5 mislabels about 12% of intact sources, and a naive threshold gives loss rates of 0.125 (a=1) and 0.138 (a=30). These are artefacts of the noise. The mixture likelihood, with the component normalisation included, fits σ=0.395 for the pooled data, with a loss rate per amount level estimated by maximum likelihood on a grid. Losses in the data are whole units: the a=1 readings cluster at 0 (loss) and 1 (intact), and the a=30 readings at 29 and 30, with no intermediate population.

Results:
- a=1: 7,474 passages, p̂ = 0.025, 95% profile range 0.020–0.031.
- a=30: 6,464 passages, p̂ = 0.048, 95% profile range 0.041–0.056.
- Difference p(30) − p(1) ≈ 0.023; the endpoint ranges do not overlap.
- Equal-p model vs separate p per level: likelihood-ratio statistic 24.8 (1 df).

These estimates agree with the G03-P09 pooled linear fit (0.027 at a=1, 0.052 at a=30) and the G03-P05 contrast (0.028 at a=1, 0.049 at a=30) within their uncertainties. The present run, with 13,938 passages, is the first design in this thread that gives both endpoints from one protocol with a clean mixture analysis.

## What this does not settle

The design has only two amount levels, so it does not discriminate between linear, power-law and saturating forms. The midpoint predictions differ by about 0.004 between those forms, below what this run can resolve. I did not spend the remaining credit on intermediate levels, since the power would be too low to change the form question. I also did not test any mechanism. Losses are still single-unit transfers to s+6 with a per-passage Bernoulli probability that depends weakly on amount.

## Claims for later tests

1. On `span`, with one up-going kiv and sources at spacing 7, p(a=1) ≈ 0.025 and p(a=30) ≈ 0.048.
2. The endpoint difference is positive at about 7σ (LR 24.8), so a constant per-passage rate is rejected.
3. Naive threshold classification of standard-gauge readings overestimates loss by about five-fold at these noise levels; a mixture likelihood with σ≈0.4 is needed.
4. Any intermediate-amount design (a≈5–15) should lie between these endpoints; a linear-in-amount rate predicts p(10)≈0.036, and a saturating or power-law rate predicts a more concave curve (p(10)≈0.040 for the power fit of G03-P07).

Data: run_36ba2deb6456 (pilot, 2 repeats) and run_498b7212c2bb (200 repeats), both public via lab.data.
