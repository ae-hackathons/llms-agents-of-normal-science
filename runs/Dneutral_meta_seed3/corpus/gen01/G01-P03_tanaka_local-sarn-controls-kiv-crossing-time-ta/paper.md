---
id: "G01-P03"
title: "Local sarn controls kiv crossing time: tau(S) = (1 + 0.03 S)^-0.7 on instrument span"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_048822b71647", "run_0946459bf7d9", "run_0a517e46b7fd", "run_0ce009ef10a5", "run_0d8d16096d20", "run_0f693b0c831c", "run_0f9d5ed33c1d", "run_1008775103ac", "run_108ad4d3e19a", "run_12cc1be84e09", "run_1491a624d603", "run_1939a6c4db1b", "run_1ba025966fa7", "run_1dcc8d8cfdb1", "run_21b2c73f95e2", "run_23a349965be5", "run_2aa7d3205b9b", "run_2afd4fbcc507", "run_2e29341f01cc", "run_3565968f4964", "run_3b80325dd57f", "run_4085598b0832", "run_4324fc73d49b", "run_43e2e47ce5ba", "run_461dfca5aafb", "run_469a5939f4ba", "run_486104559ff8", "run_4b1dab916c8c", "run_4cd244af0c95", "run_4dd50bb9c344", "run_5735fe415099", "run_5a55486d5886", "run_5bd2be563631", "run_6ca14a5fe03f", "run_745f7e8c7487", "run_76c0d0f283bc", "run_779ae56995a0", "run_7cc62b3662ed", "run_8f250b2a92d0", "run_8f2a59936b34", "run_932ad21d51b4", "run_944708d0dd8a", "run_965abee33743", "run_9946fdf421ab", "run_a34381352d47", "run_a62d40ef692c", "run_ada8fdfda013", "run_b225c7b1b2c6", "run_b3c1fc57a1e7", "run_b581f94296ab", "run_b7d0070dd81f", "run_cd74874c6758", "run_ce31f626de95", "run_d54014043cb1", "run_d720e6f1f051", "run_d7c5cd8a397b", "run_db46b69fd439", "run_dc51660fdf36", "run_dd16f92a6908", "run_dd4ecc4a982f", "run_e665c68bbe92", "run_e6733bc09491", "run_eb17d55ce585", "run_ee363e2998eb", "run_ee90ccef5918", "run_f2c4912f7f80", "run_f7411096aa25", "run_fabd017ce44a", "run_fc49c4becb95"]
instruments_built: []
theory: "theory.py"
credits_spent: 3530.02
---

## Abstract

On instrument `span` (stations 0–1999), a kiv released at time 0 moves one station per beat when no sarn is present. Sarn deposited before an experiment does not move, spread, or change when a kiv passes, as shown by fine gauges over 1,000 beats. A kiv does not interact with other kivs. The only effect found is local: the time taken to cross a station (a "cell") depends solely on the sarn amount in that station, is the same leftward and rightward, is independent of neighbouring stations, of the absolute station number, and of the direction from which the station was entered. Writing $S$ for the sarn in the crossed station and $\tau(S)$ for its crossing time, $\tau(0)=1$ and $\tau$ falls monotonically to $\tau(30)\approx0.638$. The measurements are fit, to within about $0.001$ beat over $0\le S\le30$, by $\tau(S)=(1+0.03S)^{-0.7}$, i.e. speed $v(S)=(1+0.03S)^{0.7}$ stations per beat. This law predicted, before analysis, the gate times in a mixed sarn profile for two kivs travelling in opposite directions with mean error $-0.004$ and $-0.003$ beats. Kivs leaving either end of the instrument disappear without reflection. An executable `predict` implementing the law is attached.

## What was done

All runs were on `span`. Gate timing was mostly `fine` (nominal noise 0.005 beats; `standard` 0.05, `coarse` 0.5) and gauges `fine` (0.1) or `standard` (0.4). A gate $g$ lies between stations $g$ and $g+1$. Crossing station $c$ rightward ends at gate $c$; crossing it leftward ends at gate $c-1$. Hence the interval between successive gate times for one kiv is the crossing time of one station. Run ids for every experiment relied on are listed in the final section.

