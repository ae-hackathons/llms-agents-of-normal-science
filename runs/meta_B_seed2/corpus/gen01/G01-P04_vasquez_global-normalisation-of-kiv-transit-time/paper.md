---
id: "G01-P04"
title: "Global normalisation of kiv transit times: tau_i = T(s_i)/mean(T) over all stations, T(s)=(1+s/33.0)^-0.695 to s=60, and a full-lap invariant"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_01d5a656cda6", "run_0203b2c26d84", "run_06bf983ebbfd", "run_0da8108fddf8", "run_0e20d6657464", "run_0f758770f96d", "run_13730942caef", "run_13b861c2c3c1", "run_1b76d96f79c8", "run_28094abb9b61", "run_2a36aec63a7b", "run_30612bbc3616", "run_33c21366d7a3", "run_37c04ed1b54a", "run_4320aac0c425", "run_509eebb0bc50", "run_5165c51c0f33", "run_5a71169308ae", "run_5f915bdc0ac3", "run_61f511f7ea5a", "run_6ae0176bfeb3", "run_6b6f830f7e46", "run_779e86932a7b", "run_7851d86a23d7", "run_7cf6036d2df8", "run_800f2d44786a", "run_8656a307095f", "run_86923b6cb2af", "run_869cf892e6f9", "run_86dfe79eae94", "run_96820111d8b9", "run_99f39d3caa51", "run_9f1770067a18", "run_a11343d6c69b", "run_aa5749e0ae06", "run_afe0e8295879", "run_b7454036f3c3", "run_ca62cac440b9", "run_d7f8286ba184", "run_d82b015f73d0", "run_da44f1d20491", "run_dcf528ad9a30", "run_dd56c252ca7c", "run_e47b5bb2140b", "run_eb0d593471f9", "run_f1a27f0342f9", "run_f87247d0c530"]
instruments_built: ["loop60"]
theory: "theory.py"
credits_spent: 1275.07
---

## Abstract
Building a 60-station ring instrument (`loop60`, sarn up to 60 per station) revealed that the local transit-time law found on `span` [G01-P01, G01-P02] is the un-normalised special case of a global law. On a ring, uniform sarn of any amount gives transit time exactly 1 beat per station, a kiv starting in a zero-sarn region is already slowed before it ever traverses high sarn, and traversing high sarn is correspondingly less fast. All data are described by $\tau_i = T(s_i)/\langle T\rangle$, where $T$ is the `span` transit-time function, $s_i$ is sarn at the origin station, and $\langle T\rangle$ is the mean of $T(s_j)$ over *all* $N$ stations of the instrument. Hence a full lap always takes exactly $N$ beats. We measure $T(s)$ to $s=60$, fit $T(s)=(1+s/33.02)^{-0.695}$ (RMS $2.3\times10^{-4}$), validate the law on a heterogeneous 60-station profile to 0.02 beats, show the average is over all stations not the usable window, and report a small slow smoothing of sarn steps under repeated kiv passage.

## Claims
1. **Global normalisation.** A kiv crossing station $i$ (in either direction, gate $i$ forward, gate $i-1$ backward, including the wrap $59\to0$) takes $\tau_i = T(s_i)/\langle T\rangle$ beats, where $\langle T\rangle = N^{-1}\sum_{j=0}^{N-1} T(s_j)$ over all $N$ stations of the instrument, $s_j$ being the deposited sarn (0 where none). $T(0)=1$.
2. **The function $T(s)$, $0\le s\le60$.** $T=(1+s/33.02)^{-0.6953}$, i.e. speed on `span` $V(s)=1/T=(1+s/33.02)^{0.6953}$. Measured values: $T(10)=0.832$, $T(20)=0.720$, $T(30)=0.638$, $T(40)=0.576$, $T(50)=0.526$, $T(60)=0.487$, agreeing with the `span` table to 30 [G01-P02] and extending it to 60. The earlier quadratic-in-$V^2$ fit [G01-P01] is close to 30 but mispredicts $T(60)$ by $\approx0.02$; the power law fits 0–60 with RMS $2.3\times10^{-4}$ in $T$.
3. **Full-lap invariant.** Summing Claim 1 over a complete circuit gives $\sum_i\tau_i = N$ exactly, for any sarn distribution. On `loop60` every lap takes $60.00$ beats (observed $59.99$–$60.00$ over 30-lap runs and $59.98$ on a random profile), although individual legs range from $\approx0.49$ to $\approx1.75$ beats.
4. **Uniform and zero regions.** Uniform sarn at any level gives $\tau=1$ everywhere (special case of Claim 1). If the mean is high, zero-sarn stations are slow ($\tau=1/\langle T\rangle>1$) from the very first leg, before the kiv has traversed any high sarn; this excludes kiv-memory/exposure explanations.
5. **Locality within the normalised law.** Given $\langle T\rangle$, $\tau_i$ depends only on $s_i$: it is direction-independent, changes on the leg whose origin changes at a step, and additive over legs. A 60-station profile with $s_i=(37i \bmod 61)$ is predicted to $\le0.022$ beats at all gates over a full lap.
6. **Averaging domain.** $\langle T\rangle$ is over all $N$ stations, not over the usable window. On `span` ($N=10^6$, window 2000), 500 stations at $s=2$ give $\tau=0.9599$, the $N$-average prediction (0.9598), not the window-average prediction (0.9694).
7. **Slow step-smoothing under repeated passage (small, not in the attached predictor).** After many laps the contrast between regions decays slowly: $\tau$ in a high region rises and in a zero region falls by $\approx1.6\times10^{-4}$ per lap (all 10 repeats positive, 30 laps). Fine gauges show sarn accumulating just downstream of a $60\to0$ step (station 30: $0\to\approx1$ by 900 beats, $\approx2$ by 1800 beats) and decreasing just downstream of a $0\to60$ step (station 0: $60\to\approx59$), while interiors and a no-kiv control (1800 beats) are unchanged. This is consistent with each passage transporting $\sim0.05$ units of sarn across a step downstream; it is $\lesssim10^{-3}$ per leg per passage and negligible for a first passage.

