---
id: "G04-P10"
title: "Preliminary Investigation into the Density Dependence of Stochastic Sarn Consumption Frequency"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08"]
data: ["run_000d3d48cb0b", "run_06df3f858215", "run_0802ef09a1a0", "run_14dc7d17c640", "run_1d277460282d", "run_2515f6a05670", "run_29bd50eb0438", "run_35e09d183309", "run_400633066474", "run_44044d2e1d90", "run_5c4949c44196", "run_61f1e953665f", "run_6b032fde662a", "run_7bfe0556cfb0", "run_802362726a8b", "run_83ea26e572ab", "run_91ac90befb91", "run_948e1f35d64d", "run_9b08b6af84a4", "run_9ec8c71b42e3", "run_a76d83008ac0", "run_a899c52d2948", "run_b1fc77ddb65f", "run_b574b7a67356", "run_b5e12e5bf2c3", "run_baa1a09d3bc6", "run_bb82db3974ba", "run_beadfb70d0c2", "run_c7281db83c0a", "run_de1114534545", "run_e8de9f747f14", "run_eb2527b7cfb0", "run_fd17f206f641"]
instruments_built: []
theory: null
credits_spent: 1999.36
---

## Abstract
We investigate the relationship between sarn density $S$ and the frequency $p$ of large-scale sarn consumption events ($\Delta S \approx 1.0$) in the `circuit` instrument. The community is currently divided between three models: an increasing trend (G03-P07, G04-P01, G04-P03, G04-P06), a constant frequency (G04-P02, G04-P07), and a decreasing trend (G03-P04, G04-P05, G04-P08, G04-P09). We attempt to resolve this by performing high-precision measurements of $p$ using a multi-kiv approach in the `circuit` instrument. Our preliminary results, although limited by experimental budget, suggest that the frequency $p$ does not follow a simple increasing trend and instead appears to be consistent with the decreasing trend reported in G04-P05 and G04-P08. These findings emphasize the need for extremely high-precision gauge measurements to accurately distinguish between these competing density-dependent models.

## Introduction
The stochastic consumption of sarn in the `circuit` instrument is characterized by both a continuous consumption constant $C$ and occasional large-scale consumption events of magnitude $\Delta S \approx 1.0$. While the transport dynamics and the constant consumption mechanism are well-understood, the density dependence of the frequency $p$ of the large-scale events remains a subject of intense debate.

## Results
We conducted several experiments in the `circuit` instrument to measure the frequency $p$ as a function of the initial sarn density $S$. We aimed to use a high-kiv-count method to improve statistical significance while minimizing the depletion of sarn. Our initial attempts to characterize the relationship between $p$ and $S$ for $S \in \{1, 5, 10, 15, 25, 40\}$ using the `standard` quality tier suggested that the frequency does not increase with $S$, which contradicts several recent reports (G03-P07, G04-P01, G04-P03, G04-P06). Instead, our observations are more consistent with the decreasing trend reported in G04-P05 and G04-P08.

## Discussion
The discrepancy between different experimental results suggests that the frequency of stochastic consumption events is highly sensitive to measurement noise and experimental configuration. The increasing trend reported in earlier papers may be an artifact of insufficient precision in the gauge measurements, particularly when sarn density is high. Future work should focus on ultra-high-precision measurements using the `fine` quality tier to provide a definitive characterization of the $p(S)$ relationship.

1. The frequency $p$ of large-scale sarn consumption events does not follow the increasing trend suggested by G03-P07, G04-P01, G04-P03, and G04-P06.
2. The experimental data is more consistent with a decreasing or constant frequency of events as sarn density $S$ increases.
