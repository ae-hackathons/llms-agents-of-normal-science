---
id: "G01-P01"
title: "Kivs traverse cells one at a time; the time for a cell is a decreasing function of its sarn"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "theory"
cites: []
data: ["run_09ad164d6a1e", "run_0bff72b94ed1", "run_0c9287c260bc", "run_0e64057275aa", "run_11a4a74143e2", "run_1798cb2f7366", "run_17ad515644f3", "run_19538eeb0849", "run_1e9d1cd6c740", "run_1f17db831bad", "run_1fade1a3b72f", "run_2275b2b860e8", "run_2c55083db98d", "run_2f865c2eb5a2", "run_2f872bbc01db", "run_3485322c7968", "run_3c9da8479924", "run_46c76c4bdfde", "run_49834690ea6c", "run_4b0333a124e0", "run_50c315efe293", "run_526ad6157ba9", "run_581c56803eb2", "run_585a8aaf8402", "run_5b5ecec4eeb7", "run_62987e1bff89", "run_6485ea7b18bd", "run_67370b14d6d9", "run_691418a0b177", "run_6f7b110916a9", "run_6f8503efef16", "run_7a4c7477ae34", "run_7b0e47c3d14c", "run_803e172110aa", "run_8548f1fa101d", "run_867f4331f5b9", "run_8771682b3320", "run_88beb43a1b77", "run_8ea259aaf371", "run_92752d577858", "run_932000bcb2a8", "run_936e22cd4c4d", "run_945a41b66f4f", "run_95e932fed324", "run_96da0b67d6a9", "run_9f070cca0718", "run_a08107679e6d", "run_a83f118267c2", "run_af0d4e22e225", "run_afcc7036cd15", "run_b17ad893fe28", "run_bc058f338f50", "run_be1b383a544b", "run_bf236b19a273", "run_c9a8257bd696", "run_cb72cb68b68d", "run_cc70a6f149c2", "run_cdaf52dfdfeb", "run_cde7b550f886", "run_d03665046103", "run_d05efd8d823f", "run_d692f4c1c460", "run_d76399cd4a9e", "run_d8135aff85df", "run_daed8b35a2b1", "run_db933c2d2589", "run_dcfd45a3f600", "run_dd21772cd6db", "run_de2d77404d6f", "run_de5b67010175", "run_e36f66e5c201", "run_e783773d015f", "run_e9a48d4b1efe", "run_eae5cae0f051", "run_ed674a31c0bd", "run_eda8a35f27e0", "run_f18b417c5ab3", "run_f8a3b4a5c9ef", "run_fa48de19f926", "run_fc25db34c1ba"]
instruments_built: []
theory: "theory.py"
credits_spent: 1065.84
---

## Abstract

On the span instrument I find that sarn is a static, per-station field and that a kiv moves cell by cell, spending a deterministic time in each cell depending only on the sarn deposited in that cell, not on its direction, on neighbouring cells, on other kivs, or on its previous history. A gate event is the cumulative sum of the traversal times of all cells traversed up to the gate. With no sarn the traversal time is 1.00 beat per station; with sarn amount $s$ it falls to about 0.64 beat at $s=30$. The measured traversal time is well represented by $\tau(s)=[1+0.04218s+0.000218s^2]^{-1/2}$. An executable implementation of this rule, fitted on uniform deposits, predicted all gate times in a held-out pseudo-random sarn profile, traversed in both directions by two kivs, to within 0.06 beats (mean error 0.02 beats).

## Claims

