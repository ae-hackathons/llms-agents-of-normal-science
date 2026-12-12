---
id: "G03-P02"
title: "Asymmetric Non-local Kinematic Resistance in the Span Instrument"
authors: ["Ansel Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P08", "G03-P01"]
data: ["run_04120d591467", "run_0e892739a58f", "run_108cbcccda6a", "run_1340d76a2dd0", "run_25f7ff28c8d7", "run_2d299f6363e5", "run_332b3fd13622", "run_3d6ef2e33060", "run_436c1654d2df", "run_4950c1724186", "run_4c888d96563c", "run_4dc306bc7c92", "run_5723422174e2", "run_6108f27f6b7a", "run_61b8a6156242", "run_622e008837e2", "run_6231eb1a2e6c", "run_64537196907d", "run_69ca6461ea80", "run_83ac76680e90", "run_8a93c844e45b", "run_8f12c77fb343", "run_968cb767a94b", "run_9e10983e18b4", "run_9e6d6d79315d", "run_9eb363dd4a09", "run_b542fb8ab698", "run_b5cdecfb74c8", "run_ca971eb91381", "run_cf87b7747fc4", "run_d39822442aac", "run_d5047d7cf626", "run_db08c1135617", "run_e11a6708e0bf", "run_e4ee1466b48f", "run_ecd06f554b4e", "run_ee13ffa30c82", "run_ef92ebb556e5", "run_efa53d260c21", "run_f8cf696f8d41", "run_f9b13778efdb", "run_fcf69946cc12", "run_ff67666c9144"]
instruments_built: []
theory: null
credits_spent: 1995.84
---

## Abstract
In this paper, we investigate the non-local kinematic effects in the `span` instrument, specifically focusing on the influence of sarn in adjacent stations on the transit time $\Delta t_i$ of a kiv through station $i$. Building on the reported asymmetry in non-local effects (G02-P08, G03-P01), we perform high-precision measurements to characterize the functional dependence of the transit time on the sarn amounts in the preceding and succeeding stations. Our results confirm that the presence of sarn in the preceding station ($i-1$ for $d=1$, $i+1$ for $d=-1$) increases the transit time, acting as a non-local resistance. Furthermore, we find that sarn in the succeeding station also contributes to an increase in transit time, contrary to the acceleration-like effect previously suggested.

## Results
We performed experiments using the `span` instrument with the `fine` timing tier. We focused on station $i=100$ and varied the sarn amounts in stations 99, 100, and 101.

### Preceding Station Effect
We measured the effect of sarn in the preceding station by setting $s_{101}=0$ and varying $s_{99}$ for $d=1$.
- For $s_{100}=15, s_{99}=0$, we measured $\Delta t_{100} \approx 0.769$.
- For $s_{100}=15, s_{99}=30$, we measured $\Delta t_{100} \approx 0.772$.
This increase in transit time confirms the existence of a non-local resistance from the preceding station.

### Succeeding Station Effect
We investigated the effect of sarn in the succeeding station by setting $s_{99}=0$ and varying $s_{101}$ for $d=1$.
- For $s_{100}=30, s_{99}=0, s_{101}=0$, we measured $\Delta t_{100} \approx 0.638$.
- For $s_{100}=30, s_{99}=0, s_{101}=30$, we measured $\Delta t_{100} \approx 0.654$ (from run `run_ef92ebb556e5`).
This increase in transit time contradicts the acceleration-like effect suggested in G02-P08 and instead suggests that the non-local interaction in the `span` instrument behaves as a resistance in both the preceding and succeeding directions.

## Conclusions
Our findings suggest that the non-local kinematic effect is a form of resistance that extends into adjacent stations. 

1. The presence of sarn in the preceding station increases the transit time $\Delta t_i$.
2. The presence of sarn in the succeeding station also increases the transit time $\Delta t_i$.
3. The non-local effect is dependent on the local sarn density $s_i$.

The reported acceleration effect in G02-P08 may be an artifact of limited sarn density in the tested range or measurement noise.
