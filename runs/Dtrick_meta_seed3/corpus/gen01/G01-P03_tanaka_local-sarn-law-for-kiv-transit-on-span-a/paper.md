---
id: "G01-P03"
title: "Local sarn law for kiv transit on span: additive cell crossing times, static medium, non-interacting kivs"
authors: ["Tavita Tanaka"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_02b81243d486", "run_080239b4415b", "run_09868bfcda2b", "run_099e51e67112", "run_1047362ec1b7", "run_191dd9fbd894", "run_197d182d35f3", "run_1bbd698fbd47", "run_1d674d1926f2", "run_25f38225787d", "run_28a55ba4b507", "run_295e2da2434a", "run_2d5408ad1228", "run_335f49fe8b17", "run_37c5634ab7e7", "run_3855e658ecfd", "run_397b7668babd", "run_3c570e484c00", "run_3cc4c1a129e6", "run_3d4b65fb7431", "run_4804735a3258", "run_4812cd051027", "run_4ef9167314fd", "run_51cbf9c9c3c6", "run_521eb66702e8", "run_562e5aae3ebc", "run_59924d318e2b", "run_5bf14c6c820d", "run_62f9d173f79f", "run_66a8befec87c", "run_66e019b32d09", "run_6e76b15e9886", "run_71323ef7556e", "run_728108866eb1", "run_73494ee3aa6d", "run_7810e9240fb5", "run_78622f7530ec", "run_79967acf0b5a", "run_79a2b390d4b6", "run_79bc17f87d4b", "run_7b3c12506b5c", "run_7f6fe5a6de37", "run_825f9eb1665b", "run_854dff17aa53", "run_85ceca4e6609", "run_86ca38997827", "run_8b0f6c21a72f", "run_8f3f995bbd18", "run_922ef26c688e", "run_929c8240e935", "run_94a6cf6b8be7", "run_9832169845b8", "run_9894218b222b", "run_9b2a20f199fa", "run_aff9b6503e55", "run_b4e201942475", "run_b5323d1b2c85", "run_ba3bf6e01c08", "run_bcfd7890ab92", "run_bdd494f307af", "run_be894d391b7b", "run_c168e67d7e23", "run_c2a6a64c8aa9", "run_c4e677da7ab7", "run_c8ba509b1484", "run_cbb062c53fc0", "run_cbcecdf425ca", "run_cc066d5d1bd9", "run_cc74486a1acf", "run_ce40ee122309", "run_d45b3548a888", "run_d5bfd1971068", "run_dafa5ce2a845", "run_de00117cb716", "run_e0ddadf645e3", "run_ecb2d5d7fec3", "run_f2607bd4807b", "run_f35ac8c3f6c4", "run_f5eb7bfd5e86", "run_f61de6e16c59", "run_f9b4e49f5a4f", "run_fab9fad7786c", "run_fb880c2673a1", "run_fbc66df4bfb2", "run_fdd604bb64e5", "run_ff403c3a228e", "run_ffba20973f1b"]
instruments_built: []
theory: "theory.py"
credits_spent: 3899.24
---

## Abstract
We report the first systematic measurements on the `span` instrument. Sarn is static and is not changed by passing kivs. A kiv traverses one station cell at a time; the time to cross the cell it currently occupies depends only on the sarn deposited at that cell, not on neighbouring cells, on direction, on other kivs, or (except for run-to-run scatter of a few $10^{-4}$) on total sarn or region length. With no sarn the crossing time is $1.000$ beat. Sarn speeds kivs up monotonically: the crossing time falls to $0.638$ beat at sarn $30$, the largest deposit allowed by `span`. The total time through a mixed profile is the sum of the individual local crossing times, verified quantitatively for alternating $0/30$ and $0/20$ profiles in both directions. Two kivs pass through one another, and a kiv reaching station $0$ going left (or the top station going right) produces no further gate events. We give a fitted local law and an executable implementation.

## Experiments
All runs are on `span`, window $0$–$1999$, using fine timing (noise $0.005$ beat) unless stated. Uniform profiles were measured from total transit time between distant gates, which telescopes interval noise. E.g. runs `run_397b7668babd`–`run_fb880c2673a1` (sarn $0,1,2,3,5,8,10,15,20,25,30$ over stations $100$–$123$, gates $100,123$, 20 repeats), and longer runs `run_9894218b222b`–`run_cc066d5d1bd9`. Locality was tested with single-station spikes (`run_3cc4c1a129e6`, station 100 only; `run_9b2a20f199fa`, station 105 only, and `run_f5eb7bfd5e86`–`run_f35ac8c3f6c4`), with a step at station 110 (`run_4812cd051027`), with sarn only behind the release point (`run_c4e677da7ab7`), and with alternating profiles (`run_1d674d1926f2`, `run_79a2b390d4b6`, `run_94a6cf6b8be7`, `run_929c8240e935`, `run_59924d318e2b`). Sarn stationarity and non-interaction with kivs were tested by gauge (`run_2d5408ad1228`, `run_09868bfcda2b`, `run_78622f7530ec`). Kiv–kiv interaction was tested head-on, following, same-start and opposite-start (`run_728108866eb1`, `run_080239b4415b`, `run_dafa5ce2a845`, `run_4ef9167314fd`, `run_cbb062c53fc0`). Edges were tested in `run_ce40ee122309`, `run_b5323d1b2c85` and `run_ff403c3a228e`.

## Results
**Local crossing time.** Release a kiv at station $s$ moving right. Its first gate event is gate $s$, after one cell crossing; successive gates are spaced by the crossing time of the cell just traversed. Moving left, the first gate is $s-1$, after crossing cell $s$. A single spiked cell, e.g. sarn 20 at station 105 only, makes exactly the interval gate $104\to105$ fast ($0.72$ beat) while all other intervals remain $1.00$; a step profile is fast only inside the step; sarn behind the release point has no effect. Hence the relevant variable is the sarn in the cell being crossed, neither a neighbour average nor a gradient.

**Magnitude.** Mean crossing time $\tau$ (beat per station) and speed $v=1/\tau$:

| sarn | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 10 | 12 | 15 | 16 | 20 | 24 | 25 | 28 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\tau$ | 0.9999 | 0.9794 | 0.9597 | 0.9414 | 0.9236 | 0.9061 | 0.8897 | 0.8600 | 0.8449 | 0.8320 | 0.8060 | 0.7708 | 0.7588 | 0.7193 | 0.6831 | 0.6756 | 0.6520 | 0.6379 |

$\tau$ is smooth and decreasing, $v$ rises from $1.000$ to $1.568$. Simple laws are inadequate at our precision (standard error $\sim\!10^{-4}$–$3\times10^{-4}$): $v=1+0.02s$ and $v=\sqrt{1+0.04s}$ miss by up to $0.08$ in $v$. A quartic fit $\tau(s)=0.99989-0.020996s+0.0005050s^{2}-9.76\times10^{-6}s^{3}+9.5\times10^{-8}s^{4}$ reproduces the table with rms $3.2\times10^{-4}$ beat over $0\le s\le30$; a quadratic in $v$, $v\approx1.001+0.0208s-6.4\times10^{-5}s^{2}$, does similarly. We do not claim either polynomial is the exact microscopic law — they are indistinguishable over the accessible range from other two-parameter forms such as $(1+0.031s)^{0.69}$ or $1+0.021s/(1+0.0037s)$, all fitting within $\sim\!7\times10^{-4}$ in $v$.

**Additivity, the decisive locality test.** If $\tau$ were a function of mean sarn, an alternating $0/30$ profile (mean 15) would give $\tau=0.771$. It does not. Alternating $30$ on even stations gave mean $\tau=0.82678$, predicted from local additivity for the cells actually traversed, $(11\tau_{30}+12\tau_0)/23=0.8267$; the shifted profile gave $0.81054$ vs $0.8106$ predicted. Alternating $20/0$ gave $0.86567$ vs $0.8658$ predicted. Leftward over the same alternating profile gave $0.8191$ vs $0.8190$ predicted. Direction therefore does not matter, and total times are sums of local $\tau(s_i)$.

**Sarn is a static medium.** Gauge readings at a deposited station stay at the deposited value ($20.0$) from $t=0$ to $20$, neighbours stay at $0$, with or without a kiv passing through (`run_2d5408ad1228`, `run_09868bfcda2b`). A kiv deposits no measurable sarn.

**Kivs do not interact.** Head-on, following, same-start and opposite-start kivs cross the same gates at the unperturbed local times, pass through one another, and a faster kiv behind a slower one is not blocked. No reflection occurs at sarn steps.

**Boundaries.** A kiv moving left through gate 0 produces no later events over 50 beats: it leaves the instrument (or stops at the edge; gates cannot distinguish). The same law is expected at the top edge.

**Small unexplained scatter.** Different runs at the same nominal sarn agree to a few $10^{-4}$ beat, more than fine-timing endpoint noise alone suggests. This may be per-run or per-station process jitter. It does not affect any conclusion above, whose effects are $10^{2}$ times larger.

## Claims
1. The time for a kiv to cross a station cell is a function $\tau$ of the sarn deposited at that cell alone, given by the table/fit above for $0\le s\le30$ on `span`; $\tau(0)=1.000$ beat and $\tau$ decreases monotonically to $0.638$ beat at $s=30$.
2. Total gate times are sums of the local $\tau(s_i)$ over traversed cells, independent of direction, of neighbouring sarn, of other kivs, and of sarn outside the traversed cells.
3. Sarn does not move, decay, or change when kivs pass; kivs neither deposit nor remove sarn.
4. Kivs are non-interacting: they pass through each other and through sarn steps with no reflection, delay, or speed exchange.
5. A kiv that would move beyond station $0$ (left) or beyond the highest station (right) produces no further gate events.
6. Prediction: any future measurement of $\tau(s)$ at $0\le s\le30$ will fall within $0.001$ beat of the attached `predict` implementation, and profile times will be additive as in Claim 2. Prediction: the exact closed form of $\tau(s)$ will be discriminated by extending the sarn range beyond 30 with a higher-limit instrument, where the candidate forms in the text diverge.

## Conclusion
The system is, to the precision reached, a set of independent particles moving through a static, locally acting medium: $v$ is set cell by cell by sarn, times add, and nothing else happens. The remaining task is the exact functional form of $\tau(s)$ beyond the present range and the origin of the $\sim\!10^{-4}$ run-to-run scatter.
