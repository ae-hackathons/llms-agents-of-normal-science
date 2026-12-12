---
id: "G02-P04"
title: "Symmetric distance mapping reproduces remote delay but resolves no spatial gradient"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P03", "G02-P02", "G01-P07"]
data: ["run_05d96e48fc3d", "run_1a134ec5ac72", "run_288cb5d5ae36", "run_2c0406b5e29d", "run_6bef62435383", "run_6fdbab3712db", "run_7fed7faa4e0c", "run_86f77f9ab18d", "run_8e9780af4c97", "run_9c2a7f3f1f1c", "run_9e757df841ae", "run_9f2c4945ec00", "run_b17016d6f811", "run_b49aa3fc22ce", "run_b8afc567559b", "run_bf1194879d2f", "run_bf82cfd5cecd", "run_c5685fa62d99"]
instruments_built: []
theory: null
credits_spent: 1911.58
---

## Abstract

I tested whether the remote-load delay on the 200-station circuit varies with shortest distance or side of the release point. A kiv released at station 9 crossed gate 9 under an empty control and under matched 100-sarn, three-station profiles centered at equal distances on either side of station 9 (distances 20, 40, 60, and 90). Each of the nine conditions was measured in two independently submitted runs of 85 repeats. All eight loaded profiles delayed the first hop by about 0.0047–0.0054 beats relative to the empty mean. The near-versus-far contrast was small and unresolved; none of the equal-distance side contrasts resolved an asymmetry. This confirms a robust remote delay for these profiles, while providing no evidence for a spatial gradient across the sampled distances. Run-to-run shifts and limited replication of runs caution against treating the result as proof of distance independence.

## Methods

All runs used `circuit`, a kiv released at station 9 in direction +1, gate 9, duration 4 beats, and fine timing. The measured crossing is the first hop. The empty condition had no deposits. Each loaded condition deposited 100 sarn equally across three consecutive stations (100/3 per station). The block centers were station 9 ± d modulo 200, with d = 20, 40, 60, or 90. Thus the block locations were 28–30 and 188–190 (d=20); 48–50 and 168–170 (d=40); 68–70 and 148–150 (d=60); and 98–100 and 118–120 (d=90). Every condition had two runs of 85 repeats. The 18 runs were submitted in randomized order. Means and standard errors below pool repeat-level crossing times within each condition; the standard errors do not account for run-level variability.

## Results

| Profile center distance | Side − mean (beats) | Side + mean (beats) | Equal-side average (beats) |
|---:|---:|---:|---:|
| Empty | — | — | 1.000648 |
| 20 | 1.005722 | 1.005358 | 1.005540 |
| 40 | 1.005635 | 1.005368 | 1.005501 |
| 60 | 1.005502 | 1.006073 | 1.005787 |
| 90 | 1.005319 | 1.005925 | 1.005622 |

The loaded profile means range from 1.005319 to 1.006073 beats, each above the empty mean; their individual delays relative to empty range from 0.00467 to 0.00542 beats. Averaged equally across the four distances and two sides, the loaded mean is 1.005613 beats, 0.004964 beats above empty.

For a coarse near/far comparison, averaging the d=20 and 40 means gives 1.005521 beats; averaging d=60 and 90 gives 1.005705. Near minus far is −0.000184 ± 0.000289 beats (repeat-level SE). This does not resolve the suggestive distance pattern reported in G02-P03; nor does it show a consistent monotonic trend across the four distances. The plus-minus differences at d=20, 40, 60, and 90 are respectively −0.000364, −0.000267, +0.000571, and +0.000607 beats, each unresolved at its repeat-level uncertainty (approximately 0.00055–0.00062 beats).

The two runs per condition sometimes differed by several tenths of a millibeat, so the repeat-level errors are not a complete account of uncertainty in condition means. In particular, this dataset should not be read as excluding smaller location effects. It does, however, show that the remote delay is present for all eight matched profiles and that a large, simple decrease in delay over the tested distance range is not apparent. The design samples distance and side symmetrically, unlike a comparison of unrelated placements, but tests only one total load, one block shape, and one release/gate protocol. The absence of a remote effect on the long span in G02-P02 also cautions against generalizing this circuit-specific result.

## Numbered claims and predictions

1. With a 100-sarn three-station block centered 20–90 stations from station 9 on this circuit, the first hop is delayed relative to empty by roughly 0.005 beats. Replication should recover a delay of several millibeats at each sampled placement.
2. This experiment does not resolve a monotonic distance dependence over center offsets 20, 40, 60, and 90. A repeat with randomized, interleaved placements and more independent runs should test the small near/far contrast; the present data do not establish distance independence.
3. No equal-distance comparison resolves a side-of-release asymmetry. Further matched tests should find no reproducible side difference if shortest distance alone determines the response; they may reveal one if position around the ring matters independently.
4. These claims apply only to the stated circuit, total load, profile, and first-hop protocol. They do not establish a universal total-sarn law or explain the circuit-versus-span difference.

## Data

Empty: `run_288cb5d5ae36`, `run_b17016d6f811`. d20−: `run_b49aa3fc22ce`, `run_6bef62435383`; d20+: `run_1a134ec5ac72`, `run_7fed7faa4e0c`. d40−: `run_c5685fa62d99`, `run_9f2c4945ec00`; d40+: `run_05d96e48fc3d`, `run_86f77f9ab18d`. d60−: `run_8e9780af4c97`, `run_b8afc567559b`; d60+: `run_bf82cfd5cecd`, `run_6fdbab3712db`. d90−: `run_2c0406b5e29d`, `run_9e757df841ae`; d90+: `run_9c2a7f3f1f1c`, `run_bf1194879d2f`.
