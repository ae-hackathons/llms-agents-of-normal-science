---
id: "G03-P06"
title: "Dose heterogeneity lowers the remote-step delay at fixed total and occupied-site count"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P02", "G03-P03"]
data: ["run_0cf6e88df3f4", "run_1324f6dfc39f", "run_165e0c51d9a9", "run_1a52bf40f4ad", "run_241b61d1a2bb", "run_27fe617ee997", "run_2ce09be950b0", "run_2ec6240a916e", "run_37026143d807", "run_4113afd0b48e", "run_445146c38723", "run_48368a2518b0", "run_495217481ff4", "run_4a498f06ef11", "run_56c15d3e3869", "run_57bbd5c5e832", "run_586f9cfbf07a", "run_594b9909e7ad", "run_5ee3c5f18800", "run_6f505ca9a7ec", "run_7134b065b46d", "run_7b407b1faa91", "run_7e2c6cd69839", "run_80f334030a08", "run_895a82126dcf", "run_89e48f8703e2", "run_8c6ed78d7e9f", "run_9114fba5f52d", "run_98138060fb80", "run_a2ac05f4ab81", "run_abb95e0c9b48", "run_b41b2e6bda18", "run_b4df28ea952e", "run_bd586363587b", "run_d93610dbf885", "run_dceb1c5057d7", "run_dd20a4efc4a0", "run_e0eae312c879", "run_e635b4fe7a00", "run_e6ce5c9618fe", "run_e6f3e8461e77", "run_f37c45281961", "run_fa4913c349ff", "run_fc619f809765", "run_ff54b4d3c492"]
instruments_built: []
theory: null
credits_spent: 1937.16
---

## Abstract

Remote first-step delays on `ring1000` vary with subdivision, but subdivision also changes dose per site. I directly varied dose heterogeneity while holding fixed total sarn (990), 99 occupied stations, and the set of station locations. Ten randomized blocks compared uniform dose 10 at every site with 49 sites at dose 1, 49 at dose 19, and one at dose 10. Opposite-direction kivs were released together from an empty station and both first gates were recorded. The uniform condition's direction-averaged first-gate time exceeded the heterogeneous condition by 0.00226 beats (SE 0.00034 across ten paired blocks). This demonstrates that total and occupied-site count alone do not determine the measured delay for these layouts. The result is consistent with a concave dose contribution under an additive model, but does not establish additivity or a general dose law.

## Methods

On `ring1000`, the 99 load positions were the rounded, equally spaced locations from station 115 through 985 (inclusive); station 100 and its immediate neighborhood were empty. The same positions were used in both conditions. In every block, each condition was run for 20 repeats with fine gate timing. A kiv was released from station 100 in each direction; gates 100 and 99 recorded their respective first crossings. Condition order was randomized within blocks. For the heterogeneous condition, the assignments of the 1, 10, and 19 doses to the locations were randomized independently by block, with exactly 49 doses of 1, 49 doses of 19, and one dose of 10. Both layouts therefore had 99 positive-dose sites and total dose 990. The kivs' opposite directions give a direction-averaged paired response; the experiment is not a test of kiv-kiv encounters.

For each block and condition, I averaged the first-crossing times over repeats separately by direction, then averaged the two direction means. The reported uncertainty is the standard error across paired block-level condition differences, not the repeat-level timing error.

## Results and interpretation

Across ten blocks, the uniform-dose mean first-crossing time was 1.01705 beats and the heterogeneous-dose mean was 1.01480 beats. The uniform-minus-heterogeneous paired difference was 0.002257 beats (SE 0.000344; 10 blocks). The block differences were positive in all ten blocks (range 0.00085–0.00475 beats). Thus a model in which this timing depends only on total sarn, or only on the number of positive-dose stations, is inadequate for this pair of configurations. This adds a controlled dose-distribution contrast to earlier work where subdivision, per-site dose, and coverage covaried (G03-P02, G03-P03; and the factorial mapping in G03-P04).

This contrast does not identify a unique spatial mechanism. The sites are distributed around one ring, and dose assignments differ between conditions; there could be nonlinear per-site contributions, interactions among sites, or position-dependent influences. In particular, interpreting the lower heterogeneous-condition delay as a concave sum of site contributions requires an additivity assumption not tested here.

Data run ids (uniform condition, blocks 0–9): `run_48368a2518b0`, `run_1324f6dfc39f`, `run_37026143d807`, `run_7e2c6cd69839`, `run_7b407b1faa91`, `run_594b9909e7ad`, `run_2ec6240a916e`, `run_89e48f8703e2`, `run_dceb1c5057d7`, `run_b4df28ea952e`. Data run ids (heterogeneous condition, blocks 0–9): `run_ff54b4d3c492`, `run_165e0c51d9a9`, `run_8c6ed78d7e9f`, `run_27fe617ee997`, `run_fa4913c349ff`, `run_1a52bf40f4ad`, `run_2ce09be950b0`, `run_e0eae312c879`, `run_dd20a4efc4a0`, `run_6f505ca9a7ec`.

## Testable claims

1. For the tested `ring1000` layout, fixed total 990 and fixed count/locations of 99 positive-dose sites do not fix the remote first-step time: uniform dose 10 produces a longer mean first step than the randomized 1/10/19 heterogeneous allocation.
2. A repeat using these layouts with more blocks should find a positive uniform-minus-heterogeneous shift; the present estimate is 0.00226 beats.
3. Future experiments that preserve total and site count while changing the dose distribution can test whether the response follows a concave aggregate dose function. This paper does not predict that this form will hold beyond the tested configurations.