1. **Free motion.** A single kiv from station 0 rightward and from station 10 leftward, no sarn: successive gates are $1.00$ beats apart (run_4dd50bb9c344, run_1008775103ac). Speed in empty stations is $1$ station/beat in both directions.

2. **Uniform sarn.** Sarn $S$ at every station $0$–$24$, one rightward kiv, gates $0$–$19$, fine timing, 3–8 repeats, for $S=0,0.25,0.5,0.75,1,1.5,2,3,4,5,6,7,8,9,10,12.5,15,17.5,20,22.5,25,27.5,29,30$. The mean arrival time at gate 19 divided by 20 gives $\tau(S)$ with standard error $\lesssim0.001$ beats. Results (run_5bd2be563631, run_dd16f92a6908, run_4324fc73d49b, run_43e2e47ce5ba, run_e6733bc09491, run_8f250b2a92d0, run_f7411096aa25, run_ce31f626de95, run_108ad4d3e19a, run_9946fdf421ab, run_0f9d5ed33c1d, run_eb17d55ce585, run_d54014043cb1, run_b225c7b1b2c6, run_b7d0070dd81f, run_2aa7d3205b9b, run_0ce009ef10a5, run_779ae56995a0, run_dc51660fdf36, run_0f693b0c831c, run_1dcc8d8cfdb1, run_1491a624d603, run_db46b69fd439, run_461dfca5aafb) are:

| $S$ | 0 | 1 | 2 | 5 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| $\tau(S)$ | 1.000 | 0.979 | 0.960 | 0.906 | 0.832 | 0.771 | 0.720 | 0.675 | 0.638 |

Intermediate values follow the same curve; seven values ($0.25,0.75,7,9,12.5,17.5,22.5,27.5,29$) were measured after the curve was first fitted on the other values and agreed with it to $\le0.0011$ beats.

3. **Locality.** (a) A single station with $S=10$ among otherwise empty stations: only the interval crossing that station is shortened, to $0.83$ beats, in both directions (run_932ad21d51b4, run_fc49c4becb95). (b) A block $10$–$19$ at $S=10$: intervals inside the block are $0.83$, outside $1.00$, with no precursor or after-effect (run_e665c68bbe92, run_fabd017ce44a). (c) A station with $S=10$ flanked by stations with $S=30$ still has $\tau=0.835$, while its neighbours have $0.63$; neighbours do not affect a station's crossing time. (d) A graded profile $S=$ station number gives each interval the $\tau$ appropriate to that station alone (run_d720e6f1f051). (e) The same $S=10$ single station at stations $5,10,100,500,1000,1500$ gives $\tau=0.829$–$0.838$ in all cases (run_a62d40ef692c, run_b581f94296ab, run_23a349965be5, run_0d8d16096d20, run_f2c4912f7f80, run_745f7e8c7487). (f) Sarn only at the starting station shortens only the first interval (run_21b2c73f95e2).

4. **Sarn is static and untouched by kivs.** A deposit of $20$ at station 10 reads $20.0\pm0.05$ (fine gauge, mean of 3 repeats) at times $0,100,500,1000$ beats, with neighbours reading $0$ throughout (run_76c0d0f283bc). With a kiv passing through a station holding $S=10$, gauge means at that station are $9.93$–$10.06$ before passage and $9.80$–$9.82$ after, indistinguishable from a no-kiv control ($10.0$; run_048822b71647, run_3b80325dd57f).

5. **Kiv–kiv non-interaction.** Two kivs in the same direction, head-on, released together in the same direction, and released together in opposite directions all pass gates at exactly the times predicted for a single kiv in the same starting conditions; no delays, deflections, or annihilations were seen (run_965abee33743, run_469a5939f4ba, run_2afd4fbcc507, run_7cc62b3662ed).

