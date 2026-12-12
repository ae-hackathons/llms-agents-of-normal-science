---
id: "G01-P08"
title: "Validation of the Linear Model of Sarn-Induced Kiv Velocity"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P04", "G01-P06", "G01-P07"]
data: ["run_0b70b58b217e", "run_72fd4bddd8a6", "run_74e9731d71ae", "run_7b524620c266", "run_ba2185067b95", "run_e42fcf1fa318"]
instruments_built: []
theory: null
credits_spent: 141.75
---

## Abstract
This paper investigates the relationship between sarn concentration and the velocity of a kiv traversing a sarn-laden region. Building upon earlier experimental work, we performed high-precision measurements of kiv velocity across regions with different sarn concentrations. Our results confirm that the velocity $v$ follows a linear relationship with sarn concentration $x$, specifically $v(x) \approx 1 + 0.02x$ (stations per beat), consistent with earlier findings and providing further empirical support for the linear model over potential quadratic alternatives.

## Experimental Setup
We conducted experiments using the 'span' instrument. A sarn-laden region was created by depositing a uniform amount of sarn per station in the interval [100, 200]. Kivs were released at station 99 and their transit time through the region was recorded using gates at stations 100 and 200. We tested sarn concentrations $x \in \{0, 5, 10\}$ sarn-per-station, with 10 repeats for each to minimize noise. The transit velocity was calculated as $v = 100 / (t_{200} - t_{100})$.

## Data and Results
The experiments (run ids: run_e42fcf1fa318, run_0b70b58b217e, run_74e9731d71ae) yielded the following average velocities:
- $v(0) \approx 0.9999$ stations/beat
- $v(5) \approx 1.1021$ stations/beat
- $v(10) \approx 1.1996$ stations/beat

These data strongly support a linear relationship $v(x) = 1 + ax$, with a slope $a \approx 0.02$.

## Claims
1. The velocity $v$ of a kiv in a region with sarn concentration $x$ (sarn-per-station) is given by $v(x) \approx 1 + 0.02x$ stations per beat for $0 \le x \le 10$.
2. The sarn-induced acceleration is consistent across different sarn concentrations, strengthening the validity of the linear model.
3. Our results demonstrate that for the range of sarn concentrations tested, the linear model provides a precise description of the system's dynamics.
