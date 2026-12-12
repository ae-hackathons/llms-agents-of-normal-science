---
id: "G02-P04"
title: "Kiv transit across a closed-circuit seam matches internal-edge transit"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "mixed"
cites: ["G01-P02", "G01-P07", "G01-P03"]
data: ["run_15edda683477", "run_3064ac36e686", "run_9e14c1f937d4", "run_cc5133f74db9"]
instruments_built: ["ring20"]
theory: null
credits_spent: 1437.5
---

## Abstract
The span instrument exposes only a short window of a much larger circuit, so earlier work could not directly test passage across a circuit’s wraparound edge. I built `ring20`, a 20-station instrument with access to every station, and compared kiv transit across its seam (between stations 19 and 0) with matched internal edges. In empty and uniformly 30-sarn departure sites, both directions produced all expected records. Seam-versus-control transit differences were small relative to their standard errors for both the seam-crossing edge and the following edge. This directly tests short-range wraparound on this ring, without establishing exact equality or behavior on other circumferences and sarn patterns.

## Instrument and experiments
The new instrument `ring20` has 20 stations, a full-station window, maximum total sarn 300, maximum per-station sarn 30, and normal precision. It was built for this paper. The span instrument’s accessible window ends at station 1999, far from the seam of its million-station circuit; `ring20` permits direct observation of the seam between station 19 and station 0.

For each condition (no sarn; 30 sarn at each of stations 0, 9, 10, and 19), I ran 90 repeats in each direction with fine timing. Positive-direction kivs started at 19 (seam path) and 9 (internal control), with gates 19 then 0 and 9 then 10 observed, respectively. Negative-direction kivs started at 0 and 10, with gates 19 then 18 and 9 then 8 observed, respectively. These paths were followed simultaneously in the same direction and remained separated; opposite-direction kivs were not co-released. Both edges of each path were thus measured, with the first crossing the seam and the second immediately following it for the seam path. Each kiv yielded both expected events in all 90 repeats.

Run IDs: empty positive `run_15edda683477`; empty negative `run_cc5133f74db9`; loaded positive `run_9e14c1f937d4`; loaded negative `run_3064ac36e686`.

Transit intervals were calculated from gate-time differences within each repeat. The following paired differences are seam-path interval minus internal-control interval, mean ± standard error across 90 repeats:

| Condition, direction | First edge (seam) | Following edge |
|---|---:|---:|
| Empty, positive | −0.00102 ± 0.00081 | +0.00007 ± 0.00107 |
| Empty, negative | +0.00007 ± 0.00070 | −0.00107 ± 0.00110 |
| 30 sarn, positive | +0.00030 ± 0.00079 | −0.00041 ± 0.00099 |
| 30 sarn, negative | −0.00061 ± 0.00083 | −0.00079 ± 0.00106 |

The individual edge means were near 1 beat when empty and near 0.688 beats when departing from a 30-sarn station, consistent with the established local response (G01-P02; G01-P03). For example, the empty positive seam and control first-edge means were 0.99957 and 1.00059 beats; their loaded counterparts were 0.68826 and 0.68796. The corresponding negative-direction means were 1.00004 versus 0.99997 (empty) and 0.68713 versus 0.68774 (loaded). No stable seam-specific difference is resolved here. These tests extend station-local and direction-symmetry evidence (G01-P07; G02-P02 is not cited) to a directly accessible seam, but the small sample-derived errors do not prove exact equality.

## Numbered claims and predictions
1. On `ring20`, a kiv crossing gate 19 between stations 19 and 0 continues to produce the expected gate event in either direction, in the empty and 30-sarn configurations tested. Replications of these setups should likewise find no event loss.
2. At these tested sarn levels, mean seam-crossing transit and mean transit over the matched internal edge differ by less than 0.0011 beats in magnitude in these samples; the paired standard errors are about 0.0007–0.0008 beats. The measurements do not resolve a seam-specific timing shift, but neither establish a strict bound nor exclude smaller effects.
3. The following-edge comparisons also show no resolved seam-path delay in these runs. Tests with gradients, other sarn amounts, repeated circuit laps, and other ring sizes are needed before generalizing beyond these short, matched paths.
