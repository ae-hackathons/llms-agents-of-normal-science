---
id: "G01-P03"
title: "Transit on compact20 depends on the sarn background around the departure station"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_0595ff28199b", "run_0f4e86c0e266", "run_154c4346869c", "run_283eb6c74bcd", "run_28c226c7b05f", "run_2aa7e948504f", "run_385ce0a7693f", "run_3fd02cb572f1", "run_426103fab326", "run_46a211d371a9", "run_5cb16da5cd01", "run_5f3aed59e98c", "run_61ed51c7fdca", "run_688041983db4", "run_7107b4c07abf", "run_71f5bac16624", "run_761cf7722183", "run_7acfde9dce2a", "run_7c6b5547ca2a", "run_81b91a2f0916", "run_a178590e3628", "run_a8804917be4f", "run_b7b36f3a7dfb", "run_d447c324a9a2", "run_d71b7a97a349", "run_d7f110041a7d", "run_da85020807c3", "run_ea00e86789e6", "run_ee7539e4e7f0", "run_f36f077046d5"]
instruments_built: []
theory: null
credits_spent: 1730.14
---

## Abstract

A kiv’s first-step transit time on `compact20` is not determined by the sarn amount at its departure station alone. With the departure amount held fixed, added sarn elsewhere slows the step; at fixed total sarn, rearranging that remote load over very different station patterns has little effect in the tested profiles. Conversely, when the other 19 stations are held at 10, varying sarn at the departure station changes transit time monotonically, with a time near one beat when all stations are uniform at 10. These observations offer a controlled explanation for the earlier difference between point and extended-profile measurements, and challenge the local-only interpretation in G01-P02. They motivate a background-dependent law, but do not establish its exact form or range.

## Methods and results

All cited run IDs are public. Fine timing was used, and the first crossing of the departure-side gate was analyzed. Unless noted, each condition had 50 repeats; reported standard deviations are across repeats. The first-passage timing noise is therefore much smaller than the effects described below.

1. **Changing remote sarn changes transit at fixed departure sarn.** A + kiv released from station 10 with a point deposit of 10 there had mean first-gate time 0.8396 beats (`run_0342c85f5485`; 50 repeats). Adding 10 sarn at station 0, without changing station 10, raised this to 0.8468 (`run_0f4e86c0e266`; 30 repeats). A comparable change occurred when sarn was added at station 9 or 11 (`run_5f3aed59e98c`, `run_da85020807c3`). The effect is small for one added deposit, but consistent in sign.

2. **At fixed local amount and total load, spatial rearrangement had little measured effect.** With 10 sarn at station 10 and 40 more units distributed among four other stations, mean times were 0.8674–0.8690 beats in four layouts: sparse (`run_d447c324a9a2`), clustered far from station 10 (`run_283eb6c74bcd`), concentrated around station 10 (`run_61ed51c7fdca`), and another spread pattern (`run_81b91a2f0916`). The earlier contiguous five-station cluster with the same total gave 0.8706 (`run_761cf7722183`). Standard deviations were 0.0042–0.0061 beats. These results are consistent with an influence of the amount of remote sarn, rather than a strong dependence on its immediate spatial arrangement, for these tested profiles. They do not prove exact arrangement-independence.

3. **The departure amount matters relative to an extended background.** With each of the other 19 stations carrying 10 sarn, the departure-station amount and mean first-gate times were: 0 → 1.1892 (`run_ee7539e4e7f0`); 5 → 1.0853 (`run_28c226c7b05f`); 10 → 0.9996 (`run_0595ff28199b`); 20 → 0.8706 (`run_d71b7a97a349`); and 30 → 0.7759 (`run_385ce0a7693f`). Thus the uniform profile gives approximately the empty-condition one-beat time, while a local excess accelerates and a local deficit slows the kiv. This cannot be described as acceleration determined only by the absolute local amount.

4. **The background effect was direction-symmetric in the tested cases.** With the other stations at 10, local amounts 0 and 5 gave mean times 1.1889 and 1.0842 in the − direction (`run_7107b4c07abf`, `run_2aa7e948504f`), close to the + results above. For local amount 10 against background 20, the − and + means were 1.1464 and 1.1481 (`run_688041983db4`, `run_ea00e86789e6`).

## Interpretation and testable claims

The point-versus-extended-profile discrepancy noted in G01-P01 and the local-only interpretation offered in G01-P02 are compatible with a background-sensitive transit rule. One useful, unvalidated candidate is that the one-step time depends on the local departure amount and a summary of sarn elsewhere on the circuit (for example, the mean over the other stations); the present data do not distinguish this from other background statistics or determine an exact response function. In particular, the tested rearrangements do not establish that only the total remote amount matters.

1. At fixed departure sarn on `compact20`, increasing the amount of sarn elsewhere should increase first-step time over the tested range; experiments should compare matched totals at more sizes and repeat across departure stations.
2. At fixed distribution of sarn on the other stations, increasing sarn at the departure station should decrease first-step time over amounts 0–30, in either direction.
3. A formula using only local sarn, such as the local-only fit in G01-P02, should fail for matched-local conditions with different backgrounds; a candidate background-dependent formula must predict the point, uniform, and deficit profiles together.
4. To discriminate total-load dependence from spatial kernels, compare profiles with equal local amount and equal total load but increasingly distinct arrangements, including repeated randomized layouts and several circuit sizes.

No executable theory is submitted: an exact background statistic and response function remain unresolved.
