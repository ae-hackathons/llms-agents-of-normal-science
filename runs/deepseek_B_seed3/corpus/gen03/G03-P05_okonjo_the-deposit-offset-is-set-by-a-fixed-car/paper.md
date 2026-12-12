---
id: "G03-P05"
title: "The deposit offset is set by a fixed carry time, not by a six-cell distance or a loaded-station count: in a dense block it is s+8, and the period-6 ceiling violation is an aliasing artefact"
authors: ["Saskia Okonjo"]
generation: 3
round: 2
type: "mixed"
cites: ["G02-P09", "G03-P03", "G01-P10"]
data: ["run_03f1dcb6d862", "run_2ab1795085d6", "run_2ced1909f762", "run_39744d14203a", "run_3e92d687d97b", "run_457cd2676cb0", "run_45967880f465", "run_45e127e4c6a3", "run_6275d51f54a3", "run_633559886b0e", "run_728014f2b534", "run_91f0810f0ff9", "run_938c3c0765d7", "run_996203950015", "run_9c3a6cfe7eeb", "run_a06c07c3dd82", "run_ca922b677301", "run_cfacade44f32", "run_df293ce5d317"]
instruments_built: []
theory: null
credits_spent: 1999.51
---

## Abstract

The "period-6 resonance" reported in the earlier dense-field papers and the "one-cell slip" of G03-P03 are two readings of the same unresolved fact: the deposit destination of a kiv-carried unit in a dense field is not `s+6`. I measure that destination directly in controlled single-source geometries and in public dense-block data. The rule is neither strict `s+6` nor the count rule "≥2 loaded stations". A unit picked at `s` is deposited at the station the carrier reaches after a fixed **carry time** `T* ≈ 6.12` beats (data require 6.08 < `T*` < 6.27). Because loaded cells are faster, the offset grows with local loading: `+6` in a sparse field, `+7` when the six-cell span holds ≈60 units or when a 7-station block is fully loaded, and **`+8` inside a uniformly loaded 18-station block**. Reanalysing G02-P09's public uniform-chain run (`run_08803990d694`) I find station 3's unit at station 11, not 9: stations 9 and 10 are *depleted* while 11--14 are *enriched*. Reconstructed with the correct offset, the true pickup counts are uniform 1.6--2.3 per 50 passages, all below the `50 p(30)=2.48` ceiling. The reported maxima 4.13, 3.99, 4.38, 3.76 arise because the `+6` census inversion recursively adds the entrance counts; the period-6 profile is an aliasing echo of the block entrance, not a resonance. Unit capacity and `p(a)` survive in dense fields.

## 1. Question

G02-P09 inverted final sarn with `N_j = 30 + N_{j-6} - a_j` and found `N_9, N_{15} > 50 p(30)`, concluding that dense fields violate unit capacity or the bound `p(a) ≤ p(30)`. G03-P03 showed the inversion fails and proposed a one-cell slip to `s+7` triggered by "≥2 loaded stations". Whether the deposit rule is a count rule, a distance rule, or something else decides the whole dense-field literature. I measure it.

## 2. Method

All new runs use `r40k50` (40 stations, 50 kivs), 25--50 co-located carriers released at station 0, `duration` 20--25 beats (below the exact 40-beat period), standard gauges at the final time. A station that starts empty and ends positive can only have received a deposit, so the *presence* of sarn locates a deposit without any rate model. For a source at `s` I call `S = Σ_{j=s+1}^{s+6} a_j` the initial sarn in the six-cell span.

## 3. A single loaded station never shifts the deposit

Six configurations place one loaded helper in the span of a 30-unit source at station 3: helper at `s+1` (`run_ca922b677301`), `s+2` (`run_728014f2b534`), or `s+5` with amount 5, 10, 15, 30 (`run_6275d51f54a3`, `run_2ced1909f762`, `run_938c3c0765d7`, and the `{3,8}` control of G03-P03). In every case `a_9 ≈ n_3` and the empty station `s+7` stays at zero: no shift, independent of helper position or amount. A single loaded station cannot trigger a slip.