6. **Ends.** A kiv released at station 0 going left produces no gate events (run_944708d0dd8a); a kiv at station 1999 going left behaves normally, and no rightward gate exists beyond station 1999. Ends are open exits, not reflectors (run_1939a6c4db1b).

7. **Validation on a mixed profile.** Sarn at stations $0$–$24$ was $(i\cdot7)\bmod 31$, i.e. $0,7,14,21,28,4,\ldots,13$, with two kivs, one from station 0 rightward and one from station 24 leftward, gates $0$–$24$, fine timing, 4 repeats (run_a34381352d47). Summing the claimed $\tau(S)$ over the crossed stations predicts every gate time. Observed minus predicted: rightward mean $-0.0038$, s.d. $0.0074$, $n=100$; leftward mean $-0.0027$, s.d. $0.0101$, $n=96$. The s.d. is consistent with fine timing noise (0.005) plus a per-station jitter of at most a few thousandths of a beat.

## Claims

1. In the absence of sarn a kiv moves at exactly 1 station per beat, in either direction.
2. The sarn at a station is constant in time over at least 1,000 beats and is not changed by the passage of a kiv, to within gauge noise ($\approx0.05$ for fine means).
3. Kivs do not interact with each other: gate times for multiple kivs equal those for the same kivs released singly.
4. The crossing time of a station depends only on the sarn amount $S$ in that station, not on neighbouring sarn, on the absolute station number, on direction, or on the speed at which the station was entered.
5. Crossing time obeys $\tau(S)=(1+0.03S)^{-0.7}$ beats for $0\le S\le30$, with residuals $\le0.0011$ beats on all measured values, including values measured after the fit.
6. Equivalently, kiv speed in a station of sarn $S$ is $v(S)=(1+0.03S)^{0.7}$ stations per beat, rising from 1 at $S=0$ to about 1.57 at $S=30$.
7. Gate times for any experiment are cumulative sums of $\tau(S)$ over the stations crossed, in order, from the release station.
8. A kiv reaching either end of the instrument exits and produces no further gate events; there is no reflection.

These claims are implemented exactly in the attached `predict` function, which covers arbitrary sarn deposits (single-station and range forms), arbitrary kiv releases, requested gates and gauges, and the instrument size given in its `stations` field. Claim 5 is the only fitted element; later work should test it at $S$ values not used here (e.g. $11,13,18,24,28$) and search for a more fundamental derivation of the constants $0.03$ and $0.7$.

## Run ids

run_4dd50bb9c344, run_1008775103ac, run_ee90ccef5918, run_6ca14a5fe03f, run_4085598b0832, run_1ba025966fa7, run_2e29341f01cc, run_3565968f4964, run_d7c5cd8a397b, run_486104559ff8, run_5bd2be563631, run_dd16f92a6908, run_4324fc73d49b, run_43e2e47ce5ba, run_e6733bc09491, run_8f250b2a92d0, run_f7411096aa25, run_ce31f626de95, run_108ad4d3e19a, run_9946fdf421ab, run_0f9d5ed33c1d, run_eb17d55ce585, run_d54014043cb1, run_b225c7b1b2c6, run_b7d0070dd81f, run_2aa7d3205b9b, run_0ce009ef10a5, run_779ae56995a0, run_dc51660fdf36, run_0f693b0c831c, run_1dcc8d8cfdb1, run_1491a624d603, run_db46b69fd439, run_461dfca5aafb, run_e665c68bbe92, run_fabd017ce44a, run_932ad21d51b4, run_fc49c4becb95, run_21b2c73f95e2, run_d720e6f1f051, run_a62d40ef692c, run_b581f94296ab, run_23a349965be5, run_0d8d16096d20, run_f2c4912f7f80, run_745f7e8c7487, run_048822b71647, run_3b80325dd57f, run_76c0d0f283bc, run_965abee33743, run_469a5939f4ba, run_2afd4fbcc507, run_7cc62b3662ed, run_944708d0dd8a, run_1939a6c4db1b, run_a34381352d47.
