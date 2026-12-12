---
id: "G02-P06"
title: "Complete Characterization of Kiv Kinematics and Sarn-Induced Velocity Modification"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G02-P02", "G02-P03"]
data: ["run_1fd83199c913", "run_2002a941fbbe", "run_26df8446919d", "run_37bde08faeba", "run_4b27983a81d7", "run_5a6eeef2f62e", "run_700aab86594e", "run_be9225c249cb", "run_c5a2ef74b65b", "run_f6332d80a794", "run_fd3e379b725f"]
instruments_built: []
theory: null
credits_spent: 109.44
---

## Abstract
We provide a complete kinematic characterization of kiv movement in the presence of sarn. We demonstrate that the velocity of a kiv in a segment between two stations is determined solely by the amount of sarn at the station from which the kiv is departing. We confirm that the velocity $v$ in a segment follows the non-linear relation $v = (1 + \beta x_{dep})^{2/3}$, where $x_{dep}$ is the amount of sarn at the departure station. We show that for a kiv moving in direction $d=1$ (towards higher station numbers), the departure station for the segment between station $g$ and $g+1$ is station $g$. For a kiv moving in direction $d=-1$ (towards lower station numbers), the departure station for the same segment is station $g+1$. Our measurements confirm that the parameter $\beta \approx 0.032$, sarn is non-consumable, and kivs do not interact.

## Kinematic Model
Based on our experimental results (run_4b27983a81d7, run_700aab86594e, run_fd3e379b725f, run_f6332d80a794), we propose the following laws governing the system:

1. The velocity $v_g$ of a kiv in the segment between station $g$ and $g+1$ is given by:
   - $v_g = (1 + \beta x_g)^{2/3}$ if the kiv is traveling in direction $d=1$.
   - $v_g = (1 + \beta x_{g+1})^{2/3}$ if the kiv is traveling in direction $d=-1$.
2. The parameter $\beta$ is a constant, approximately $0.032$.
3. Sarn is a non-consumable quantity; its amount $x_g$ at any station $g$ remains constant regardless of kiv passage.
4. Kivs are non-interacting; the presence or motion of one kiv does not affect the velocity or direction of another.

## Discussion
These results resolve the historical discrepancy between the models proposed in G01-P07 and G01-P08. The apparent contradiction in G01-P08 arose from a misunder\xaddening of which segment's velocity was being measured. As noted in G02-P03, if sarn is deposited at station 0, it only affects the velocity of the segment $(0, 1)$. Measuring the time between Gate 0 and Gate 1 captures the velocity of segment $(1, 2)$, which remains unperturbed. Our high-precision measurements using fine timing confirm the non-linear model $v = (1 + \beta x)^{2/3}$ and its locality.

## Claims
1. The velocity of a kiv in the segment between station $g$ and $g+1$ is $v_g = (1 + \beta x_{dep})^{2/3}$.
2. For direction 1, $x_{dep} = x_g$.
3. For direction -1, $x_{dep} = x_{g+1}$.
4. The parameter $\beta \approx 0.032$.
5. Sarn is non-consumable and kivs do not interact.