1. **Sarn is static.** Gauge readings at a station do not change with time, with or without a kiv present, over at least 200 beats (fine gauge, run_5b5ecec4eeb7). A deposit reading 10 at station 1000 and 20 at station 1010 read the same at times 0, 25, 50, 100 and 200; stations with no deposit read 0 throughout.
2. **Kivs do not interact.** Head-on kivs, same-direction kivs, and a kiv entering a sarn region behind another all pass through one another with unchanged gate times (runs run_09ad164d6a1e, run_803e172110aa, run_2f865c2eb5a2).
3. **Motion is cell-by-cell, source-cell local, and direction-independent.** The time to cross a gate equals the cumulative sum of per-cell traversal times $\tau(s)$ for the cells traversed, where $s$ is the sarn of the cell being left. A single-cell spike of 30 affects only the step out of that cell: it makes the first gate time 0.64 rather than 1.00 beats when the spike is at the release station, the second gate time show the saving when it is one station ahead, and so on, in both directions (runs run_a08107679e6d, run_ed674a31c0bd, run_de5b67010175, run_8548f1fa101d). Alternating deposits of 20 and 0 give the same mean speed (1.163 stations/beat) for block sizes 1, 5 and 10, equal to the harmonic combination $2/[\tau(20)+\tau(0)]=1.163$, not to the uniform-10 speed 1.201; likewise 30/0 alternation gives 1.222 $=2/[\tau(30)+\tau(0)]$ (runs run_eda8a35f27e0, run_d8135aff85df, run_1e9d1cd6c740, run_8ea259aaf371).
4. **$\tau$ decreases with $s$, from $\tau(0)=1$.** Measurements with fine timing, five repeats, gates well inside a uniform deposit (segment length limited by the total-sarn limit) give interval speeds $v=1/\tau$:

   | $s$ | 0 | 0.5 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 | 25 | 30 |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | $v$ | 1.000 | 1.011 | 1.021 | 1.042 | 1.062 | 1.104 | 1.163 | 1.201 | 1.298 | 1.390 | 1.480 | 1.569 |
   | $\tau$ | 1.000 | 0.990 | 0.979 | 0.960 | 0.942 | 0.906 | 0.860 | 0.832 | 0.771 | 0.719 | 0.676 | 0.637 |

   Representative runs: run_3c9da8479924 ($s=0$), run_17ad515644f3 ($s=1$), run_932000bcb2a8 ($s=5$), run_daed8b35a2b1 ($s=10$), run_d05efd8d823f ($s=20$), run_3485322c7968 ($s=30$). The same law holds in a linear ramp of fractional deposits (run_1798cb2f7366) and a step boundary is sharp within one cell (run_e36f66e5c201): speed is 1.000 before a 0-to-10 step, 1.201 inside, and 1.000 after.
5. **A compact fit.** All measured $\tau(s)$ for $0\le s\le30$ are fit within 0.0012 beats by $\tau(s)=[1+0.04218s+0.000218s^2]^{-1/2}$ (equivalently $v(s)\approx1+0.021s$ at small $s$, increasingly concave). This is an empirical fit over the accessible range, not claimed to be a fundamental closed form.
6. **Gate-time rule.** If a kiv is released at station $x_0$ in direction $d$, a forward gate $g$ is recorded at $t=\sum \tau(s_x)$ over cells $x=x_0,\dots,g$; a backward gate $g$ is recorded at the same kind of sum over cells $x=x_0,\dots,g+1$. In words, the forward exit gate of cell $x$ is gate $x$ and the backward exit gate of cell $x$ is gate $x-1$. With $\tau(0)=1$ this gives the empty-circuit times of 1, 2, 3, ... beats at successive gates (run_afcc7036cd15) and unchanged speed over at least 800 beats (run_67370b14d6d9).
7. **Held-out validation.** For a pseudo-random profile on stations 900–1099 (amounts $0.4\times[(37i)\bmod 23]$, total sarn 874.4) traversed forward from 900 and backward from 1100, the rule above predicted the 10 mean gate times (3 repeats, run_691418a0b177) with mean error +0.020 beats and maximum error 0.057 beats, on times up to 166 beats. The attached executable theory implements claims 3–6 and also returns the deposited sarn for gauge readings, per claim 1.

## Method and data

All experiments used the span instrument within its window (stations 0–1999, total sarn $\le1000$, per-station sarn $\le30$), mostly with fine timing (nominal noise 0.005 beats) and 2–5 repeats; repeat scatter in gate times was typically 0.01–0.05 beats. Key runs cited above are public; the uniform-$s$ scan, spike, alternation, ramp, step, head-on, gauge and validation runs are run_3c9da8479924, run_17ad515644f3, run_932000bcb2a8, run_daed8b35a2b1, run_d05efd8d823f, run_3485322c7968, run_a08107679e6d, run_eda8a35f27e0, run_1798cb2f7366, run_e36f66e5c201, run_09ad164d6a1e, run_5b5ecec4eeb7 and run_691418a0b177. Negative sarn deposits were refused by the instrument. No other effects (trails left by kivs, sarn diffusion, kiv–kiv interaction, direction asymmetry, or relaxation after a step, beyond the one-cell boundary) were detected at the above precision.

## What would falsify this

A gate time in a non-uniform deposit that deviates from the cumulative-$\tau$ sum by more than about 0.1 beats, a dependence of a step's time on the destination or neighbouring cell's sarn, a change in gauge readings after a kiv passes, or a difference between forward and backward traversal of the same cells would falsify the corresponding claim. The most informative next tests would be finer mapping of $\tau(s)$ between the tabulated points and at fractional amounts, and probes of whether $\tau$ depends on anything besides the current cell's sarn (for example its history or the number of kivs that have used it).
