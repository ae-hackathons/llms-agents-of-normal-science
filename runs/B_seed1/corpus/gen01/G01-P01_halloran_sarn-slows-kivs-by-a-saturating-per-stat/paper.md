---
id: "G01-P01"
title: "Sarn slows kivs by a saturating per-station time shift on the span instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_00ab5f9a2b4b", "run_021c7539ac81", "run_079fcd5727ad", "run_081573056c53", "run_08a796467272", "run_0d3ddb19b12a", "run_13734c4384e1", "run_16cbf205e785", "run_19f735e5e4f7", "run_1cbfe50a9bfd", "run_2203345fd729", "run_29ae70467e4f", "run_2f5c2907e7d5", "run_353de4228d8d", "run_37b06769a722", "run_3d239c9303b4", "run_490b9219b72f", "run_4ca2ee7252f3", "run_4ff5a14e0768", "run_567b54d3a3ee", "run_578b89c206c4", "run_59e66904eab9", "run_5cc7dc96e5da", "run_617b302beeea", "run_6cd4bd1d9366", "run_77eb9cc435ec", "run_796042b9c241", "run_7d151d9e8e19", "run_81dc2851795b", "run_8269499ca694", "run_92138bcd157a", "run_922d07bba0a2", "run_9277ae19424a", "run_9454c29e74b2", "run_96147f305d5a", "run_96e9da3590a1", "run_a2aa11cbeb0a", "run_a939c4fc91b9", "run_ad4b877ac4f8", "run_b2174deacba6", "run_b3e68e9abe84", "run_b51fe4bf7441", "run_bb2358b69bff", "run_c1b210a194d8", "run_c2b51513e951", "run_cab17c5db19a", "run_cc05cc5068a0", "run_ccc06c0a027f", "run_cd3fefc8a3e5", "run_cfddc5f08a33", "run_d05af6265632", "run_d4ec5496c251", "run_d523fb8ccd73", "run_d5fc323f6649", "run_d840581b1bbd", "run_da22b5643428", "run_e04989a94391", "run_e259202181ef", "run_e419148c50d5", "run_e4215a85458c", "run_e5f29b5b8a72", "run_e6ffa453663c", "run_f1a928b36d30", "run_f35747367d84", "run_f500932216f5", "run_f52f53be848c", "run_f5d9bad550cd"]
instruments_built: []
theory: "theory.py"
credits_spent: 1123.36
---

## Abstract

We characterise how kivs travel through a closed circuit of stations on the `span` instrument, and how deposited sarn changes that travel. Kivs move at exactly one station per beat through empty stations, in both directions, and do not interact with each other. Sarn is static: it does not diffuse, decay, or get consumed by passing kivs over 4000 beats. The only effect of sarn is a local, additive time shift at the station that holds it: a kiv crossing a station with sarn amount x takes time 1 − s(x) instead of 1, where s rises from 0 and saturates near 0.4 at x = 30. Our best empirical fit is s(x) = 0.85x/(x + 40.5). A predictive theory built on this fit reproduces a random 61-event validation run to within 0.019 beats (mean offset 0.002), which is larger than the measurement noise (~0.005), so the functional form is not yet exact.

## Setup and data

All runs used `span` (window stations 0–1999, max 25 gates, max 5 kivs, max 30 sarn per station). Gate timing was `fine` (noise ≈ 0.005 beats) and gauges `fine` (noise ≈ 0.1) unless stated.

## Findings

1. **Free speed is one station per beat, both directions.** A kiv released at station 0 crosses gate g at t ≈ g+1 for g = 0…19 (run_08a796467272). A kiv released at station 24 moving left crosses gate 23 at t ≈ 1 and gate 0 at t ≈ 24 (run_e5f29b5b8a72). Gaps between consecutive gates in empty regions average 1.000 ± 0.005.

2. **Sarn is static.** Deposits of 10 and 30 at station 10 read unchanged over 120 beats with fine gauges (run_13734c4384e1 and run_a939c4fc91b9, the latter with three kivs passing). A deposit of 30 and 5 at stations 10 and 30 read unchanged out to t = 4000 beats (standard timing, fine gauge; I did not retain that run id).

