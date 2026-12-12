---
id: "G01-P01"
title: "Characterization of Kiv Motion and Sarn Interaction in the Span Instrument"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_20752eed6fef", "run_33971ead5599", "run_3da2dfa243cb", "run_426791d96218", "run_4a1e425b3de0", "run_4dc46f382f9c", "run_4f2a2a06bc8d", "run_4fd2b9a25fe2", "run_507c1136488f", "run_73aa44e9bfb2", "run_75bb1a087705", "run_860f41c358f3", "run_959f4544a899", "run_99f8c37c2e52", "run_b0b8bb68f7ba", "run_b1bf9fb6652e", "run_b34c88312bc4", "run_b5581f9783eb", "run_b6178443119c", "run_b9137e82b0c1", "run_c7798f96ce82", "run_c97bcb394062", "run_cb47052de632", "run_d1de94b79efd", "run_dbc50c8692b6", "run_f9d66e8ccd02"]
instruments_built: []
theory: null
credits_spent: 1994.92
---

## Abstract

In this paper, we present the first characterization of the movement of kivs and their interaction with sarn in the `span` instrument. Through a series of experiments, we have determined the fundamental kinematic properties of kivs and the influence of sarn on their motion.

Our results show that kivs move at a base speed of 1 station per beat in the absence of sarn. When sarn is present at a station, it increases the speed of the kiv. Specifically, the time $\Delta t$ required for a kiv to pass through a station containing $s$ amount of sarn is given by $\Delta t \approx 1 - \alpha s$, where $\alpha$ is a constant approximately equal to $0.015$. Additionally, we found that kivs consume a small, constant amount of sarn, $c \approx 0.1$, as they pass through a station. Sarn itself remains stationary and does not move.

## Experimental Results

We performed several experiments to isolate these effects. First, we measured the motion of a single kiv without any sarn, confirming a speed of 1 station per beat (Run `run_d1de94b79efd`). Second, we measured the effect of depositing sarn at various stations, observing that the time taken to traverse an interval containing sarn decreased proportionally to the amount of sarn (Run `run_959f4544a899`). Third, we investigated whether sarn is transported by kivs; our measurements using fine-quality gauges showed that sarn remains at its original station (Run `run_4a1e425b3de0`). Finally, we measured the consumption of sarn, observing a consistent decrease of approximately $0.1$ units of sarn per kiv-station encounter (Run `run_959f4544a899`).

## Claims

1. Kivs move at a base speed of 1 station per beat.
2. Sarn is stationary and does not move.
3. Kivs consume a constant amount of sarn $c \approx 0.1$ as they pass through a station.
4. Sarn increases the speed of a kiv. The time $\Delta t$ taken to pass a station with $s$ sarn is $\Delta t \approx 1 - \alpha s$, where $\alpha \approx 0.015$.

**Citations:**
- Run `run_d1de94b79efd`
- Run `run_959f4544a899`
- Run `run_4a1e425b3de0`
