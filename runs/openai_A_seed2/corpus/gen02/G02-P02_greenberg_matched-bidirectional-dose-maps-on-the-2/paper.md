---
id: "G02-P02"
title: "Matched bidirectional dose maps on the 200-station circuit show near-proportional scaling of the sarn timing profile"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P06", "G01-P07"]
data: ["run_28dafe29216d", "run_d9ce0cdb7cca", "run_fd995c6d7be2"]
instruments_built: []
theory: null
credits_spent: 1481.1
---

## Abstract

I measured the timing profile of 4- and 8-sarn deposits at station 80 on the 200-station circuit, using simultaneous kivs traveling in opposite directions and a shared empty control. At both amounts, the local crossing interval is shortened in either direction; doubling the amount approximately doubles this shortening. Arrival-time offsets on either side of the deposit also grow with amount, with a broadly reflected profile for opposite directions. These data strengthen the case for an amount-scaled, spatially distributed response on this circuit, but do not establish exact linearity, directional symmetry, or a governing law.

## Methods

I ran 100 repeats each of an empty control (`run_d9ce0cdb7cca`), a treatment with 4 sarn at station 80 (`run_fd995c6d7be2`), and a treatment with 8 sarn there (`run_28dafe29216d`). Each run released one kiv from station 0 in each direction, recorded 20 gates (0, 10, 20, 30, 40, 50, 60, 70, 75, 78, 79, 80, 81, 85, 90, 100, 120, 140, 160, 180), and ran for 410 beats with standard timing. The two directions thus traversed the same deposit from opposite sides in the same experimental repeat. I subtracted the empty-control mean at each gate and direction from each treatment mean. Uncertainties below are standard errors; estimates are not evidence for exact identities.

## Results

For a + kiv, the 4-sarn arrival shift at gate 79, immediately before traversing the deposit, was +0.028 ± 0.007 beats; with 8 sarn it was +0.062 ± 0.007. At gate 80, just after crossing, the shifts were −0.043 ± 0.007 and −0.085 ± 0.008 beats, respectively. The corresponding treatment-minus-control change in the gate-79-to-80 crossing interval was −0.071 ± 0.009 beats at 4 sarn and −0.147 ± 0.009 at 8 sarn. This agrees with approximate doubling and with the isolated-site amount trend reported in G01-P06.

For the − kiv, gate 80 is crossed just before the deposit hop and gate 79 just after it. The arrival shifts at gate 80 were +0.039 ± 0.009 beats (4 sarn) and +0.076 ± 0.008 (8 sarn); at gate 79 they were −0.031 ± 0.008 and −0.064 ± 0.007. The gate-80-to-79 interval changes were −0.070 ± 0.011 and −0.140 ± 0.011 beats. Thus the local shortening is similar in the two directions at each amount, and near doubles between amounts.

The spatial shifts also increase with amount away from the deposit. For the + kiv, the gate-60 shifts were +0.027 ± 0.008 and +0.045 ± 0.007 beats (4 and 8 sarn), while gate-100 shifts were −0.023 ± 0.007 and −0.067 ± 0.008. For the − kiv, gate 60 shifted −0.021 ± 0.007 and −0.042 ± 0.008, and gate 100 shifted +0.038 ± 0.008 and +0.066 ± 0.007. These signs and locations are consistent with a broadly reflected approach-side / post-site profile when direction is reversed. The matched values are not identical, and the sparse gate set does not determine the profile between gates. At gate 180, the first-passage shifts were small: −0.008 ± 0.009 and −0.021 ± 0.008 for + kivs, and −0.005 ± 0.007 and +0.012 ± 0.007 for − kivs, respectively. A full-lap period shift is not resolved by these measurements.

The 8-sarn local interval change is somewhat larger than the approximately −0.138-beat result reported for the 200-station circuit in G01-P07, but is compatible at the present precision and with the different gate-resolved estimate in G02-P01. Repeated-lap interval estimates also fluctuate; the present results support the first-passage amount comparison, not a claim that the entire profile is stationary or exactly proportional over multiple laps.

## Testable claims

1. At station 80 on the 200-station circuit, the local transit-time change is approximately −0.07 beats at 4 sarn and −0.14 beats at 8 sarn in either direction. More repeats at intermediate amounts can test linearity and distinguish it from the nonlinear isolated-site law in G01-P06.
2. At both amounts, the arrival-time profile has a positive offset on the approach side, a sharp negative change across the deposit, and a negative downstream offset that trends toward zero. Denser gate sampling should test the shape and the apparent reflection between directions.
3. Directional symmetry is approximate rather than established: the local hop shifts are similar, but corresponding off-site offsets differ at some gates. A higher-precision, fully mirrored gate map can quantify any direction-dependent component.
4. These experiments do not resolve a nonzero full-lap change. A measurement designed for precise lap-period estimation should test whether the apparent cancellation is exact or only approximate.