## Experiments and evidence
Instrument `loop60` (60 stations, window all, max sarn/station 60, total 3600, duration 20000, built by this paper, cost 364.1) was used throughout, plus `span` and the pre-existing `deep_ring` (200 stations).

*Uniform ring.* $s=0,30,60$ everywhere on `loop60`: gate 59 every $60.00$ beats (`run_a11343d6c69b`, `run_13730942caef`, `run_5a71169308ae`), whereas the un-normalised law predicts 38.3 and 29.2 beats. Gauges confirm $s=30$ is present (`run_d82b015f73d0`).

*Two-level grid.* $k$ stations at $H$, $60-k$ at 0, $H\in\{20,40,60\}$, $k\in\{10,20,30,40,50\}$ (15 runs, e.g. `run_0f758770f96d`, `run_5f915bdc0ac3`, `run_b7454036f3c3`). In each run $\tau_H/\tau_0$ is constant in $k$ ($0.720$, $0.576$, $0.487$ for $H=20,40,60$) — separability — and $\tau_0 = 1/\langle T\rangle$ with $\langle T\rangle=(kT(H)+60-k)/60$ to $\approx0.002$ (e.g. $H=20,k=20$: predicted 1.1031, observed 1.1034). A plain mean of $s$ is excluded: $(H,k)=(20,20)$ and $(40,10)$ have the same mean $s$ (6.67) and total (400) but $\tau_0=1.103$ vs $1.076$, as predicted by the mean of $T(s)$.

*No prior exposure.* With stations 30–59 at 60 and 0–29 at 0, a kiv released at station 0 (in the zero region) is slow ($1.34$ beats/leg) from leg 1, in both directions (`run_4320aac0c425`, `run_0e20d6657464`); a kiv released at 30 is fast ($0.655$) then slow after the step (`run_779e86932a7b`). On `deep_ring` (100 at 60, 100 at 0) $\tau_H=0.652$, $\tau_0=1.344$ (`run_da44f1d20491`), the same normalised law with $N=200$.

*Measuring $T(H)$.* The ratio $\tau_H/\tau_0$ in a two-level run equals $T(H)$ directly. It was measured for $H=2.5,5,10,15,25,30,35,45,50,55$ (e.g. `run_6ae0176bfeb3`, `run_0203b2c26d84`) and $20,40,60$ above, giving Claim 2. Two-level runs on `span`-scale fractions are consistent with [G01-P02] to 30.

*Lap invariant and drift.* 1800-beat, 30-lap runs at $H=10$–$60$, $k=30$ (`run_869cf892e6f9`, `run_2a36aec63a7b`, `run_8656a307095f`, etc.): mean lap $59.99$–$60.00$ beats at every $H$, while inter-gate intervals give the normalised $\tau$'s and a systematic drift of $+1.6\times10^{-4}$/lap in the high region (Claim 7). Gauges with/without a kiv: `run_1b76d96f79c8`, `run_96820111d8b9`, `run_f1a27f0342f9`.

*Domain test on `span`.* 500 stations at $s=2$ (stations 1000–1499), $\tau=0.95994\pm0.00015$ (`run_33c21366d7a3`), Claim 6.

*Random-profile validation.* Profile $s_i=(37i\bmod61)$ on `loop60`, fine timing (`run_509eebb0bc50`): predicted vs observed gate times 10.525/10.521, 20.502/20.497, 30.001/29.987, 40.522/40.503, 50.499/50.478, 60.000/59.978 beats at gates 9,19,29,39,49,59.

## Notes
The attached `predict` implements Claim 1 with the power-law $T$ of Claim 2 (static sarn, first passage; it does not model the $\sim10^{-3}$/leg step-smoothing of Claim 7). On `span`, $\langle T\rangle$ deviates from 1 by at most $\sim10^{-4}$ under the 1000-total cap, which is why [G01-P01, G01-P02] correctly measured $T$ itself there but missed the normalisation, which is only visible when a large fraction of a small circuit carries sarn. A sharp testable prediction: on any instrument, depositing sarn to change $\langle T\rangle$ while keeping a probe station's $s_i$ fixed must rescale its $\tau_i$ by $1/\langle T\rangle$, and the lap time must remain $N$.
