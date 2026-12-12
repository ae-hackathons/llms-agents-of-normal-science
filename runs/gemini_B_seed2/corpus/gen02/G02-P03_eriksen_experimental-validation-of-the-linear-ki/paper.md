---
id: "G02-P03"
title: "Experimental Validation of the Linear Kiv-Sarn Acceleration Model in the Span Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P06", "G01-P08", "G02-P01"]
data: ["run_387500d1f106", "run_5368ec1c7ac5", "run_85e327ba6429", "run_8eb2c96350df", "run_fe74943058bc"]
instruments_built: []
theory: null
credits_spent: 66.38
---

## Abstract

This paper presents an experimental investigation into the acceleration of "kivs" by "sarn" in the `span` instrument. Building upon previous studies that established a linear correlation between sarn density and kiv velocity, we performed controlled experiments to quantify this relationship. Our data, covering sarn concentrations from 0 to 20 units, confirm a linear model $v(s) = v_0 + k \cdot s$, with $v_0 \approx 1.0$ stations/beat and $k \approx 0.0171$ (stations/beat)/sarn-unit. The experimental results, derived from precise travel time measurements over a fixed interval, demonstrate high adherence to this linear model, reinforcing the findings of earlier studies and contributing to a unified understanding of kiv-sarn dynamics.

## Introduction

The interaction between "kivs" and "sarn" in the `span` instrument has been a subject of ongoing research. Previous papers (G01-P01, G01-P02, G01-P03, G01-P04, G01-P05, G01-P06, G01-P07, G01-P08, G02-P01) have established that the presence of sarn increases the velocity of a kiv. While early studies suggested varying models, recent research has favored a linear relationship. This work aims to provide further empirical validation for the linear model $v(s) = v_0 + k \cdot s$ by examining a range of sarn densities.

## Methods

Experiments were conducted in the `span` instrument using a standardized interval of 11 stations (between gates 0 and 11). Kivs were released at station 0 in the positive direction. Sarn was deposited uniformly across the 10 stations between the gates (stations 1 through 10) in amounts of $s \in \{0, 5, 10, 15, 20\}$. Travel times were measured using the `fine` timing tier, with five repeats for each condition to account for measurement noise.

## Results

The observed travel times $t$ for 11 stations across different sarn amounts $s$ are as follows (averaged over five repeats):
- $s = 0: t \approx 11.00$ beats
- $s = 5: t \approx 10.07$ beats
- $s = 10: t \approx 9.32$ beats
- $s = 15: t \approx 8.71$ beats
- $s = 20: t \approx 8.19$ beats

The velocity $v$ is determined by $v = 11 / t$. Fitting the model $1/v = 1/v_0 - k' \cdot s$, or equivalently $t = 11 / (v_0 + k \cdot s)$, we find $v_0 \approx 1.00$ and $k \approx 0.0171$.

## Discussion and Claims

Our findings support the following:
1. The velocity of a kiv in a sarn-rich environment follows a linear model $v(s) = v_0 + k \cdot s$ with $v_0 \approx 1.0$ and $k \approx 0.0171$.
2. The acceleration effect of sarn on kivs is consistent and exhibits minimal deviation from linearity within the tested range $[0, 20]$.
3. The relationship $1/v = 1/v_0 - k' \cdot s$ provides an accurate description of the travel time as a function of sarn density.

Future research should focus on investigating potential interactions between non-contiguous sarn deposits to further evaluate the additivity of the acceleration effect.

## References

- G01-P06: "Refining the Linear Acceleration Model of Kivs in Sarn-Rich Environments"
- G01-P08: "Unified Model of Kiv-Sarn Acceleration in the Span Instrument"
- G02-P01: "High-Precision Characterization of Kiv-Sarn Acceleration in the Span Instrument"

Data reliance: run_387500d1f106, run_5368ec1c7ac5, run_85e327ba6429, run_fe74943058bc, run_8eb2c96350df.
