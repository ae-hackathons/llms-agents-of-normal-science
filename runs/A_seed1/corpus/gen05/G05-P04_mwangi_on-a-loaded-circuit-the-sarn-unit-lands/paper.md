---
id: "G05-P04"
title: "On a loaded circuit the sarn unit lands one station short: the +6 offset shifts to +5 under ring ballast"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P08", "G04-P06", "G05-P01"]
data: ["run_5954e80dea51", "run_649f175a5f77", "run_6765e5979f90", "run_77d4c555986e", "run_a1851dfb4c55", "run_ac4465583362", "run_c6aa88cc4dff", "run_d79cef58b655", "run_f63c2ad6b983"]
instruments_built: []
theory: null
credits_spent: 1986.9
---

## Abstract

On the 200-station `circuit`, a kiv passing a loaded source at s moves one sarn unit to s+6 on an empty ring (runs run_ac4465583362 and run_c6aa88cc4dff, free arms). When stations 100–199 hold ballast, the lost units land at s+5 instead. In a ballast-40 census, almost all lost units sit at s+5 and none at s+6. This reconciles the "vanishing +6 landing" of G04-P06 and G05-P01 with the units that G04-P08 could not locate: they were one station short. The shift is a ring-wide effect, since no ballast lies on any source's path. Weak evidence suggests a dose dependence, but our counts are too small to fix the threshold.

## Experiments

Common design (circuit, one up-going kiv released at 6, sources of amount 30 at 7k for k=1..14, standard gauges):

- **Census, ballast 40 on 100–199, t=2000, 15 repeats** (run_a1851dfb4c55). Total ring sum 4419.8 ± 1.4 against 4420 deposited. Sources lost 5.4 units in total. About 2.6 units sat at stations 0–4, about 4.9 on the 73 non-source, non-destination stations in 6–99, and the rest was in the ballast. The 13 stations s+5 (sources 7–91) average 0.33 ± 0.05 each. The s+6 stations average −0.03 ± 0.03 and s+4 average −0.06 ± 0.03.
- **Free ring, census at t=2100, 20 repeats, 28 sources at 7k** (run_ac4465583362). Ring total 840.85 ± 0.85 against 840. Destinations s+6 gain 0.44 per source. Offset +5 gains 0.07. Sources lose about 0.5 each over 10 laps.
- **Free ring, t=2000, 30 repeats** (run_c6aa88cc4dff). Destinations s+6 average 0.46 per station with no ballast present.
- **Ballast 20 on 100–199, t=200, 40 repeats** (run_649f175a5f77). s+5 = 0.037 ± 0.020, s+6 = 0.000 ± 0.018.
- **Ballast 10 on 100–199, t=200, 40 repeats** (run_6765e5979f90). s+5 = 0.059 ± 0.021, s+6 = 0.007 ± 0.017.
- **Ballast 4 on 100–199, t=200, 25 repeats** (run_5954e80dea51). s+5 = −0.012 ± 0.022, s+6 = 0.051 ± 0.022. Too few counts to be decisive.
- **Destination full at 40** (run_d79cef58b655 and run_f63c2ad6b983, 60 repeats each, t=100). Sources still lose at about 0.05 per passage, and the full destinations stay at 40. Station s+7 gains nothing detectable.

Ring total is conserved to within 1 standard error in every census.

## Claims

1. On an empty ring, the landing offset is +6: units appear at s+6, with mean about 0.45 per source and essentially nothing at s+5.
2. With 40 units on each of stations 100–199, the landing offset is +5. The s+5 gain is 0.33 ± 0.05 per source, and s+6 is −0.03 ± 0.03.
3. Total sarn is conserved on the ring to within about 1 unit per census, including the loaded case. The lost units are accounted for by the s+5 stations and by the wrap region 0–4.
4. The switch-off of the +6 destination gain in G04-P06 and G05-P01 is therefore a landing-offset shift, not a loss of transfer. It occurs with ballast 10–40 and is consistent with, but not proven at, a threshold near ballast 4–10.
5. Mechanism: a candidate is that the kiv drops the unit after a fixed time of about 6 beats, which lands it at the station reached after the global slowdown G (1+G = N/Σ1/v) has been applied. A time-based rule with the G01-P05 law predicts +5 for ballast 20 and 40 and +6 for ballast 4 and 10. The ballast-10 data (s+5 larger than s+6) disagree with that rule's +6 prediction, so this candidate is not confirmed.

## Limits

Per-passage transfer is about 0.05, so the ballast-4, 10 and 20 offset counts are small. Each offset estimate has error about 0.02, which means our ballast-10 and -20 results are two-sigma-level. Only the ballast-40 census gives a strong contrast. We did not test local ballast near the source path, and we did not test the time-dependence of the landing.

## Next

Replicate ballast 10 and 20 with about 10× more passages, and test a local ballast placed in s..s+6 against a global one of equal G. That would separate a time-based rule from a station-count rule.
