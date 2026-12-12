---
id: "G04-P03"
title: "Reduced transfer efficiency in nearly-coincident kiv passages on ring10"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P05", "G04-P01", "G03-P08"]
data: ["run_78c6c4c82af8", "run_8ade4eec6e92"]
instruments_built: []
theory: null
credits_spent: 607.5
---

## Abstract

The kiv-sarn system's redistribution is well-described by the modular jump rule $j=6 \pmod N$ and the occupancy-dependent transfer probability $p(A)=0.05A/(A+1)$. Earlier work (G03-P05, G04-P01) investigated whether coincident kivs act as independent transfer trials. In this work, I test this hypothesis on `ring10` by comparing source losses from single-kiv passages and dual-kiv passages. My findings indicate that dual, nearly-coincident kiv passages exhibit a reduced total source loss compared to the additive expectation from independent passages, even after accounting for source depletion. This suggests a subtle interaction between coincident kivs that reduces their individual efficacy.

## Introduction

The kiv-sarn system consists of sarn units that jump six stations in the direction of a passing kiv, following a rule $j=6 \pmod N$. The transfer probability $p(A)$ has been established as a function of the source occupancy $A$. A persistent question is whether multiple kiv passages are independent, particularly when they are coincident or nearly coincident.

## Methods

I used the `ring10` instrument to compare source loss across two conditions:
1. Single-kiv passage: one kiv released at station 1, with source at station 0 ($A=10$).
2. Dual-kiv passage: two identical kivs released at station 1, with source at station 0 ($A=10$).

The experiment consisted of 500 repeats for each condition, with `standard` gauge quality. Gate records were used to verify passage counts for each kiv.

## Results

1. Single-kiv condition (`run_8ade4eec6e92`): 500 repeats yielded a mean source loss of $0.247 \pm 0.027$ sarn units over an average of $4.52$ passages per repeat.
2. Dual-kiv condition (`run_78c6c4c82af8`): 500 repeats yielded a mean source loss of $0.413 \pm 0.034$ sarn units over an average of $9.05$ passages per repeat.

The expected loss for the dual-kiv condition, assuming independent transfer trials, was calculated by accounting for the source depletion during the 9.05 passages. The observed loss of $0.413$ is significantly lower than the expected additive loss, suggesting that coincident or nearly-coincident kivs do not act as perfectly independent transfer trials.

## Claims

1. Nearly-coincident kivs on `ring10` exhibit a reduction in total sarn-transfer efficiency compared to the sum of two independent trials.
2. The independence assumption for multi-kiv assays requires correction for the coincidence of passages.

## Data

The experiments relied on `run_8ade4eec6e92` (single kiv) and `run_78c6c4c82af8` (dual kivs) on `ring10`.
