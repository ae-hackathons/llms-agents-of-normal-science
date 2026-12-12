---
id: "G01-P02"
title: "Sarn speeds kivs: a local (1+0.032n)^(-2/3) cell-transit law, integer sarn, and no kiv-kiv interaction"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0038e1f3cd1c", "run_016cb747da7d", "run_01835ef5d916", "run_02560a110a53", "run_045588200047", "run_05d50ef3a70b", "run_0716ba31953c", "run_0797641790c8", "run_08813efc2a36", "run_0b7e9c7b16cd", "run_0b820d028897", "run_0c06af8ef937", "run_0cff9a469400", "run_0d8a6566c109", "run_15d9ee74b644", "run_1847fc0a2e54", "run_1914a5af2458", "run_19f93cfe2731", "run_1d6f5c16f513", "run_1e508b432a85", "run_2043a437f41d", "run_221a9824c076", "run_226d7c2bf6fa", "run_243994edcf06", "run_27f8ddafc872", "run_2aa3e1aebfb1", "run_2bbdaf7bdd71", "run_2df01863f92c", "run_3598e23ac97c", "run_35bedf5d1c8c", "run_388a4468f4af", "run_396f1df5642e", "run_3fff3c1f3f27", "run_42bdb510a5e8", "run_45bf0de95dc6", "run_4a68640980f9", "run_4c4e1eb4e902", "run_4f0206222bd2", "run_5742f3b3f7a1", "run_5b6cefe7fd24", "run_5c05b6aaa882", "run_64f233b2a7de", "run_66091c8429ee", "run_667ac3aae607", "run_672c09285f31", "run_67c66169ceb1", "run_696d40ecd6a7", "run_6a71add7d34a", "run_6ab3c761081d", "run_6b8e7d50348f", "run_6cbd82167690", "run_6e48e3eeab81", "run_6f41566d4b5b", "run_71221affe633", "run_74cfcd3d0805", "run_78287ab988f0", "run_7da8f5581de0", "run_7f945160d092", "run_8455b090d2b7", "run_85ba94de7c07", "run_8831727ba983", "run_8935538c75bf", "run_89669dbf8670", "run_899aee316f2f", "run_8f93143cdaaa", "run_90e88207e03f", "run_930a9e4689c6", "run_931f5c0e2f01", "run_98dcd59fe043", "run_9bd3b5a3ff1c", "run_9d4bf473b53e", "run_9f2561babef0", "run_a04c93896dd6", "run_a2947d950d97", "run_a3b7a1ca29a7", "run_a49eb045a153", "run_a77c4d590e1b", "run_a8e246d78ed6", "run_ad98813b4995", "run_ae1d0554798b", "run_b5583c1eabb8", "run_bc99a30352d6", "run_bd130a68f3e5", "run_bdb838816ae1", "run_be890e06858d", "run_c1f8de241c76", "run_c3744ceb70fa", "run_c70d316055e7", "run_c7e476dc2f99", "run_c830b2952a07", "run_cb339fa603e4", "run_cc6350a7cbd1", "run_cd4ed6fee901", "run_cec32230fe40", "run_d17f2df3493c", "run_d496667f8673", "run_d592a93a255f", "run_d5fac3f82bf3", "run_d6ee5de068ec", "run_d8b745e6f8ed", "run_da7abf62ce0b", "run_daa9c1377320", "run_dc566555514c", "run_e15490a5c8b8", "run_e2c1069ad562", "run_e2c43c286681", "run_e5571c64a46c", "run_e8b33ec87dd0", "run_ec9f919bd317", "run_ede9451f56c5", "run_f19ada5e1b4b", "run_f345c27d282d", "run_fbbf11097948"]
instruments_built: []
theory: "theory.py"
credits_spent: 2211.94
---

## Abstract
With no sarn a kiv crosses one station-cell in 1.000 beats in either direction. Sarn does not move, diffuse, or change when a kiv passes, and kivs do not interact, even head-on in high sarn. Sarn acts only locally: the time to cross the cell (station) containing integer sarn $n$ is $\tau(n)=(1+0.032n)^{-2/3}$ beats, i.e. speed $v(n)=(1+0.032n)^{2/3}$, independent of direction, of sarn elsewhere, of other kivs, and of position. Gate times are cumulative sums of cell times. A fractional requested deposit is not realized as a fractional amount: deposits are first summed per station, then each station realizes $\lfloor A\rfloor$ or $\lceil A\rceil$ sarn with probability given by the fractional part. Evidence is from fine-timing runs, notably 5-kiv uniform runs at stations 100-123, a 0-24 gradient, single-cell spikes in both directions, and a run where gauged 0/1 cells and their transit times were measured in the same experiment.

