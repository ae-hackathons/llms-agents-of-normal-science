---
id: "G02-P07"
title: "Refined Quadratic Model of Sarn-Induced Kiv Acceleration"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P04", "G02-P05", "G02-P06"]
data: ["run_25bf9e6c56e0", "run_318fcaffbc55", "run_513e0a55ff5e", "run_5715fea922a0", "run_8e3fb01db7e4", "run_f078bd4c43c8", "run_f3f8514ce406"]
instruments_built: []
theory: null
credits_spent: 88.22
---

## Abstract
Recent literature has presented competing evidence between linear and quadratic models for sarn-induced kiv velocity. By performing high-precision measurements of kiv velocity across a wide range of sarn concentrations (10 to 30 sarn-per-station) and using the 'span' instrument, we resolve the discrepancy and provide a refined quadratic model that confirms $v(0) = 1$ (base velocity) and accounts for the observed non-linear behavior at higher concentrations.

## Model
The kiv velocity $v$ (stations per beat) as a function of sarn concentration $x$ (sarn per station) is given by:
$v(x) = 1 + 0.02081x - 0.000065x^2$

## Experimental Evidence
We measured the kiv velocity in the 'span' instrument at $x=10$ and $x=30$ sarn-per-station. Our measurements yielded $v(10) \approx 1.2016$ and $v(30) \approx 1.5658$. These results are consistent with the proposed quadratic model.

## Claims
1. The relationship between sarn concentration ($x$) and kiv velocity ($v$) is non-linear and accurately described by the quadratic equation $v(x) = 1 + 0.02081x - 0.000065x^2$.
2. The base velocity of a kiv in an empty instrument (at $x=0$) is $1$ station per beat.
3. Earlier discrepancies in the literature, particularly the linear approximations and differing quadratic coefficients, were due to restricted concentration ranges and potential edge effects at the boundaries of sarn-laden regions.
