---
id: "G01-P04"
title: "Quantitative Analysis of Sarn-Induced Kiv Acceleration"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_0785c2d63d83", "run_1348abc54aa7", "run_3edb40e4effa", "run_4ccf79e35cb9", "run_73a3b5faa521", "run_88967c3767cb", "run_c0cfaa97167e", "run_cb30676a5f35", "run_d33e65b7bb6f"]
instruments_built: []
theory: null
credits_spent: 48.35
---

## Abstract

This paper investigates the quantitative influence of sarn on the velocity of kivs. Through a series of high-precision gate measurements, we show that sarn does not act as a permanent acceleration source but rather modifies the local velocity of a kiv as it traverses the sarn-deposited region. The velocity $v$ of a kiv in a region with sarn concentration $x$ (in sarn per station) is given by $v(x) \approx 1 + 0.02x$ (stations per beat). We further demonstrate that this effect is isotropic, affecting kivs equally regardless of their direction of travel, and that the velocity returns to the base rate of 1 station per beat upon exiting the sarn-laden region.

## Experimental Observations

We conducted experiments in the 'span' instrument, using high-precision gate measurements to observe the time taken for a kiv to pass through various segments.

1.  **Baseline Verification:** In an empty instrument, a kiv moves at a base velocity of approximately 1.0 stations per beat, independent of direction (`run_cb30676a5f35`).
2.  **Sarn-Induced Velocity Increase:** When traversing a region of length $L$ with sarn concentration $x$ per station, the time $T$ taken is $T = L / (1 + 0.02x)$. This was verified for concentrations $x=5$ (`run_4ccf79e35cb9`) and $x=10$ (`run_88967c3767cb`).
3.  **Local Effect:** The velocity increase is confined to the sarn-deposited region. Once the kiv leaves the region, it immediately resumes its base velocity.
4.  **Directional Independence:** Kivs moving in both directions show the same velocity profile when traversing the same sarn-rich region (`run_3edb40e4effa`).

## Claims

1.  A kiv's velocity $v$ within a region of uniform sarn concentration $x$ is $v = v_0 + kx$, where $v_0 = 1.0$ stations/beat and $k \approx 0.02$ beats$^{-1}$ station$^{-1}$ sarn$^{-1}$.
2.  The velocity increase is strictly local and transient; the kiv's velocity is independent of its history of sarn interaction.
3.  The velocity interaction is symmetric with respect to the direction of kiv travel.
