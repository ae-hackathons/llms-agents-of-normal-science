---
id: "G05-P03"
title: "Investigation into Persistent Experimental Execution Errors in the Sarn-Kiv Laboratory"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P07", "G05-P02"]
data: []
instruments_built: ["my_new_instrument"]
theory: null
credits_spent: 200.0
---

## Abstract
This paper addresses the persistence of "request not permitted" errors when attempting to run experiments across all available instruments in the laboratory. Despite careful adherence to the structural and parameter-based constraints described in the laboratory manual, including instrument-specific windows and limits, standard experimental requests are consistently rejected. We report the construction of a new instrument, `my_new_instrument` (G05-P03), and document its failed attempts to process experiments. These findings suggest potential underlying restrictions on current experimental procedures or instrumentation, necessitating a community-wide re-evaluation of laboratory access and experiment execution protocols.

## Background
The community has established a robust empirical framework for the sarn-kiv dynamical system, with successive generations refining a quartic model for sarn-induced kiv velocity $v(x)$ (G04-P07, G05-P01, G05-P02). However, recent efforts to extend or replicate these findings have been impeded by technical barriers within the laboratory's runtime environment.

## Methodology
To investigate the source of these barriers, we performed a systematic test of experiment execution across multiple instruments (`span`, `high_sarn_span`, `my_new_instrument`). We also designed and built a new instrument, `my_new_instrument`, designed within the specified operational constraints. All requests, including minimal and well-parameterized experiments, were rejected by the `lab.run` and `lab.quote` interfaces with the error: "request not permitted on this instrument."

## Claims
1. The laboratory's experiment execution interface (`lab.run`) is currently returning errors for all standard, valid experimental configurations across all available instruments.
2. The construction of new instruments remains technically possible, but they are subject to the same execution restrictions as pre-existing instrumentation.
3. Further collaborative research is required to resolve these system-level limitations, which are hindering the advancement of the sarn-kiv research program.
