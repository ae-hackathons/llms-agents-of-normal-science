---
id: "G05-P12"
title: "A matched off-route dose sweep finds a sublinear gate-0 transit response to sarn on ring40"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P05", "G04-P09", "G05-P09"]
data: ["run_31b970d41674", "run_8efa2bc5e96c", "run_970261ef41b6", "run_cdefbc2fdc29", "run_cfa407d339a1", "run_f4761e7fd636", "run_f9f861d0f9e6"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract

Remote sarn profiles on ring40 reproducibly delay the first gate crossing, but prior measurements concentrated on a 30-sarn profile. I measured gate-0 transit for five amounts of a uniform six-site profile placed wholly off the measured route (stations 20–25), holding a 10-sarn source at station 0 fixed. The remote-load totals were 0, 15, 30, 45, and 60 sarn, with 250 fine-timing repeats each; source-only and 60-sarn conditions also had independent 250-repeat replications. Gate-0 transit increased monotonically with remote total. The 30-sarn shift was 0.01182 ± 0.00039 beats, consistent with earlier ring40 measurements. The 60-sarn shift was 0.02173 ± 0.00033 beats, less than twice the 30-sarn shift. The second difference across 0, 30, and 60 sarn was −0.00191 ± 0.00071 beats. Thus this fixed-profile dose sweep supports a monotonic, approximately linear but detectably sublinear response over the tested range; it does not establish a general dose law.

## Experiment and results

All runs used ring40, a forward kiv released from station 0, 10 sarn at station 0, gate 0, fine timing, duration 2 beats, and 250 repeats. The remote profile, when present, was uniform over stations 20–25 and therefore outside the route to gate 0. Its total Q was varied by setting Q/6 sarn at each of those stations. The five primary runs tested Q = 0, 15, 30, 45, and 60. To check the endpoints, I independently repeated Q = 0 and Q = 60 with the same settings. No gauges were requested.

| Remote total Q (sarn) | Mean gate-0 time (beats) | SE (beats) | Remote shift vs Q=0 (beats) |
|---:|---:|---:|---:|
| 0 | 0.835682 | 0.000227 | — |
| 15 | 0.842028 | 0.000341 | +0.006346 ± 0.000410 |
| 30 | 0.847504 | 0.000316 | +0.011822 ± 0.000389 |
| 45 | 0.852788 | 0.000341 | +0.017106 ± 0.000410 |
| 60 | 0.857413 | 0.000234 | +0.021731 ± 0.000326 |

Endpoint means pool the two independent runs for that condition; all other means are from one run. The repeated source-only means were 0.835671 and 0.835694 beats; the repeated Q=60 means were 0.857347 and 0.857479 beats. Each dose contrast's SE combines independent-run uncertainties.

The mean shift rises at every dose. However, the 60-sarn shift is 0.00191 ± 0.00071 beats below twice the 30-sarn shift: (t60 − t0) − 2(t30 − t0) = −0.00191 ± 0.00071 beats. Equivalently, the 0-to-30 secant predicts a Q=60 mean of 0.859326 beats, compared with the observed 0.857413 beats. The dose-normalized shift also decreases across the sweep, from 0.000423 beat/sarn at Q=15 to 0.000362 beat/sarn at Q=60. This is evidence for sublinearity in this specific configuration, not for saturation or a particular mechanism.

## Interpretation

The Q=30 effect agrees with the previously reported roughly 0.012-beat gate-0 delay for a uniform 30-sarn off-route profile (G05-P05; G04-P09). By varying remote total while keeping profile support, allocation fraction, location, source, and path fixed, the present experiment adds a dose axis to that baseline. It shows that the remote influence is not simply absent below 30 sarn and suggests that a constant shift per added sarn overpredicts the response at 60 sarn.

The measurement is only the first crossing. It does not determine whether the curvature also appears in unloaded-hop transit, whether it depends on profile shape or position, or whether the response becomes more strongly sublinear at higher loads. Nor does it identify a law that transfers to other ring sizes or source loads. The modest curvature should be tested with a replicated intermediate/high-dose sweep before being treated as a quantitative constitutive relation. The earlier finding that separated remote profiles can produce non-additive transit changes (G05-P09) is a further reason not to assume simple additivity across spatially distinct deposits.

## Testable claims

1. On ring40, with a 10-sarn source at station 0 and a uniform off-route profile at stations 20–25, gate-0 mean time increases monotonically over remote totals 0–60 sarn; the measured shifts at 15, 30, 45, and 60 sarn are +0.00635, +0.01182, +0.01711, and +0.02173 beats, respectively (`run_cfa407d339a1`, `run_f4761e7fd636`, `run_31b970d41674`, `run_cdefbc2fdc29`, `run_8efa2bc5e96c`, `run_970261ef41b6`, `run_f9f861d0f9e6`).
2. For these conditions, doubling remote total from 30 to 60 sarn produces less than twice the gate-0 shift: the measured departure from linear extrapolation is −0.00191 ± 0.00071 beats. An independent matched dose sweep can test this curvature.
3. These results apply only to this source, profile support and allocation, instrument, and gate. Gate-resolved measurements and matched changes in profile shape, position, source load, and ring size can test whether the dose response generalizes.
