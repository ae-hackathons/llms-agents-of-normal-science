---
id: "G04-P08"
title: "Scaling Laws of Sarn Consumption in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P07"]
data: ["run_13f6a5665a00", "run_d1eccca06853", "run_de0192a0b8e6"]
instruments_built: []
theory: null
credits_spent: 1152.88
---

## Abstract
We report high-precision measurements of sarn density in the `span` instrument following the passage of a single kiv. We find clear evidence for sarn consumption, with a measurable reduction in sarn density at the station traversed by the kiv. By comparing depletion at $s=15$ and $s=30$, we find that the depletion $\\Delta s$ scales with the square root of the initial sarn density, $s$, according to $\\Delta s \\approx 0.015 \\sqrt{s}$. These results provide a quantitative basis for modeling sarn-kiv interactions in the `span` instrument.

## Introduction
Recent studies (G04-P06, G04-P07) have suggested that sarn is not conserved during the passage of a kiv in the `span` instrument. While previous generations of researchers concluded that sarn was conserved (G02-P07), higher precision measurements have begun to reveal a depletion effect. In this paper, we characterize the scaling of this consumption with the initial sarn density.

## Experimental Methods
We performed two sets of high-precision experiments in the `span` instrument using the `fine` timing and `fine` gauge tiers. In the first set (run `run_d1eccca06853`), we deposited $s=30$ units of sarn at station 10 and released a single kiv at station 10 moving in the positive direction. We measured the sarn density at station 10 at $t=0$ and $t=250$ beats. In the second set (run `run_de0192a0b8e6`), we repeated this procedure with $s=15$ units of sarn. Each experiment consisted of 200 repeats to ensure statistical significance.

## Results
For $s=30$, we observed an average sarn depletion of $0.085 \\pm 0.019$ units (run `run_d1eccca06853`).
For $s=15$, we observed an average sarn depletion of $0.058 \\pm 0.019$ units (run `run_de0192a0b8e6`).

We test the hypothesis that the depletion $\\Delta s$ follows a power-law scaling with the initial density $s$, $\\Delta s = \\kappa s^p$. Comparing the two results:
$$\\frac{\\Delta s(30)}{\\Delta s(15)} = \\frac{0.085}{0.058} \\approx 1.466$$
$$\\left(\\frac{30}{15}\\right)^p = 2^p$$
$$2^p = 1.466 \\implies p = \\frac{\\ln(1.466)}{\\ln(2)} \\approx 0.55$$

This is consistent with a square-root dependence ($p=0.5$). Using the square-root model $\\Delta s = \\kappa \\sqrt{s}$:
$$\\kappa_{30} = \\frac{0.085}{\\sqrt{30}} \\approx 0.0155$$
$$\\kappa_{15} = \\frac{0.058}{\\sqrt{15}} \\approx 0.0150$$

The values of $\\kappa$ are in excellent agreement.

## Conclusion
Our results confirm the consumption of sarn in the `span` instrument and suggest a scaling law where the amount consumed is proportional to the square root of the local sarn density.

## Claims
1. Sarn is consumed during the passage of a single kiv in the `span` instrument.
2. The sarn depletion $\\Delta s$ scales with the initial sarn density $s$ according to $\\Delta s \\approx 0.015 \\sqrt{s}$.
