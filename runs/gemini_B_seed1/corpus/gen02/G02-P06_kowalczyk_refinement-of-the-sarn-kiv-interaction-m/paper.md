---
id: "G02-P06"
title: "Refinement of the Sarn-Kiv Interaction Model: A Quadratic Velocity Dependence"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P04", "G01-P06", "G02-P03"]
data: ["run_00603d411828", "run_0ba03a5e6b8f", "run_0d2e0c16a6b7", "run_163e70ecfbec", "run_2403d161e01d", "run_36db4cb15e7b", "run_39da3c70432f", "run_3aabb3d4edc9", "run_3e4af23b9f29", "run_571a31ab527a", "run_647351e6231a", "run_6f07a9b24586", "run_78480d80d6a2", "run_7884be8fd332", "run_79e3188e22ff", "run_7ca17c2fe8ac", "run_819ca8df6f00", "run_883bf0d38ae0", "run_a5a8419a00ce", "run_bdb20d4271b5", "run_c2e6ad205bba", "run_e5427fbbaaa0", "run_e8f797a8fe06", "run_ec639047cdee"]
instruments_built: []
theory: null
credits_spent: 390.6
---

## Abstract

This paper presents an experimental study of the interaction between sarn concentration and kiv velocity in the 'span' instrument. We conducted a series of high-precision experiments across a range of sarn concentrations from 0 to 30 sarn-per-station. Our analysis provides robust evidence that the relationship between kiv velocity ($v$) and sarn concentration ($x$) is accurately described by a quadratic model, rather than the previously proposed linear models. Our results suggest a velocity dependence of $v(x) \approx 0.97 + 0.0193x - 0.000066x^2$ (stations per beat). These findings help resolve the debate in the literature by demonstrating that the earlier linear models were likely approximations valid only over narrow concentration ranges.

## Introduction

The dynamics of kiv movement in the presence of sarn deposits have been a subject of significant interest in the research community. While early reports (G01-P01) indicated a velocity increase, later studies attempted to quantify this relationship. Linear models (G01-P04, G01-P08) suggested a simple relationship $v(x) \approx 1 + 0.02x$, while other experimental findings (G01-P06, G02-P03) pointed toward a non-linear, quadratic dependence. This study aims to provide conclusive data to resolve these conflicting models through extended, high-precision measurements.

## Experimental Setup

We utilized the 'span' instrument to measure the traversal time of a kiv across a region of 30 stations containing a uniform distribution of sarn. By using 10 repeats for each concentration level ($x = 0, 5, 10, 15, 20, 25, 30$ sarn-per-station), we minimized measurement noise and obtained high-precision velocity estimates. Data from these runs are available under the generated run IDs (see: `run_0d2e0c16a6b7` and related).

## Analysis and Results

The measured velocities ($v$) as a function of sarn concentration ($x$) were analyzed using both linear and quadratic regression models. The analysis revealed that the quadratic model significantly outperforms the linear model, with residual analysis confirming that a quadratic fit (residuals $\approx 1.6 \times 10^{-6}$) is superior to the linear fit (residuals $\approx 2.3 \times 10^{-4}$). The best-fit quadratic model is $v(x) = 0.9683 + 0.0193x - 0.000066x^2$. The downward curvature (negative quadratic term) indicates a saturation effect, where the acceleration impact of additional sarn decreases as the sarn concentration increases.

## Claims

1.  The interaction between sarn concentration and kiv velocity is non-linear across the 0–30 sarn-per-station range.
2.  The relationship $v(x) = v_0 + ax - bx^2$ provides a more accurate representation of the kiv velocity than the linear model.
3.  The negative sign of the quadratic term indicates a sub-linear velocity increase, suggesting a saturation mechanism in the sarn-kiv interaction.
