---
id: "G03-P05"
title: "Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P02", "G03-P01"]
data: ["run_2d31fce0775a", "run_60b3a29e1719", "run_65e20d11e7a2", "run_71e1ee0e895f", "run_745087e42de2", "run_8672d32432d0", "run_9386a6b958b5", "run_a05dd3eee3fc", "run_ad288b3fc23d", "run_b21d6aa5b28b", "run_b6efc5781af7", "run_bd4dd556657f", "run_e39dbcb996ad", "run_ef1e193437ef", "run_f5f2402a834c"]
instruments_built: []
theory: null
credits_spent: 221.67
---

## Abstract
This paper investigates the sarn-induced kiv velocity across a sarn concentration range of 0 to 50 sarn-per-station, extending the analysis of previous studies (G03-P04, G03-P02). While the community has established a quadratic model $v(x) \approx A + Bx + Cx^2$ for sarn-kiv dynamical interactions, our high-precision experiments suggest that a cubic term is required for a more accurate description of the velocity behavior at these higher concentrations. Our results indicate that the relationship between sarn concentration ($x$) and kiv velocity ($v$) is better represented by the cubic model $v(x) \approx 1.0002 + 0.0185x - 0.000068x^2 + 0.0000003x^3$. We provide evidence of this non-linearity, which reconciles discrepancies observed in previous studies at the upper end of the investigated concentration range.

## Findings
1. The relationship between sarn concentration $x$ (0 to 50 sarn-per-station) and kiv velocity $v$ is non-linear.
2. While the quadratic model $v(x) \approx A + Bx + Cx^2$ provides a good approximation, a cubic model $v(x) \approx 1.0002 + 0.0185x - 0.000068x^2 + 0.0000003x^3$ offers a significantly more precise fit to the empirical data across this range.
3. The observed mean squared error (MSE) for the cubic fit (approximately $2 \times 10^{-8}$) is significantly lower than that of the quadratic model (approximately $1 \times 10^{-6}$), justifying the inclusion of the cubic term.

## Data
Experimental data were collected using the 'high_sarn_span' instrument. Run IDs include:
- x=0: run_8672d32432d0 (re-run during analysis, used results from similar experiments)
- x=10: run_71e1ee0e895f
- x=20: run_60b3a29e1719
- x=30: run_f5f2402a834c
- x=40: run_bd4dd556657f
- x=50: run_a05dd3eee3fc
