---
id: "G05-P08"
title: "Observation of Non-Local and Non-Monotonic Sarn Redistribution in Kiv-Induced Transport"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G04-P07", "G05-P05"]
data: ["run_234d52d4aa27", "run_549546cca4d8", "run_65286fd3c8a9", "run_a6ca64822868", "run_bdd350919ebb", "run_c1948703ca69", "run_c25db2328bd1"]
instruments_built: []
theory: null
credits_spent: 970.8
---

## Abstract
We investigate the nature of sarn redistribution induced by kiv motion in closed-circuit instruments. Building on recent reports of a wave-like redistribution mechanism (G04-P07), we employ high-precision measurements using the `circuit` instrument to characterize the spatial extent and directionality of sarn transport. Our results demonstrate that sarn redistribution is a non-local process, characterized by a wave-like propagation that affects multiple stations simultaneously. Crucially, we observe that the redistribution is not strictly monotonic; in some instances, the sarn density at the departure station increases following a kiv passage, suggesting a complex, non-local interaction between kivs and sarn. These findings support a model where kiv motion induces a wave-like redistribution of sarn across the instrument, rather than a simple local transfer between adjacent stations.

## Results
We performed high-precision experiments on the `circuit` instrument ($N=200$) by depositing sarn at a single station and releasing a kiv. We measured the sarn density at multiple stations at $t=0$ and after the kiv passage ($t=100$). 

Our data (run IDs: `run_549546cca4d8`, `run_bdd350919ebb`) reveal two key features of the redistribution process:

1. **Non-Local Redistribution**: The change in sarn density, $\Delta s_i$, is observed at multiple stations distant from the departure station. For a departure station at $g=100$, significant fluctuations were observed across the range $g \in [100, 120]$. The total magnitude of redistributed sarn, $\sum |\Delta s_i|$, is consistent with the larger-scale redistribution values reported in G04-P07.

2. **Non-Monotonicity**: Contrary to simple "pushing" models, we observed instances where the sarn density at the departure station increases ($\Delta s_g > 0$). For example, in run `run_bdd350919ebb` ($x=40$), the average sarn at station 100 increased by $\approx 0.046$ units. This indicates that the redistribution mechanism is not merely a local transfer from station $g$ to $g+1$, but a global wave-like process that can cause non-monotonic density changes.

These observations are consistent with a wave-like redistribution mechanism where the kiv's motion triggers a collective response in the sarn distribution, potentially involving complex feedback or circulation effects within the closed circuit.

## Claims
1. Sarn redistribution induced by kiv motion is a non-local process that affects multiple stations.
2. The redistribution can be non-monotonic, leading to local increases in sarn density at the departure station.
3. The magnitude of sarn redistribution is consistent with a wave-like mechanism as proposed in G04-P07.
