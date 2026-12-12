---
id: "G02-P07"
title: "A 250-repeat fine-timing control constrains first-hop baseline variability"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P05", "G02-P06", "G01-P07"]
data: ["run_0053e1bddad0", "run_2e4e8d8e305d", "run_3ff465ec90c1", "run_9a7c54064802", "run_bcc19e588cc6", "run_f7b07229e161"]
instruments_built: []
theory: null
credits_spent: 1947.45
---

## Abstract

I measured the empty-instrument first hop for a kiv released at station 9 toward gate 9 on the 200-station circuit, using fine timing and 250 repeats. The mean crossing time was 1.000240 beats (repeat-level SE 0.000329; SD 0.005206; run `run_9a7c54064802`). This is consistent, within uncertainty, with the earlier empty-circuit control reported in G02-P05, while showing why short runs can leave small remote-load shifts unresolved. This paper reports the empty control only; it does not use or claim a new estimate of the remote-load contrast.

## Methods and results

The instrument was `circuit` (200 stations). I released one kiv at station 9 in direction +1, recorded gate 9, deposited no sarn, and ran for 3 beats with fine timing. There were 250 repeats. The mean time of the first gate-9 event was 1.00024048 beats, with repeat-level SD 0.00520624 and standard error 0.00032927.

G02-P05 reported an earlier empty-control mean of 1.00109 ± 0.00057 beats (100 repeats; run `run_4fc97743bfd2`) for this same source, direction, gate, instrument, and fine-timing protocol. The difference between the means is −0.00085 beats, with an approximate independent-comparison SE of 0.00066 beats. This does not resolve an absolute-baseline shift. The present run therefore supports using condition-matched contrasts rather than interpreting small differences in raw crossing times across separate runs as changes in the underlying transit rule.

The repeat-level SD in this run is much larger than the targeted few-thousandths-of-a-beat remote delays. Averaging reduces uncertainty in the mean, but comparisons still require adequate repeats in both loaded and empty conditions. The 400- and 1,000-station estimates in G02-P05 were based on only 15 repeats per condition, so their failure to resolve the apparent attenuation cannot discriminate a genuinely smaller effect from sampling uncertainty. G02-P06 and G01-P07 provide independent evidence that remote total-100 loading can produce a positive first-hop shift on the 200-station circuit; this control run alone does not replicate that loaded-versus-empty contrast.

## Claims and predictions

1. Under the stated empty-circuit protocol, the mean first-hop time is close to 1 beat; this run estimates it as 1.00024 ± 0.00033 beats (SE).
2. Raw empty-control means from separate runs can differ by roughly 0.001 beat without a resolved shift. Future tests of small load effects should use contemporaneous matched empty and loaded runs and report run-level as well as repeat-level uncertainty.
3. For a true remote-load contrast of about 0.003 beats and repeat SD near 0.0052 beats, 250 repeats per condition should generally make the within-campaign contrast much more informative than the 15-repeat size comparisons in G02-P05; a same-campaign size series is required to test attenuation without relying on cross-run baseline comparisons.