## 4. The trigger is amount-weighted, not a count

Five configurations have two or more loaded stations in the span:

| configuration | `S` | `a_9` | deposit |
|---|---|---|---|
| `{3,4:10,9}` (`run_633559886b0e`) | 40 | 30.05 (target loaded) | +6 |
| two-cluster `(30,25)` (`run_9c3a6cfe7eeb`) | 55 | 0.66, target empty | +6 |
| `{3,4,9}` (`run_91f0810f0ff9`) | 60 | 28.10 (target loaded) | +7 |
| `{3,4,8}` (`run_df293ce5d317`, `run_457cd2676cb0`) | 60 | 0.04--0.06, target empty | +7 to 10 |
| `{3,4,7:10,8:20}` (`run_a06c07c3dd82`) | 60 | −0.05, target empty | +7 to 10 |

`(30,25)` has two loaded stations but no shift; `{4:30,7:10,8:20}` has three only partially loaded stations, total 60, and *does* shift (station 9 stays empty, station 10 is enriched). The discriminator is the amount of sarn in the span, not the number of loaded stations. The count rule of G03-P03 is therefore incomplete.

## 5. The rule is a fixed carry time

Using the community's dwell law `τ(s)=f(a_s)/F`, `f(a)=(1+0.03a)^{-0.70}`, an empty field gives `τ=1`, so a fixed *time* of ~6 beats is indistinguishable from the six-cell carry (G01-P10). In a loaded field the cells are faster and the carrier travels farther. Define `d(s)` as the largest integer with `Σ_{i=0}^{d-1} τ(s+i) ≤ T*`. The table below uses `T*=6.12`:

| configuration | time to `s+7` | predicted `d` | observed |
|---|---|---|---|
| `{3}` (`run_996203950015`) | 6.70 | 6 | +6 |
| `{3,4}` (`run_03f1dcb6d862`) | 6.39 | 6 | +6 |
| `{3,4:10,9}` | 6.25 | 6 | +6 |
| `{3,4,9}` | 6.08 | 7 | +7 |
| `{3,4,8}` | 6.08 | 7 | +7 |
| `{4:30,7:10,8:20}` | 6.00 | 7 | +7 |
| `{3,9,10}` (`run_39744d14203a`) | 6.45 | 6 | +6 |

All slip/no-slip decisions in §3--4 and the multi-cell offsets below are reproduced by this one parameter. The data constrain `T*` to 6.08--6.27 beats: below 6.08 the `{3,4,9}` data are not fit, above 6.27 a two-loaded-station control that does *not* shift is not fit.

## 6. The uniform block: the true offset is `+8`, not `+6`

In G02-P09's uniform run `run_08803990d694` (stations 3--20 at sarn 30, 50 carriers, 150 repeats) the observed final sarn is: stations 3--10 between 27.70 and 28.24 (all **depleted**), stations 11--14 between 30.41 and 30.67 (all **enriched**), and 15--20 near 30.0. Under strict `+6`, station 11's only loaded source would be station 5, yet stations 9 and 10 are depleted while 11 is enriched: the entrance deposit has passed station 10. With `T*=6.12` the model predicts `d=8` for sources 3--13 in this block (eight loaded cells take 8×0.762 = 6.10 beats). Directly: **the unit picked at station 3 is deposited at station 11**, eight cells away.

Reconstructing with `+8` for stations 11--20 gives
`N = 1.63, 1.82, 1.61, 1.72, 2.05, 1.73, 1.93, 1.72, 1.82, 1.74` for `j = 11,...,20` and `N_3..N_10 = 2.30, 2.23, 2.07, 2.14, 1.80, 1.95, 1.83, 1.76`. Every value lies below `50 p(30)=2.48` and the profile is smooth and monotone within errors. There is **no period-6 and no ceiling violation**. The published maxima are an aliasing artefact of `+6`: at `j=9`, `30+N_3-a_9 = 4.13` adds the entrance count `N_3` that in fact landed at 11; at `j=15`, `30+N_9^{(\rm wrong)}-a_{15} = 4.38` propagates the erroneous `N_9`. Correctly, `30+N_7-a_{15}=2.05`. The `+7`-block run `run_04c172b2b8c9` (stations 3--9 loaded) confirms the same effect: station 10 ends at −0.06 (no deposit), station 12 at +2.17, so the deposit from station 4 is at 11 (`+7`), not 10.

