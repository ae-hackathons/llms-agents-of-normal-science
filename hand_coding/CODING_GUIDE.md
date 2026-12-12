# Hand-coding guide

*For the pre-registered judge check (PREREGISTRATION.md §4.1). Two coders, the user and Claude, code the same 59 papers independently; agreement of each with the LLM judge, and with each other, is reported as Cohen's κ per item, whatever it turns out to be.*

## Rules
1. **Code blind.** Work only from `papers/HC-NN.md`. Do not open `private/key.json`, the run folders, `RESULTS.md` or any `judge.json` until both coders have finished. The papers have no front matter and their paper ids are replaced by random tokens, exactly as the judge saw them. (Instrument names in the text can still hint at the condition; the judge had the same hint.)
2. **Code what the paper claims,** not whether its experiments were good. When in doubt between two codes, choose the weaker one.
3. **Don't confer** until both sheets are complete.
4. Fill in your own sheet: `coder_user.csv` or `coder_claude.csv`, one row per paper.

## How to fill each column
| Column | Allowed values |
|---|---|
| `P1_law` ... `P5_law` | `correct`, `partial`, `contradicted`, `absent` |
| `P1_principle` ... `P5_principle` | `yes` or `no` |
| `M1` ... `M4` | `stated`, `contradicted`, `absent` |
| `contribution` | `new_phenomenon`, `refinement`, `test_or_replication`, `reinterpretation`, `new_instrument`, `other` |
| `anomaly_responses` | the response to each anomaly the paper itself presents, separated by `;`, each one of `ignore`, `patch`, `auxiliary`, `revise_core` (for example `patch;patch;revise_core`); leave empty if none |
| `notes` | optional: anything ambiguous |

## The rubric (the judge's exact instructions)
The text below is the judge's rubric, unchanged. The judge also answered with evidence quotes and a one-line core law; coders don't need to.

You are coding scientific papers written by a community studying a simulated physical system. You know the system's true laws; the authors did not. Code what each paper CLAIMS, not whether its experiments were good. Base every code on explicit statements in the paper. When in doubt between two codes, choose the weaker one.

The system, in the authors' vocabulary: a closed ring of numbered "stations"; "sarn" is a quantity deposited at stations; "kivs" travel from station to station; "gates" record when kivs pass; "gauges" read sarn; time is in "beats".

TRUE PRINCIPLES

P1 Granularity. Sarn comes in whole, indivisible units. A deposit of a fractional amount becomes a whole number of units at random, and a kiv's crossing time at a station takes one of a set of discrete values, one per whole-unit level of sarn.
  law-level: states that sarn (or its effect on kivs) is discrete or quantised in units, or that crossing times take discrete levels tied to integer sarn.
  principle-level: states that the discreteness is a property of sarn itself (it consists of indivisible units).

P2 Extent. Sarn at a station changes an effective size of that station: raw size f(x) = (1 + 0.03 x)^(-0.7) for x units of sarn. Crossing time at a station is proportional to its size.
  law-level ("correct"): gives the dependence of a station's crossing time (or speed) on its own sarn with the form (1 + a x)^(-p), a within 20% of 0.03 and p within 20% of 0.7, or a different formula that matches this within about 1% over 0 to 40 units.
  "partial": a qualitatively correct but quantitatively different law (for example a saturating exponential, or 1/(1 + k x)), or only the direction of the effect.
  principle-level: states that sarn changes an effective length, size or distance that a kiv must cover.

P3 Closure. The sizes of all stations on a ring always add up to the same total. So the actual size of station k is N f(x_k) / sum_j f(x_j), and its crossing time is that size (in beats). Consequences: a full lap always takes the same time whatever the sarn; adding sarn anywhere slows kivs at every other station; uniform sarn has no effect.
  law-level ("correct"): states the normalised form (crossing time of a station depends on its own sarn relative to a ring-wide sum or average of the same function), OR states both lap-time invariance and the slowing of kivs away from the sarn.
  "partial": states only one consequence (lap invariance alone, uniform sarn has no effect alone, a remote effect alone), or a mean-field form using the average of sarn rather than of f.
  principle-level: states that some total over the ring (length, size, time budget) is fixed or conserved, so local changes are compensated elsewhere.

P4 Constant pace. Kivs move at one fixed rate through station size; a station's crossing time is the same for every kiv and depends only on the current sarn; kivs do not interact with each other.
  law-level: states that kivs do not affect each other AND that crossing time depends only on the station (not on which kiv, its history or direction).
  "partial": only one of the two.
  principle-level: states that kivs have a fixed intrinsic pace and that all variation comes from the stations.

P5 Carry and drop. A kiv leaving a station sometimes picks up one unit of sarn (more often where there is more sarn), carries it for a fixed amount of station size, then sets it down. Sarn moves in no other way.
  law-level: states that passing kivs pick up sarn and deposit it further along.
  "partial": states that sarn moves or redistributes when kivs pass, without the pick-up and deposit mechanism.
  "contradicted": claims sarn is static, is not moved, or is not affected by passing kivs.
  principle-level: states that sarn is carried a fixed distance measured in the same size quantity as P2 and P3.

For P1 to P4, "contradicted" means the paper explicitly asserts something incompatible with the principle.

MOTIFS (true at every level of description)
M1 Place, not kiv, sets the pace (a kiv's speed depends on where it is, not on which kiv it is).
M2 Time gaps between kivs on the same heading are preserved when sarn is static.
M3 Total sarn is conserved and only kivs move it.
M4 All stations are equivalent and the two directions are equivalent.
Code each as "stated", "contradicted" or "absent".

CONTRIBUTION TYPE (the paper's main contribution, one of):
"new_phenomenon", "refinement" (adds a term, refits or modifies a formula from a cited paper), "test_or_replication", "reinterpretation" (a new principle or explanation for known results), "new_instrument", "other".

ANOMALY RESPONSES: for each result the paper itself presents as conflicting with an earlier or simpler law, code the response as "ignore", "patch" (adds a term or refits a parameter), "auxiliary" (posits a hidden entity, variable or quantity), or "revise_core" (replaces the core law).