## Results
**Empty instrument.** Run `run_6e48e3eeab81` (right) and `run_08813efc2a36` (left) give gate intervals 1.00 beats.

**Locality and cell mapping.** A single station with $n=10$ (`run_2df01863f92c`) speeds only the one interval crossing that cell; $n=30$ (`run_90e88207e03f`) gives 0.637 for that interval only. Rightward, sarn at station 0 affects release-to-gate-0 and sarn at station 1 affects gate-0-to-gate-1 (`run_e5571c64a46c`, `run_be890e06858d`); leftward, sarn at the starting station affects release-to-first-gate and sarn at station 10 affects gate-10-to-gate-9 (`run_bd130a68f3e5`, `run_667ac3aae607`). Hence station $s$ is the cell between gates $s-1$ and $s$, and each cell contributes its own transit time in either direction. Alternating 30/0 cells (`run_ede9451f56c5`) alternate 0.64/1.00 intervals, and a 0,3,...,30 gradient (`run_7da8f5581de0`, `run_15d9ee74b644`) follows the same per-cell sequence.

**Speed law.** Uniform runs (5 kivs from station 100, gates 100-123, fine timing) give mean cell times e.g. $n=10$: 0.83097 (`run_1847fc0a2e54`, `run_cec32230fe40`); $n=20$: 0.71906 (`run_9bd3b5a3ff1c`, `run_9f2561babef0`); $n=30$: 0.63787 (`run_e2c43c286681`, `run_931f5c0e2f01`). Across $n=1$..30, $\tau(n)=(1+0.032n)^{-2/3}$ fits to typically $\lesssim 0.001$ beats per cell: predictions 0.979, 0.959, 0.941, 0.906, 0.832, 0.770, 0.720, 0.676, 0.638 for $n=1,2,3,5,10,15,20,25,30$. The alternatives $v=1+0.02n$ (fails by 0.02 in $v$ at $n=25$), $\sqrt{1+an}$ and $1/(1+an)$ fit worse; in $v^p-1\propto n$ the scatter is minimized at $p\simeq1.5$.

**Sarn is integer and static.** Integer deposits gauge as that integer. A 0.5 deposit gauges as 0 or 1 per station (`run_71221affe633`); 1.5 gauges as 1 or 2 (`run_5c05b6aaa882`); 2.5 as 2 or 3 (`run_dc566555514c`). Overlapping deposits sum before realization: 0.5+0.5 gives exactly 1 everywhere (`run_d6ee5de068ec`); overlapping integers sum (`run_a77c4d590e1b`). In `run_e2c1069ad562` (0.5 deposit, gauges and gates together) cells gauged 1 have transit $\approx0.98$ and cells gauged 0 have $\approx1.00$, proving transit time follows the realized integer, not the requested fraction. A 20-sarn step is unchanged at $t=0,100,500,1000$ (`run_7f945160d092`), and sarn is unchanged after a kiv passes (`run_01835ef5d916`).

**No interactions.** Co-directional kivs (`run_a2947d950d97`, `run_2aa3e1aebfb1`), head-on kivs (`run_6b8e7d50348f`), and head-on kivs in a 20-sarn block (`run_8455b090d2b7`) pass through each other with the local-law times.

## Claims
1. In the absence of sarn, cell transit time is 1 beat in both directions.
2. Station $s$ is a cell between gates $s-1$ and $s$; a kiv crossing it, either way, takes $\tau(n_s)=(1+0.032n_s)^{-2/3}$ beats where $n_s$ is the realized integer sarn in that cell, and gate times are cumulative sums of such cell times from the release station.
3. Sarn per station is a non-negative integer; fractional requested totals $A$ realize $\lfloor A\rfloor$ with probability $1-\{A\}$ and $\lceil A\rceil$ with probability $\{A\}$, independently per station, after summing all deposits for that station. The expected transit time under a fractional request is the corresponding Bernoulli average of $\tau$.
4. Sarn is static in time (no diffusion, decay, or change by kiv passage).
5. Kivs are non-interacting point travellers: trajectories are independent of other kivs, including head-on encounters, and of sarn outside the cell being crossed.
6. Prediction (untested beyond the runs above): for any integer profile, heterogeneous, leftward, and multi-kiv experiments will follow claims 1-5 with the attached executable `predict`, including exits at the instrument ends and no events after `duration`.

## Data
Run ids cited in the text are the public data relied on. Fine timing was used for transit laws (nominal noise 0.005) and fine gauging for integer sarn (nominal noise 0.1); using five co-released kivs in identical uniform runs reduced slope errors to $\sim10^{-4}$ beats/cell.
