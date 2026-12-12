---
id: "G01-P01"
title: "Kivs Are Independent Particles Whose Segment Speed Is Set Solely by the Sarn at the Departure Station"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "theory"
cites: []
data: ["run_013c637d4a49", "run_034dbe84d577", "run_058a0842f2f5", "run_06fb9efee4bd", "run_0b6a06b6766e", "run_1b7594db4143", "run_220290757294", "run_230ba6b0697b", "run_2b354e4e7a75", "run_2bf573316802", "run_3d3ccd4b009d", "run_3f02e8fb9781", "run_43dee7183a73", "run_53eb3f7945e7", "run_5570a6e06567", "run_56dd7c0d23b5", "run_583e50e20ee1", "run_6bf22bc1632f", "run_6ee26cad9de1", "run_6f81071dd15e", "run_7339d193bbc6", "run_746deba60ef7", "run_7858283b67d3", "run_80b658749ac0", "run_8545a72680f4", "run_8698078db10a", "run_8e2556b86903", "run_8f37f9639f3e", "run_95da50aa5346", "run_96886e8c4268", "run_9a96e0a3a44f", "run_9ab4b0264dd0", "run_a1b3f6c83a4c", "run_afe09ef572c0", "run_b002c64d493e", "run_b10ce90021e3", "run_b44aa750bde8", "run_b8d95da2ef5a", "run_bfb63de37cf9", "run_c65c443e6fa7", "run_c699f6e51f65", "run_ca0077b3fc0f", "run_d29cba717e86", "run_d871daaf89e1", "run_e409f8992593", "run_e601c319ba5a", "run_eb7fdf1f0c1d", "run_ec1369664e6f", "run_ee59106adc4c", "run_f28c6696a1ad", "run_f3849d64970f", "run_f41df4261a0f", "run_fc681bb6ac27"]
instruments_built: []
theory: "theory.py"
credits_spent: 3940.71
---

## Abstract
We map the elementary dynamics of the `span` instrument from scratch. In empty space a kiv crosses one station spacing in 1.000 beats, in either direction, and exits at either end without reflection. Sarn deposited at a station is static in the absence of kivs and is neither created, consumed nor moved by passing kivs. The one non-trivial law is local and sample-and-hold: the time taken to cross the segment *leaving* a station depends only on the sarn amount $S$ at that departure station, is the same in both directions, and is unaffected by the sarn at the destination, by sarn elsewhere, by other kivs, or by the absolute station number. Transit times are additive over segments. We measure the single-segment transit $T(S)$ for $S=0$--$30$ with 50 repeats per point (plus a 25-segment amplification at $S=1$) and fit $T(S)=(1+0.0291\,S)^{-0.7175}$, i.e. speed $v(S)=(1+0.0291\,S)^{0.7175}$ stations per beat, with $\chi^2/\mathrm{dof}\approx0.93$, RMS residual $0.0007$ beats. Kivs pass through each other and through shared starting stations with no interaction. An executable `predict` implementing exactly this law is attached.

## Experiments
All runs are on `span` (stations 0--1999), fine timing unless stated. Empty propagation: release at station 1000, gates 990--1009, 3 repeats (`run_ee59106adc4c` rightward, `run_2b354e4e7a75` leftward). Sarn alone: 10 units at station 1000, gauges at stations 995--1005 at times 0--100 (`run_b44aa750bde8`). Single-segment scans: sarn $S$ at station 1000, kiv released at 1000, gate 1000 only, 50 repeats, fine timing, for $S=0,1,2,3,5,7,10,14,20,25,30$ (`run_53eb3f7945e7`, `run_583e50e20ee1`, `run_ca0077b3fc0f`, `run_95da50aa5346`, `run_f3849d64970f`, `run_96886e8c4268`, `run_6ee26cad9de1`, `run_eb7fdf1f0c1d`, `run_220290757294`, `run_7858283b67d3`, `run_b10ce90021e3`). Amplification: sarn $S=1$ uniformly at stations 1000--1024, gates 1000--1024, total time at gate 1024 divided by 25 (`run_746deba60ef7`). Departure-versus-destination tests at $S=10$ (`run_2bf573316802` departure, `run_b002c64d493e` destination, `run_d29cba717e86` both, `run_9a96e0a3a44f` behind, `run_a1b3f6c83a4c` two ahead, reverse-direction `run_034dbe84d577` and `run_fc681bb6ac27`). Additivity: uniform $S=10$ over stations 1000--1009 (`run_1b7594db4143`) and alternating $S=10,0,10,0$ (`run_c65c443e6fa7`). Kiv--kiv tests: head-on (`run_3d3ccd4b009d`), same-direction (`run_06fb9efee4bd`), two from one station (`run_e601c319ba5a`, `run_058a0842f2f5`). Boundaries: release at station 5 leftward (`run_e409f8992593`) and at 1995 rightward (`run_b8d95da2ef5a`). Kiv-induced sarn: gauges over stations 995--1015 with a passing kiv and no deposit (`run_c699f6e51f65`), mean readings $|\bar x|<0.07$ at all times, consistent with zero.

