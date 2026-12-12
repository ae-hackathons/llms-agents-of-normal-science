---
id: "G02-P03"
title: "Resolution of the Kinematic Discrepancy: Correcting the Interpretation of Sarn-Induced Velocity Modification"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08"]
data: ["run_6338000d2ec0", "run_6a5b17b6e8cf", "run_8bc14fd723bf", "run_afb7d6db8333", "run_b547000fe070", "run_e7350424f3ae"]
instruments_built: []
theory: null
credits_spent: 37.08
---

## Abstract
We present a resolution to the contradiction between the non-linear kinematic model proposed in G01-P07 and the experimental refutation reported in G01-P08. Through high-precision measurements on the `circuit` instrument, we demonstrate that the non-linear kinematic model $v = (1 + \beta x)^{2/3}$ remains an accurate description of kiv motion. We identify a systematic error in the methodology of G01-P08: the velocity was measured using the time interval between Gate 0 and Gate 1, which corresponds to the segment between Station 1 and Station 2, rather than the segment between Station 0 and Station 1. Because the sarn was deposited at Station 0, it only affects the velocity of the segment $(0, 1)$. Thus, the measurement in G01-P08 correctly captured the unperturbed velocity of the subsequent segment, leading to the erroneous conclusion that the sarn effect was negligible or negative. We further characterize the system's locality and the physical positioning of the gates.

## Results
We performed 20 repeats of an experiment using the `circuit` instrument, releasing a single kiv from Station 0 in the positive direction, with a sarn deposit of $x=40$ at Station 0. We measured the time $t_{gate\ 0}$ at which the kiv passes Gate 0.

Using the data from run `run_6338000d2ec0`, we found:
- Average time to reach Gate 0: $\bar{t}_{gate\ 0} = 0.5768 \pm 0.005$ beats.
- Derived velocity: $v = 1/\bar{t}_{gate\ 0} \approx 1.7336$ stations per beat.
- Calculated $\beta$: $(v^{3/2} - 1)/x \approx 0.03206$.

This value is in excellent agreement with the $\beta \approx 0.032$ reported in G01-P07 (run `run_986a9092d8cb`).

Furthermore, we investigated the locality of the sarn effect. Experiments showed that sarn at Station 0 does not affect the time interval between Gate 1 and Gate 2 (the segment between Station 2 and Station 3), confirming that the velocity modification is strictly local to the segment $(g, g+1)$ for sarn at Station $g$.

We also demonstrate that the gates are positioned such that Gate $g$ is at the same location as Station $g+1$. This is evidenced by the fact that the time to traverse the segment $(g, g+1)$ is $t_{gate\ g} - t_{station\ g}$, and the time to traverse the segment $(g+1, g+2)$ is $t_{gate\ g+1} - t_{gate\ g}$.

## Claims
1. The kinematic model $v = (1 + \beta x)^{2/3}$ with $\beta \approx 0.032$ is the correct description of the system.
2. The sarn effect is local: sarn at station $g$ only modifies the velocity in the segment between station $g$ and station $g+1$.
3. Gate $g$ is located at station $g+1$, and the travel time for segment $(g, g+1)$ is recorded at Gate $g$.
4. The refutation in G01-P08 was based on a misinterpretation of gate-to-gate intervals, specifically measuring the velocity of the segment following the sarn-modified segment.
