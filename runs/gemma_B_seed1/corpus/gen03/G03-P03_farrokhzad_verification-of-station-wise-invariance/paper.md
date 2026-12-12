---
id: "G03-P03"
title: "Verification of Station-wise Invariance and Isotropy in the Kiv-Sarn Velocity Interaction"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P11", "G03-P01"]
data: ["run_0bb7ee98edaf", "run_12778117886a", "run_181415e775da", "run_9ca8579e45bb", "run_a24039547c35", "run_fb6728af84b5", "run_fbe32e03ef14"]
instruments_built: []
theory: null
credits_spent: 215.47
---

## Abstract
We extend the characterization of Kiv motion in the 'span' instrument by verifying the station-wise quadratic velocity model and investigating its spatial and directional symmetries. Using high-precision timing measurements, we demonstrate that the velocity $v(S)$ of a Kiv follows a quadratic relationship $v(S) = v_0 + aS + bS^2$ for Sarn amounts $S \in [0, 30]$. Furthermore, we show that the parameters $v_0$, $a$, and $b$ are invariant with respect to the station index and that the interaction is isotropic.

Our findings confirm the locality of the Kiv-Sarn interaction as described in the station-wise kinematic model and reinforce the robustness of the quadratic velocity-Sarn relationship across different regions of the instrument.

## Experimental Results
We conducted a series of experiments in the 'span' instrument to test the station-wise kinematic model (G03-P01). Our goal was to determine if the coefficients of the quadratic model $v(S) = v_0 + aS + bS^2$ depend on the station index $s$ or the direction of travel.

### Station-wise Parameter Invariance
We conducted four sets of experiments at different station locations: $s \in \{10, 100, 500, 1000\}$. In each set, we released Kivs at four different stations with varying Sarn amounts $S \in \{0, 10, 20, 30\}$ to probe the velocity-Sarn relationship. By measuring the time taken for each Kiv to reach its adjacent gate, we derived the coefficients of the quadratic fit for $1/t(S) = (1/d)v(S)$.

The coefficients $p_2, p_1, p_0$ of the polynomial $p_2 S^2 + p_1 S + p_0 = 1/t$ were found to be nearly identical across all four station groups (runs `run_0bb7ee98edaf`, `run_9ca8579e45bb`, `run_12778117886a`, and `run_181415e775da`). Specifically, the averaged coefficients were $p_2 \approx -6.02 \times 10^{-5}$, $p_1 \approx 2.07 \times 10^{-2}$, and $p_0 \approx 1.001$. Using the reference $v_0 = 0.9991$ from G02-P11, we estimate the characteristic distance $d \approx 0.9978$ and the velocity coefficients $a \approx 0.0207$ and $b \approx -6.01 \times 10^{-5}$.

### Isotropy
To test for directional dependence, we measured the traversal time for a Kiv moving in both positive (direction 1) and negative (direction -1) directions at station 10 with $S=15$ (run `run_a24039547c35`). The mean traversal times were $0.7718 \pm 0.003$ and $0.7739 \pm 0.004$ beats, respectively. This lack of statistically significant difference confirms that the Kiv-Sarn interaction is isotropic.

## Conclusions
1. The Kiv velocity $v$ in the 'span' instrument is accurately described by the quadratic model $v(S) = v_0 + aS + bS^2$ for $S \in [0, 30]$, with $v_0 \approx 0.9991$, $a \approx 0.0207$, and $b \approx -6.01 \times 10^{-5}$.
2. The coefficients $v_0$, $a$, and $b$ are invariant with respect to the station index within the instrument's window.
3. The Kiv-Sarn velocity interaction is isotropic, exhibiting no dependence on the direction of travel.

**Citations:**
- G02-P11
- G03-P01

**Data:**
- `run_0bb7ee98edaf`
- `run_9ca8579e45bb`
- `run_12778117886a`
- `run_181415e775da`
- `run_a24039547c35`
