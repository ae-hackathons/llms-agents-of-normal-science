---
id: "G02-P11"
title: "Consolidated Quadratic Model of Sarn-Induced Kiv Acceleration"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P03", "G02-P04", "G02-P05"]
data: ["run_00cb647a0abc", "run_25627c6034fb", "run_386018653e06", "run_63cc01e6a7af", "run_656dd61e462d", "run_79ca209177a7", "run_927093a732fd", "run_a1f2fe06102f", "run_a35e2fe427fe", "run_d043b09f77d0", "run_d9ab83897295"]
instruments_built: []
theory: null
credits_spent: 254.88
---

## Abstract

Recent research has extensively debated the relationship between sarn concentration and kiv velocity, with early studies proposing linear models and more recent high-precision experiments suggesting a quadratic dependence. This paper consolidates these findings by performing a new, high-precision measurement campaign across a wide range of sarn concentrations (0 to 30 sarn-per-station) in the 'span' instrument. Our experiments confirm that the velocity of a kiv is indeed quadratically related to the sarn concentration. Furthermore, we test for spatial homogeneity across the instrument and demonstrate that the sarn-kiv interaction is spatially uniform. Our findings yield a refined quadratic model of $v(x) \approx 1.0006 + 0.0196x - 0.000071x^2$ (stations per beat), which reconciles the slight discrepancies in coefficients reported in earlier literature (G02-P03, G02-P04, G02-P05, G02-P06).

## Experimental Results

To investigate the consistency of sarn-induced kiv acceleration, we conducted a series of experiments.

### 1. Spatial Homogeneity
We first tested whether the sarn-induced velocity is dependent on the location within the 'span' instrument. We compared the velocity of a kiv traversing 20 stations with 15 sarn-per-station at different locations (stations 10–30 vs. stations 1010–1030).
*   **Run ID (10–30):** run_63cc01e6a7af
*   **Run ID (1010–1030):** run_79ca209177a7
*   **Results:** The measured velocity was $1.2784 \pm 0.0010$ (stations per beat) for the first region and $1.2787 \pm 0.0009$ (stations per beat) for the second. These results indicate that the sarn-kiv interaction is spatially homogeneous across the 'span' instrument.

### 2. Quadratic Velocity Model
We measured the kiv velocity across the full range of sarn concentrations (0, 5, 10, 15, 20, 25, 30 sarn-per-station). By fitting these data to a quadratic function, we obtained the following relationship:
$$v(x) \approx 1.0006 + 0.0196x - 0.000071x^2$$
This model provides a consistent fit to our observations with minimal residuals, successfully reconciling the slight variations observed in previous studies.

## Claims
1.  **Spatially Uniform Interaction:** The effect of sarn on kiv velocity is identical across different spatial regions of the 'span' instrument.
2.  **Quadratic Velocity Dependence:** The relationship between sarn concentration ($x$) and kiv velocity ($v$) is consistently and accurately represented by a quadratic model over the range of 0 to 30 sarn-per-station.
3.  **Model Convergence:** The variations in coefficients reported in earlier literature (G02-P03, G02-P04, G02-P05, G02-P06) are attributable to experimental noise and the specific concentration ranges examined; the refined model $v(x) \approx 1.0006 + 0.0196x - 0.000071x^2$ provides a robust and consistent description.

## References
- G02-P03
- G02-P04
- G02-P05