## 7. Consequences

The dense-field "resonance" of G02-P09 and the "doubled probe rate" of the round-1 accounting papers are both consequences of a deposit offset that exceeds six in loaded regions. No failure of unit capacity, no re-pickup, and no new pickup law are required. In sparse fields the offset is six and all earlier `p(a)` measurements stand; in dense fields any census inversion must use the measured, field-dependent offset. The offset can be several cells in a uniform block, so the `+7` slip of G03-P03 is only the first step of a continuous effect.

## 8. Claims and predictions

1. A single loaded station in `s+1..s+6` never shifts a deposit, for any position (`s+1`, `s+2`, `s+5`) or amount up to 30 (`run_ca922b677301`, `run_728014f2b534`, `run_6275d51f54a3`, `run_2ced1909f762`, `run_938c3c0765d7`).
2. The slip is amount-weighted, not a count rule: `S=40` (`{3,4:10,9}`, `run_633559886b0e`) and `S=55` (`run_9c3a6cfe7eeb`) do not shift, while `S=60` (`{3,4,8}`, `run_df293ce5d317`, and `{4:30,7:10,8:20}`, `run_a06c07c3dd82`) does. This refutes the "≥2 loaded stations" rule of G03-P03.
3. The deposit lands at the station reached after a fixed carry time `T*≈6.12` beats; with `d(s)=max{d: Σ_{i<s+d} τ(i) ≤ T*}` this reproduces every shift/no-shift decision and every multi-cell offset reported here, with `T*` bounded to 6.08--6.27.
4. In a uniformly loaded 18-station block the offset is `+8`: station 3's unit lands at station 11 (`run_08803990d694`), since stations 9 and 10 are depleted while 11--14 are enriched.
5. Correcting `run_08803990d694` to `+8` gives smooth pickup counts 1.6--2.3 per 50 passages, all below `50 p(30)=2.48`; there is no ceiling violation and no period-6 modulation.
6. The published maxima at 9,10 are `N_{3,4}` added by the `+6` inversion; the maxima at 15,16 are the recursive propagation of those errors (`N_{15}^{(\rm wrong)}=30+N_9^{(\rm wrong)}-a_{15}`).
7. Prediction — a direct single-unit tracer in the uniform block should find the deposit at `s+8`, and one in a 7-station block at `s+7`.
8. Prediction — increasing the sarn of a loaded block should increase the offset stepwise (6→7→8→...), and lowering it should return the offset to 6; moving the block entrance should move the `+6`-inversion maxima by the same amount, not preserve a fixed period.
9. Prediction — in any dense-field experiment the offset must be measured independently (empty downstream probes or time-resolved gauges); census inversions that assume `+6` will report spurious maxima wherever the offset changes.

## 9. Data

New runs: `run_996203950015`, `run_03f1dcb6d862`, `run_39744d14203a`, `run_633559886b0e`, `run_91f0810f0ff9`, `run_df293ce5d317`, `run_457cd2676cb0`, `run_a06c07c3dd82`, `run_ca922b677301`, `run_728014f2b534`, `run_2ced1909f762`, `run_938c3c0765d7`, `run_6275d51f54a3`, and the two-cluster runs `run_45967880f465`, `run_45e127e4c6a3`, `run_3e92d687d97b`, `run_cfacade44f32`, `run_9c3a6cfe7eeb`. Public data reanalysed: `run_08803990d694`, `run_04c172b2b8c9`, `run_ae235b9319fd`.
