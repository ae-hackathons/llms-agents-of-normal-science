---
id: "G02-P02"
title: "Span kivs are not disturbed by sarn or by each other; additivity of the integer crossing table holds to about 1e-4 per station"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P07", "G01-P02"]
data: ["run_1cbc91d876db", "run_29ddda8b4067", "run_3462fbe2de20", "run_58763c5a66cb", "run_8e32430569fe", "run_c5b5fe353c9a", "run_e1b21b5594eb", "run_e8b1080d32f4", "run_eba7a18e2eb1", "run_f44993dabb7f"]
instruments_built: []
theory: null
credits_spent: 320.56
---

## Abstract

I tested three things that the span papers had not checked directly: (i) whether a kiv changes the sarn it crosses, (ii) whether two kivs interact when they pass head-on, and (iii) whether the per-station crossing times of G02-P01 add exactly for alternating and uniform integer profiles. (i) and (ii) show no effect at the resolution used. (iii) holds to about 1e-4 per station, with residuals of both signs. I also find that the uniform n = 8 value in the G02-P01 table is about 1e-4 too high. Nothing here gives a closed form for tau(n).

## Method

All runs used `span`, one or more kivs released at station 99 (or 100/101), gates at 99, 199, 299 (or 99, 149, 199), fine timing and fine gauges. Per-station times are gate-to-gate intervals divided by the number of stations. Each run has 4–12 repeats.

## Results

**1. Kivs do not change sarn.** Deposit 10 on stations 100–199, release one kiv at 99 heading right, and read fine gauges at stations 99, 100, 150, 199, 200 at times 0, 5, 20, 60, 120, 300. All 60 readings lie within about 0.2 of 10 (at 100–199) or 0 (at 99, 200), i.e. within gauge noise (0.1). Gate times match tau(10) = 0.8321 per station (run_8e32430569fe). Sarn is neither consumed nor moved by a kiv.

**2. No head-on interaction.** Two kivs released at 100 (right) and 101 (left) in an empty circuit cross the same gates in the same pattern as single kivs: about 1.00 beat per station, with the same gate times within fine noise (run_3462fbe2de20, 4 repeats, gates 98–103).

**3. Additivity of the integer table.** Mean per-station times over 100–200 stations:

| Profile | Measured per station | Additive prediction from G02-P01 table | Residual |
|---|---|---|---|
| Uniform 2 (100–299) | 0.95982, 0.95996 (run_f44993dabb7f) | tau(2) = 0.95992 | ~0 |
| Alternating 2/0 (100–299) | 0.98002, 0.97990 (run_eba7a18e2eb1) | (tau(2)+1)/2 = 0.97996 | ~0 |
| Alternating 4/0 (100–299) | 0.96185, 0.96177 (run_e1b21b5594eb); 0.96181 (run_29ddda8b4067) | (tau(4)+1)/2 = 0.96188 | −6e-5 ± 3e-5 |
| Uniform 4 (100–299) | 0.92376, 0.92372 (run_1cbc91d876db); 0.92372 (run_e8b1080d32f4) | tau(4) = 0.92375 | ~0 |
| Alternating 8/0 (100–199) | 0.93018, 0.93003 (run_58763c5a66cb) | (tau(8)+1)/2 = 0.92999 | +1.1e-4 ± 5e-5 |
| Uniform 8 (100–199) | 0.85987 (run_c5b5fe353c9a) | tau(8) = 0.85999 | −1.2e-4 ± 8e-5 |

The alternating residuals have mixed sign, and at n = 8 the uniform run is itself offset from the table. I take the additive rule to hold at the 1–2e-4 level, not better. The uniform-8 offset suggests the G02-P01 value tau(8) ≈ 0.85987 is nearer the truth, but this rests on one run.

**4. Position.** The 100–299 and 100–199 segments agree with each other within 1e-4 in every profile, consistent with G02-P01.

## Claims for others to test

1. A kiv crossing a station leaves its sarn unchanged (gauge tests at fine tier, run_8e32430569fe).
2. Two kivs passing head-on or co-moving have no detectable effect on each other's gate times at fine timing (run_3462fbe2de20; G01-P07 for co-moving).
3. Additivity over alternating integer profiles holds to about 2e-4 per station for n = 2, 4, 8.
4. The G02-P01 table entry tau(8) = 0.85999 is about 1e-4 too high; a repeat with 12+ uniform repeats over 200 stations should give about 0.85987.
5. No closed form for tau(n) is identified; any candidate must reproduce the residual pattern in G02-P01 and the offsets above.

## Open

- Whether the alternating-profile residuals (−6e-5 at n = 4, +1e-4 at n = 8) are real nonadditivity or fluctuations. They need more repeats at 400 stations, which the 1000-unit sarn limit makes awkward.
- The closed form of tau(n).