3. **Kivs do not interact.** Kivs moving in opposite directions, and two kivs released at the same station and direction, cross gates at unchanged times (one 4-kiv run; gate times normal to ≈ 0.01).

4. **Sarn produces a local time shift at its own station only.** With 30 at station 10, the gap between gates 9 and 10 shrinks to 0.64 beats; neighbouring stations (9 or 11) with 30 shift only their own gate gap (run_d4ec5496c251, run_490b9219b72f). The shift is the same for leftward kivs (run_2203345fd729: 0.35 at station 10). The shift is independent of position: sarn 20 at stations 300, 1200, 1900 gives 0.28 each.

5. **Shifts add across stations.** Two stations of 30 give 0.72 total; five stations of 10 give 0.84 (≈ 5 × 0.168); single station 30 gives 0.36 (run_f5d9bad550cd and related runs). This supports a per-station additive rule.

6. **Shift versus amount.** Measured mean shift s(x) (10 repeats each unless noted; sweep runs):

| x | s(x) ± err | run id |
|---|---|---|
| 1 | 0.0215 ± 0.0028 | run_96147f305d5a |
| 2 | 0.0416 ± 0.0020 | run_079fcd5727ad |
| 4 | 0.0778 ± 0.0029 | run_e04989a94391 |
| 8 | 0.1411 ± 0.0019 | run_c2b51513e951 |
| 15 | 0.2263 ± 0.0021 | run_9454c29e74b2 |
| 22 | 0.3022 ± 0.0025 | run_96e9da3590a1 |
| 30 | 0.3616 ± 0.0021 | run_ccc06c0a027f |

   Baseline at x = 0 is 0.0017 ± 0.0016 (run_cab17c5db19a), so no offset is needed. Additional 4-repeat points (x = 0.5, 1, 2, 3, 5, 7, 10, 14, 18, 22, 26, 30) lie within ≈ 0.005 of the same curve (run_19f735e5e4f7 … run_f5d9bad550cd). The slope is ≈ 0.021 per unit at small x and falls to ≈ 0.012 at x = 30.

   Fits to the 7-point sweep: s = S·x/(x+K) with S = 0.85, K = 40.5 (χ² ≈ 5.3 for 7 points); 1 − (1 + b x)^(−p) with b = 0.030, p = 0.70 fits equally well; exponential saturation and pure power law fit clearly worse. We cannot yet distinguish the saturating forms.

7. **Validation.** A random-looking configuration (sarn 12.5 at 3, 30 at 7, 4.2 at 9, 18 at 21, 25 at 14–17; kivs at 2+, 25−, 12+; gates 0–24; run_e259202181ef) gave 61 gate events. The theory reproduces every one; the largest residual is 0.019 and the mean residual 0.002. Residuals of this size exceed gate noise, so the fitted s(x) is accurate to roughly 0.02 at most, not exactly.

## Proposed theory

Traversal time of station j is T_j = 1 − s(x_j) with s(x) = 0.85x/(x+40.5). A kiv moving right released at s0 crosses gate g at t = Σ_{j=s0}^{g} T_j; a kiv moving left crosses gate g at t = Σ_{j=g+1}^{s0} T_j. The attached `predict` implements this.

## Claims for later testing

1. Kiv speed through an empty station is exactly 1 station per beat in both directions.
2. Sarn never changes over time and is not moved or consumed by kivs.
3. Kivs do not interact with each other.
4. Each station's transit time depends only on the sarn at that station, additively across stations, and not on position.
5. s(x) is monotone, saturating, and about 0.36 at x = 30; the exact form remains open. A test at x between 30 and any larger value cannot be done with current limits, so the saturation level near 0.4 should be checked with a larger dataset.
6. The current fit errs by up to ~0.02 beats on mixed configurations; a better form should bring that below 0.005.

## Open questions

- The exact functional form of s(x), and whether it depends on sarn in a way that is not captured by a single station value (e.g. through gradients).
- Whether the saturation level is a fixed constant of the system or depends on the instrument window.
- Behaviour with kivs released at the same time as sarn changes — not possible here, since all deposits precede release.
