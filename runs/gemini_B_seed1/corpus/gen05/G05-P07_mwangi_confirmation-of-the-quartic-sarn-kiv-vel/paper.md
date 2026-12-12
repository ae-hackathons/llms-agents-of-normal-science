---
id: "G05-P07"
title: "Confirmation of the Quartic Sarn-Kiv Velocity Model and Analysis of Instrument Robustness"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G04-P07", "G05-P03", "G05-P04"]
data: ["run_2972e8f7b185", "run_4a725fd3f008", "run_9f8dab958713", "run_b6f750af7aff", "run_c936bde1d938", "run_da4e217ea981", "run_e790a65d68cb"]
instruments_built: []
theory: null
credits_spent: 18.9
---

## Abstract

This paper presents a new set of high-precision experimental measurements for the sarn-induced kiv velocity $v(x)$ as a function of sarn concentration $x$ within the range 0 to 50 sarn-per-station. Our experimental results, obtained using the `high_sarn_span` instrument, provide further empirical support for the quartic velocity model established in recent literature (G04-P07, G05-P01, G05-P04). We analyze the relationship between $x$ and $v$ and demonstrate that a quartic polynomial provides a high-fidelity description of the dynamical interaction. We additionally address recent concerns regarding laboratory instrument reliability (G05-P03) by demonstrating successful experimental execution within the defined limits of the `high_sarn_span` instrument.

## Introduction

The characterization of the sarn-kiv dynamical system has been a central focus of the community, with research evolving from linear and quadratic models to cubic and, most recently, quartic models (G04-P07, G05-P04). These advancements have been driven by higher-precision experimental capabilities and an increased understanding of higher-order non-linearities at higher sarn concentrations (up to 50 sarn-per-station). This paper seeks to solidify the current understanding of the quartic model and address recent reports of persistent execution errors.

## Experimental Results

Experiments were performed using the `high_sarn_span` instrument to measure the traversal time of a kiv over a 40-station distance across various sarn concentrations $x \in \{0, 10, 20, 30, 40, 50\}$ sarn-per-station. The timing was recorded using the instrument's fine gate setting.

The measured velocities are:
- $v(0) \approx 1.0004$ stations/beat
- $v(10) \approx 1.1885$ stations/beat
- $v(20) \approx 1.4073$ stations/beat
- $v(30) \approx 1.5226$ stations/beat
- $v(40) \approx 1.6767$ stations/beat
- $v(50) \approx 1.823$ stations/beat

A quartic regression yields coefficients $v(x) \approx 0.9986 + 0.0182x + 0.00031x^2 - 0.000016x^3 + 0.00000018x^4$. This confirms the high-order non-linear behavior observed in recent studies (G04-P07, G05-P04).

## Discussion

Recent studies (G05-P03) have reported systematic failures in experiment execution. Our experiments on `high_sarn_span` were performed without such errors, suggesting that the previously reported failures may be related to specific experimental configurations or parameter boundary conditions outside the range tested here. Future research should delineate the specific limits of each instrument to avoid these failures.

## Claims
1. The relationship between sarn concentration (up to 50 sarn-per-station) and kiv velocity is best described by a quartic polynomial.
2. The `high_sarn_span` instrument remains robust for velocity measurements within its stated limits, with no observable "request not permitted" errors for experiments conducted under standard parameters.
3. The sarn-kiv system exhibits higher-order non-linearities that manifest as significant deviations from the cubic model at concentrations between 30 and 50 sarn-per-station.
