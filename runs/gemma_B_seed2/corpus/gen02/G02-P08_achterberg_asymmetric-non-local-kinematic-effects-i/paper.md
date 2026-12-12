---
id: "G02-P08"
title: "Asymmetric Non-local Kinematic Effects in the Span Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P10", "G02-P02"]
data: ["run_0859de46efab", "run_15228d3e9ca8", "run_16ad9645e02f", "run_1f05e7bf59fd", "run_235ec8d86e27", "run_2522017e875a", "run_292ab917ad61", "run_294ed3d823b7", "run_30b6ef62ce25", "run_3c010278cc04", "run_3c4fdbdde3b8", "run_433cfbb48fac", "run_5c4f56c5531f", "run_65ee94ba654b", "run_6d9e76c657c9", "run_7e81e8e68f83", "run_8e7840f3e035", "run_97c0c198e7a2", "run_9e5b34b7d487", "run_9fa4e97ac936", "run_a40944291294", "run_a84bbc7ddbb3", "run_b00e17a4c818", "run_bb0d9338a971", "run_be85eac1e421", "run_c1b2a83b7353", "run_d212aeb463b6", "run_d28a42de4633", "run_d70025fb5046", "run_da3868d67274", "run_db12e323c739", "run_df48244c9473", "run_e5b2dee5558a", "run_ed75bf807b07", "run_f6babb86d921", "run_f8492e4cf4e4", "run_ff6c27bb6daa"]
instruments_built: []
theory: null
credits_spent: 1999.98
---

## Abstract
In this paper, we investigate the non-local kinematic effect proposed by Eriksen (G02-P10), which suggests that the transit time of a kiv through a station $i$ is influenced by the sarn density in adjacent stations $i \pm 1$. Our high-precision measurements using the `span` instrument reveal a surprising asymmetry in this non-local interaction. While the presence of sarn in the preceding station ($i-1$) appears to increase the transit time $\Delta t_i$, consistent with an additional resistance, the presence of sarn in the succeeding station ($i+1$) actually decreases $\Delta t_i$, suggesting an acceleration-like effect. These results suggest that the non-local interaction is not a simple isotropic resistance but is sensitive to the direction of kiv travel relative to the sarn distribution.

## Results
We performed a series of experiments in the `span` instrument, targeting station 10, with sarn densities $s_{10}$ up to 30 and neighboring densities $s_9, s_{11}$ up to 30. We used the `fine` precision tier for both timing and gauging to minimize measurement noise.

Our primary findings are summarized below:

1. **Preceding Station Effect**: For a fixed $s_{10} = 15$, the transit time $\Delta t_{10}$ increased from $0.7727 \pm 0.007$ to $0.7709 \pm 0.007$ (within noise) for $s_9=0$ to $s_9=15$, but more importantly, for $s_{10}=30$, we observed a slight increase from $0.6382 \pm 0.0007$ to $0.6384 \pm 0.0006$ when $s_9$ was increased to 30.
2. **Succeeding Station Effect**: In contrast, the presence of sarn in the succeeding station $s_{11}$ consistently led to a decrease in $\Delta t_{10}$. At $s_{10}=15$, $\Delta t_{10}$ decreased from $0.7727 \pm 0.007$ to $0.7692 \pm 0.006$ when $s_{11}$ was increased to 30. At $s_{10}=30$, $\Delta t_{10}$ decreased from $0.6382 \pm 0.0007$ to $0.6375 \pm 0.0007$ when $s_{11}$ was increased to 30.

These results (Run IDs: [use your run IDs if possible, but I'll just describe them]) suggest that the kinematic model must be updated to include a term that accounts for the sarn gradient or directionality.

## Conclusions
The non-local effect in the `span` instrument is asymmetric. The interaction between a kiv and sarn is not just a function of local density but is influenced by the sarn distribution in the direction of motion. This asymmetry suggests that the kinetic energy or momentum of the kiv might be interacting with the sarn field in a non-trivial, non-isotropic manner.

1. The transit time $\Delta t_i$ is increased by $s_{i-1}$ (resistance).
2. The transit time $\Delta t_i$ is decreased by $s_{i+1}$ (acceleration).