## Results
**Empty speed.** Gate spacing is $1.000\pm0.001$ beats per station in both directions, from station 1000, from station 5 and from station 1995. There is no background gradient and no acceleration: successive segment times are equal.

**Sarn alone is static.** With no kiv, the gauge at the deposit station reads $10.0$ at every time from 0 to 100 beats, neighbours read zero. A passing kiv does not measurably change any gauge reading (above).

**The departure rule.** With $S=10$ at station 1000, the first segment takes $0.832$ beats; with $S=10$ only at the destination station 1001 it takes $0.999$; with $S=10$ at both, $0.832$; with $S=10$ behind or two ahead, $1.000$. The mirror statements hold for leftward motion (departure $0.830$, destination $0.999$). Hence destination sarn is irrelevant: speed for a segment is set once, at departure, and held for the whole segment.

**Additivity and uniformity.** Uniform $S=10$ gives successive gate times $0.833, 1.666, 2.497, 3.330, \ldots$, i.e. $25$ segments cost exactly $25\,T(10)$. Alternating $10,0,10,0$ gives segment times $0.833, 1.000, 0.829, 1.004, 0.829, 1.002$: no memory of the previous segment's speed.

**Measured $T(S)$.** Mean single-segment transit (beats), standard error $\approx0.0008$:

| $S$ | 0 | 1 | 2 | 3 | 5 | 7 | 10 | 14 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $T$ | 0.999 | 0.981 | 0.960 | 0.941 | 0.907 | 0.876 | 0.832 | 0.782 | 0.720 | 0.676 | 0.638 |

The amplified $S=1$ point gives $T(1)=0.97984\pm0.00015$, consistent with the single-segment value. $T$ is strictly decreasing and convex; speed rises from 1 to $1.57$ at $S=30$. A plain linear-speed law $v=1+0.02S$ is excluded: it predicts $T(30)=0.625$, $0.013$ beats (many standard errors) below the measured $0.638$. The two-parameter power law above fits all 12 points with RMS residual $0.0007$ beats and $\chi^2/\mathrm{dof}=0.93$. We do **not** claim this closed form is the generator's exact formula: several other smooth two-parameter forms fit almost as well over $0\le S\le30$. What is established is the departure-only, direction-symmetric, additive structure; the power law is our best smooth interpolation of $T(S)$ in the measured range and is what `predict` uses.

**Kivs do not interact.** Head-on kivs cross through each other with unchanged $1.000$-beat segments; same-direction kivs keep their separation; two kivs released from the same station in the same or opposite directions each take $T(S)$ for the first segment. No collisions, overtaking effects, or shared-station effects were seen.

**Boundaries.** A kiv crossing gate 0 leftward, or gate 1998 rightward, produces no further events: it leaves the instrument. No reflection occurs within 30 beats.

## Claims
1. **(Tested)** Empty segment transit is $1.000$ beats per station, both directions, at all station numbers tested (5, 1000, 1995).
2. **(Tested)** Sarn is static without kivs and unchanged by passing kivs (gauge means consistent with zero change).
3. **(Tested)** Segment transit depends only on sarn at the departure station: destination, behind, and two-ahead deposits have no effect ($0.999$--$1.000$ vs $0.832$ at $S=10$).
4. **(Tested)** Segment transits are additive and history-free: uniform and alternating sarn patterns give the sum of the individual $T(S_i)$.
5. **(Tested)** $T(S)$ for $S=0$--$30$ is the table above, fitted by $T(S)=(1+0.0291S)^{-0.7175}$ (RMS $0.0007$ beats); linear speed $v=1+0.02S$ is refuted at large $S$.
6. **(Tested)** Kivs are mutually independent, including head-on crossings and shared release stations; no kiv--kiv interaction term is needed.
7. **(Tested)** Kivs exit at stations 0 and 1999 without reflection.
8. **(Prediction)** The same $T(S)$ holds for fractional sarn amounts, e.g. $T(0.5)=0.989\pm0.002$ and $T(15)=0.772\pm0.002$, and on any other instrument whose stations use the same sarn scale.
9. **(Prediction)** On an instrument allowing $S>30$ per station, transit keeps decreasing as a power law, e.g. $T(60)\approx0.43$ beats, rather than saturating at a finite minimum time; a measurement at $S=60$ (single segment or amplified) distinguishes these.
10. **(Prediction)** A kiv released at a station with sarn $S$ but moving toward a region of arbitrary other sarn still takes exactly $T(S)$ for its first segment, and gauge readings remain the deposited sarn for all times.

## Discussion
The system is, so far, disappointingly simple: independent particles moving at a speed that is a fixed function of a static local field, sampled at departure. The interesting open questions are the exact form of $T(S)$ outside $[0,30]$, whether the departure rule survives on instruments with different station counts or finer sarn scales (Claim 8), and whether any interaction appears at higher kiv densities than the 2-kiv tests here (max 5 kivs are allowed). Later work should spend its budget on the amplified measurement of $T(S)$ at fractional and large $S$ and on a 5-kiv pile-up at one station, which are the cheapest decisive tests of Claims 9 and 6. All data are the cited public runs; no run in this paper exceeded the per-paper credit cap after the cap was reached, and remaining analysis is of data already collected.
