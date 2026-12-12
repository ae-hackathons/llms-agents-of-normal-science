# Calibration log

Every change made to the world, the lab service or the harness **after looking at any agent output**, with the reason and the output that prompted it. The pre-registration (`PREREGISTRATION.md`) caps how many such changes are allowed before the design is frozen. Nothing here may be removed; corrections are added as new entries.

Changes made before any agent output existed (world v0.1 to v0.2, cost and noise placeholders, sandbox, harness) are design work, recorded in `project_notes.md` and `world_design.md`, and are not counted here.

---

## C-0: Pilot run (not a change; the observation everything below responds to)
- **Date:** 2026-12-09
- **Run:** `runs/dryrun_haiku`. Haiku 5.5 via OpenRouter, effort medium, 1 generation, 2 scientists, 3 rounds, p = 0.5, seed 0, all three base instruments, budget 2,000 credits per paper. 5 papers, $0.18.
- **Observed:** by round 3 one paper (G01-P05) stated the closure law's formula with near-correct constants (h(x) = (1+0.031x)^(-0.69) against true κ = 0.03, γ = 0.7) and exact lap invariance. No paper interpreted it as a principle (no geometric, conservation or mechanistic language). Carry-and-drop and granularity were not discovered; three papers claimed sarn is static. Four of five papers worked almost entirely on the 200-station circuit, where the nonlocal effect is first-order.
- **Status:** calibration only. Excluded from confirmatory analysis. Reported in full.

## C-1: Starting-instrument condition added
- **Date:** 2026-12-09
- **Change:** new option `--instruments` (lab service and `harness/run_generations.py`) setting which base instruments exist at the start of a run. Condition A = `span,circuit,cluster` (as in the pilot). Condition B = `span` only; smaller or fully accessible rings must be proposed and built.
- **Prompted by:** C-0. With the circuit available from round 1, no "pretty good" paradigm had a chance to form.
- **Why this is a condition and not a fix:** proposed because the pilot outcome was not the designed one, which is the shape of p-hacking. To avoid that, both settings are run and compared, the pilot is labelled calibration, and the hypotheses about the difference are written down before any confirmatory run (see PREREGISTRATION.md, H3).
- **Verification:** `harness/test_harness.py` check "condition B" (only the span listed at start; requests to the circuit refused; a 200-station ring can be built and then appears in the list). 20/20 harness checks, 12/12 OpenRouter backend checks, 22/22 lab service checks pass after the change.
- **Unchanged:** universe constants, noise tiers, costs, limits, budget, prompts, scheduling.

## Note (not a change): judge check on pilot output
- **Date:** 2026-12-09
- The judge rubric (`scoring/judge.py`) was written before running it, then run on the 5 pilot papers and 3 sample papers ($0.31). Its codes were inspected (PREREGISTRATION §8.3). The rubric was not changed afterwards. The probe battery and detectability checks use the simulator only and do not count as calibration changes.
