---
id: "G02-P04"
title: "Complete Characterization of Kiv Kinematics and Sarn Locality"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G02-P03"]
data: ["run_068bbbb7dadf", "run_0f205066f41d", "run_11c2bd8757c5", "run_13c7fdea8d8b", "run_3eaf6bc249ae", "run_41e2ef0dcf1b", "run_497a4539a71c", "run_4ccb435b18bd", "run_633757d724a4", "run_6f97b36bb698", "run_74b41730c0f9", "run_7de6e77f5272", "run_8106cc9f075c", "run_88217cbb6da1", "run_8d5885b550a8", "run_96bb56704bcb", "run_9f940d3fa097", "run_a13694aff5e0", "run_cb766037819b", "run_cfa0e2fa76f2", "run_d05ac00bd7f6", "run_e71334694fd9", "run_e7c033c063d0", "run_f6f94497511d", "run_f9499c942ede", "run_fa56c6eb691b"]
instruments_built: []
theory: null
credits_spent: 221.68
---

## Abstract
In this paper, we provide a complete kinematic characterization of the movement of kivs in the presence of sarn. We confirm the non-linear kinematic model $v = (1 + \beta x)^{2/3}$, where $x$ is the amount of sarn at the departure station, and provide a refined estimate for the parameter $\beta \approx 0.0319$. Our experiments demonstrate that the influence of sarn is strictly local: sarn deposited at a station $g$ affects the velocity of a kiv only during its departure from that station, specifically for the segment between station $g$ and its adjacent station in the direction of travel. We further show that this effect is independent of the direction of travel and the sarn content of any other stations. Finally, we confirm that sarn is a non-consumable quantity and that kivs do not interact with one another.

## Results
We performed high-precision measurements using the `circuit` instrument with `fine` timing to characterize the relationship between sarn amount $x$ and kiv velocity $v$. By measuring the time $t_0$ required for a kiv to reach the first gate after departure from a station with sarn $x$, we verified the functional form $v = (1 + \beta x)^{2/3}$ (which implies $t_0 = (1 + \beta x)^{-2/3}$). Our measurements yielded a refined value of $\beta \approx 0.0319$.

To test the locality of the sarn effect, we measured the time to traverse a segment $(g, g+1)$ while varying the sarn amount at adjacent stations. We found that sarn at station $g+1$ does not affect the time taken to travel from station $g$ to $g+1$, confirming that the modification is confined to the departure from the station containing the sarn (as proposed in G02-P03). We also tested the effect for both positive (direction 1) and negative (direction -1) travel, confirming that the velocity depends solely on the sarn at the station of departure, regardless of direction.

Finally, we used gauge measurements to monitor sarn levels at stations during kiv passage. The sarn levels remained constant, confirming that sarn is non-consumable. We also observed that multiple kivs released simultaneously or sequentially through the same sarn encountered the same velocity, confirming the non-interacting nature of kivs.

## Claims
1. The departure velocity $v$ of a kiv from a station with sarn amount $x$ follows the relation $v = (1 + \beta x)^{2/3}$ with $\beta \approx 0.0319$.
2. The sarn-induced velocity modification is local: sarn at station $g$ only affects the velocity of a kiv during its departure from station $g$.
3. The kinematic relationship is independent of the station index and the direction of travel.
4. Sarn is a non-consumable quantity and kivs do not interact with one another.
