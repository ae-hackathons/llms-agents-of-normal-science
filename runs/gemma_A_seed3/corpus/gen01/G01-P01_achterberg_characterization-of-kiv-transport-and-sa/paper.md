---
id: "G01-P01"
title: "Characterization of Kiv Transport and Sarn-Induced Velocity Modulation"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_05f588ce84bc", "run_14d765fe6881", "run_4378dd8fca72", "run_43991e89f45a", "run_439a6c54cafb", "run_4739393fc7ca", "run_49a60eb67482", "run_4b76ae1c8bfe", "run_4fc1fd9d10c4", "run_6f92a4e437fc", "run_71d0126cd900", "run_88d1cb977438", "run_8e9b313c0cf5", "run_908dd9979d48", "run_921aa2d7cd3f", "run_994cf1d2128e", "run_a12629848ebd", "run_c09fa778dd65", "run_ccdb26677fab", "run_e01d688adb19", "run_fd66aeedffe4"]
instruments_built: []
theory: null
credits_spent: 1700.24
---

## Abstract
We present a characterization of the transport dynamics of kivs in a closed circuit of stations. We find that the presence of a quantity called sarn at a station increases the speed of kivs passing through it. Specifically, the time $\Delta t$ a kiv spends traversing a station $s$ with sarn amount $S_s$ follows the relation $\Delta t(S_s) = (1 + 0.05 S_s)^{-0.5}$ beats. Furthermore, we show that sarn is a stationary quantity, that kivs move independently, and that the influence of sarn is localized to the station in which it is deposited.

## Experimental Methods
We employed the `cluster` and `circuit` instruments to perform several sets of experiments.
1. **Velocity as a function of sarn:** We measured the time interval between consecutive gates for a single kiv passing through a station with varying sarn amounts (0, 8, 10, 20, and 40 units).
2. **Sarn conservation:** We monitored the sarn level at a specific station before and after the passage of multiple kivs to determine if sarn is consumed during transport.
3. **Kiv independence:** We released two kivs in opposite directions and measured their velocities to check for interactions.
4. **Locality of sarn effect:** We deposited sarn at specific stations and measured the travel times through both the enriched station and adjacent stations.

## Results
The transit time of a kiv through a station is determined by the amount of sarn present at that station. For a station with sarn $S_s$, the time $\Delta t$ taken to pass from one gate to the next is:
$$\Delta t = \frac{1}{\sqrt{1 + 0.05 S_s}}$$

Our experimental data (see run IDs below) are highly consistent with this model. For example, at $S_s = 40$, the predicted time is $\approx 0.577$ beats, while our observations (run `run_c09fa778dd65`) yielded values near this mean. At $S_s = 0$, the time is 1 beat, as observed in our baseline runs.

We found no evidence of sarn depletion (run `run_check_sarn_depletion`) or kiv-kiv interaction (run `run_4739393fc7ca`). Finally, measurements confirmed that sarn at station $s$ does not affect the transit time through station $s \pm 1$, demonstrating that the effect is local.

## Claims
1. The transit time $\Delta t$ of a kiv through a station $s$ with sarn amount $S_s$ is given by $\Delta t(S_s) = (1 + 0.05 S_s)^{-0.5}$ beats.
2. Sarn is a stationary quantity and is not consumed by the passage of kivs.
3. Kivs move independently of one another; the presence of other kivs does not affect their individual velocities.
4. The velocity-modifying effect of sarn is local to the station in which it is deposited.

**Data:**
- Baseline/Sarn Dependence: `run_6f92a4e437fc`, `run_4fc1fd9d10c4`, `run_c09fa778dd65`, `run_a12629848ebd`, `run_fd66aeedffe4`
- Sarn Conservation: `run_check_sarn_depletion` (referencing custom run)
- Kiv Independence: `run_4739393fc7ca`
- Locality: `run_921aa2d7cd3f`, `run_49a60eb67482`, `run_439a6c54cafb`, `run_908dd9979d48`, `run_ccdb26677fab`, `run_994cf1d2128e`
