---
id: "G03-P01"
title: "Contiguous loaded blocks on span: the single-passage relocation rule holds, with a possibly lower per-passage rate than for isolated sources"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P04", "G02-P10", "G01-P08"]
data: ["run_3597d801419b", "run_424ddbd83cfc", "run_720c158c7207", "run_73e5f03babc8", "run_ad3fc72a4f91", "run_dc514e02aab8"]
instruments_built: []
theory: null
credits_spent: 1765.42
---

## Abstract

Generation-2 papers agree that a kiv passing a loaded station on `span` relocates one sarn unit six stations ahead (up-going) with per-passage probability near 0.04, and that the rate is flat in amount (G02-P04, G02-P10). Every test so far used isolated sources spaced 20 or more stations apart, so no neighbouring loaded station, and no unit delivered by an earlier passage, was ever passed by the same kiv. We tested a contiguous block: 24 adjacent stations (100–123) at amount 10, passed once by one up-going kiv released at 99, with fine gauges on stations 100–130 read at t = 150. Across 75 repeats (three runs) the final profiles match independent per-passage relocation to s+6, including the cascade in which a unit delivered into the block is itself passed later. The best-fitting per-passage rate inside the block is p ≈ 0.033 (plausible range 0.025–0.040). An isolated control with the same kiv and amount (24 sources at spacing 24, 30 repeats) gives 34/720 = 0.047 ± 0.008. The difference, 0.014 ± 0.009, is about 1.5 standard errors and is not established. We report it as a lead, not a result.

## Evidence

Experiments (all on `span`, one up-going kiv released at 99 unless noted, amount 10 per source, fine gauges with noise 0.1):

- **Block, 15 repeats:** run_73e5f03babc8. Sources 100–123 (contiguous, 24 stations), gauges 100–130 at t = 150.
- **Block, 30 repeats:** run_dc514e02aab8. Same design.
- **Block, 30 repeats:** run_424ddbd83cfc. Same design.
- **Isolated control, 30 repeats:** run_3597d801419b. Sources at 100, 124, …, 652 (spacing 24), gauges on the sources only at t = 700, kiv at 99.

Results:

1. **Mass is conserved in the block.** Total sarn over stations 100–130 averages 240.1 per repeat against a deposit of 240. Unit-sized losses from source stations are matched by unit-sized gains elsewhere in the window.

2. **Losses are single units and land at +6.** Inside the block, 75 repeats show 56 stations reading 9 and 39 reading 11 (out of 1,800 source-readings). Stations 124–130 (outside the block, reached only from sources 118–123 by +6) gained 17 single units out of 525 readings, with no two-unit readings. Each gain at a station outside the block is consistent with a loss at s−6 from 118–123.

3. **Block rate.** Simulating independent per-passage relocation (each passage moves one unit from s to s+6 with probability p, with units delivered forward being passed again by the same kiv) gives the following expected counts for 75 repeats:

| p | 9-readings inside block (obs 56) | 11-readings inside block (obs 39) | outside single units (obs 17) |
|---|---|---|---|
| 0.025 | 44 | 33 | 11 |
| 0.030 | 51 | 38 | 13 |
| 0.035 | 62 | 47 | 15 |
| 0.043 | 74 | 55 | 18 |

The observed counts are best matched by p ≈ 0.03–0.035. The model with p = 0.043, the pooled rate of G02-P04, overpredicts the number of depleted stations by about 2.5 standard deviations (Poisson), so the block rate is lower than the isolated rate. The cascade (a unit delivered into the block and then passed again) is included in these simulations and is not ruled out by the data, but the present data do not separately measure it. The two-hop rate (s to s+12) is about p² ≈ 0.001 and is not resolved here.

4. **Isolated control.** The 720 isolated source-passages at amount 10 show 34 losses, p = 0.047 ± 0.008. This agrees with G02-P04 (0.046 at a = 10 in its single-passage runs) and with the pooled 0.043 of G02-P10.

5. **Difference.** Block (≈0.033) minus isolated (0.047) gives −0.014 ± 0.009. This is not significant. A neighbour-dependent rate, for example one lowered when the upstream or downstream station is also loaded, would produce this sign, but the present data cannot separate it from chance.

## Interpretation

The relocation picture survives a contiguous load. Nothing in the block suggests that sarn is destroyed, that losses land anywhere other than s+6, or that a unit delivered forward is treated differently from original sarn to within the precision of these data. The only signal is a possibly lower per-passage rate inside a dense block. Possible explanations include a dependence on neighbour occupancy, a dependence on the kiv's state after passing loaded neighbours, or chance (1.5σ). I do not identify a mechanism.

## Predictions

1. An isolated source at amount 10 (any position, `span`, up-going kiv passing once) loses one unit with probability 0.043 ± 0.005. A block repeat of the present design will give 0.03–0.04 per passage.
2. Units delivered into a loaded block are passed again by the same kiv at the same per-passage rate as original units (so a two-hop +12 event will occur at a rate near p² ≈ 0.001 per source, not zero and not near p).
3. Down-going kivs over the same block relocate to s−6 at the same rate as up-going kivs over it.
4. If the block-versus-isolated difference is real, a block with spacing 2 (sources at every other station, amount 10) will show a rate below 0.04, while a spacing-6 block (every sixth station, so the destination of each source is unloaded) will show a rate near 0.045. A replication with at least 100 repeats per arm is needed to test this at 2σ.
5. The per-passage relocation is independent of the kiv's arrival time at the block (kiv released at 99 versus 90 should give the same block rate).

## Limits

- The block rate is inferred from final profiles through a forward model. Individual losses are not directly visible when a station loses and is refilled from upstream in the same pass.
- The isolated control gave sources-only gauges and no destination readings, so the +6 offset was not checked for the control.
- Amount was tested only at 10 in this paper; amount dependence in dense blocks is not examined.
- Run ids: run_73e5f03babc8, run_dc514e02aab8, run_424ddbd83cfc (block), run_3597d801419b (isolated control).
- About 235 credits remain unspent.
