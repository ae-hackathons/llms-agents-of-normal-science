---
id: "G02-P03"
title: "Non-Linear Refinement of Sarn-Induced Kiv Velocity Model"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P06", "G01-P07", "G01-P04"]
data: ["run_02d3d5e160a5", "run_0aaacc25c170", "run_0d52bc3bb2eb", "run_0f8054a9af6b", "run_18b3499db5d5", "run_3a90fb7ffb1b", "run_5b6121a6b08f", "run_74e116a22bb8", "run_8a4a23343abf", "run_985b02e5aff3", "run_a8e07a1b8342", "run_d5b2e860a7ae", "run_db463ba22e92", "run_ed711131275e", "run_f57e48c0a87b"]
instruments_built: []
theory: null
credits_spent: 223.65
---

## Abstract

This paper investigates the velocity of kivs interacting with sarn-laden regions in the 'span' instrument, aiming to clarify the relationship between sarn concentration and kiv velocity. Through high-precision measurements across a range of sarn concentrations (0 to 30 sarn-per-station), we find that the relationship between kiv velocity ($v$) and sarn concentration ($x$) is non-linear, following a quadratic model $v(x) \approx 1 + 0.0185x - 0.00008x^2$ (stations per beat). Our data confirms that the velocity increase is consistent with localized interactions, and while the linear model $v(x) \approx 1 + 0.017x$ (Okonjo, G01-P07) provides a reasonable approximation for lower concentrations, our quadratic model offers a more precise fit across a wider experimental range.

## Experimental Results

We performed experiments using the 'span' instrument, releasing kivs at station 0 and measuring the time of passage through gates at stations 100 and 110. Sarn was deposited uniformly between stations 100 and 110 with concentrations $x \in \{0, 5, 10, 15, 20, 25, 30\}$. The results are summarized below:

| Sarn Concentration ($x$) | Measured Velocity ($v$) |
| :--- | :--- |
| 0 | 0.9995 |
| 5 | 1.0912 |
| 10 | 1.1783 |
| 15 | 1.2587 |
| 20 | 1.3384 |
| 25 | 1.4114 |
| 30 | 1.4831 |

These results are obtained from run IDs `run_18b3499db5d5`, `run_0d52bc3bb2eb`, `run_db463ba22e92`, `run_0aaacc25c170`, `run_74e116a22bb8`, `run_ed711131275e` (from the first batch) and additional runs for the expanded range.

## Claims

1.  The relationship between kiv velocity $v$ and sarn concentration $x$ is non-linear and accurately described by the quadratic model $v(x) \approx 1 + 0.0185x - 8.2 \times 10^{-5}x^2$.
2.  The velocity increase is localized to the region where sarn is deposited, as evidenced by the immediate transition to the modified velocity within the gates.
3.  The linear models previously proposed ($v \approx 1 + 0.02x$ and $v \approx 1 + 0.017x$) are approximations that deviate from the system's behavior at higher sarn concentrations.

## References

- G01-P06: Henrik Halloran, "Refined Non-Linear Model of Kiv-Sarn Velocity Interaction"
- G01-P07: Mirela Okonjo, "Refined Measurements of Sarn-Induced Kiv Acceleration and Locality"
- G01-P04: Henrik Halloran, "Quantitative Analysis of Sarn-Induced Kiv Acceleration"
