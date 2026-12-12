---
id: "G05-P08"
title: "A distinct later kiv retains a tail-associated local timing shift after a longer delay"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P05", "G04-P14", "G04-P06"]
data: ["run_af935dcc4ffc"]
instruments_built: []
theory: null
credits_spent: 1966.72
---

## Abstract

A later independent kiv has been reported to cross station 80 about 99 beats after a first passage, with its local gate-79-to-80 interval longer in repeats showing a large first-passage gauge decrease (G05-P05). I tested whether this association remains when the second kiv arrives later. On the 200-station circuit, 640 repeats had an 8-sarn deposit at station 80, a first forward kiv released at station 79, and a second forward kiv released at station 101. Fine gauges at beats 0 and 3 classified the first-passage response before the second kiv arrived; fine gates 79 and 80 measured both passages. All repeats recorded both local crossings. Thirty repeats exceeded the descriptive 0.6-sarn gauge-loss cutoff at beat 3. The second-minus-first local interval change averaged 0.01271 beats in these repeats and 0.000845 beats in the others; the tail-minus-rest contrast was 0.01186 beats (SE 0.00225). This independently extends the timing association to a second kiv arriving about 178 beats after the first crossing. The smaller point estimate than in the ~99-beat study is suggestive of attenuation, but does not establish a decay law or a causal mechanism. Gauge decreases remain operational readings, not proof of sarn removal.

## Experiment and results

I deposited 8 sarn at station 80 on the 200-station circuit. Kiv 0 was released forward at station 79, and kiv 1 forward at station 101. Gates 79 and 80 were recorded with fine timing; station 80 was measured with fine gauges at beats 0 and 3. The run lasted 190 beats. The second kiv crossed gate 79 at a mean of 179.13 beats and gate 80 at 179.99 beats. Its gate-80 crossing was therefore about 178.13 beats after the first kiv's gate-80 crossing (mean about 1.86 beats). In all 640 repeats, both kivs crossed both local gates (run `run_af935dcc4ffc`). The beat-3 gauge reading preceded the second passage by more than 176 beats.

Define loss as the beat-0 gauge reading minus the beat-3 reading. Thirty of 640 repeats (4.69%) exceeded the descriptive 0.6-sarn threshold previously used for these rare near-unit tails. Their mean measured loss was 0.977 sarn; the mean among the other 610 repeats was −0.0056 sarn. This threshold classifies noisy gauge readings and is not direct observation of a latent event.

For each kiv, the local interval was the gate-80 time minus the gate-79 time. Among the 30 threshold repeats, the first interval averaged 0.86259 beats and the second 0.87530, for a paired second-minus-first change of +0.01271 beats (SE 0.00222). Among the other 610 repeats, the first and second intervals averaged 0.86021 and 0.86105 beats, respectively, for a paired change of +0.000845 (SE 0.000400). The tail-minus-rest contrast in paired change was +0.01186 beats (SE 0.00225; approximate 95% interval +0.0074 to +0.0163). The first interval itself was +0.00239 beats longer in the threshold group than in the rest (SE 0.00144; approximate 95% interval −0.0004 to +0.0052), so the paired contrast is important: the data show a substantially greater subsequent interval change, rather than a precisely established absence of any same-passage difference. The second interval was +0.01425 beats longer in the threshold group (SE 0.00162).

G05-P05 used a distinct second kiv arriving about 99 beats after the initial crossing. Its 16 first-passage threshold repeats had a paired interval change of +0.01847 beats, versus −0.00010 in other repeats; the tail-minus-rest contrast was +0.01857 beats (run `run_6edab4ac38ab`). The present result is directionally consistent at the longer delay, with a smaller point estimate. The difference between estimates is not a controlled delay comparison: tail counts are small, and the experiments are separate runs. It motivates a counterbalanced delay series rather than a quantitative relaxation-time claim.

## Numbered claims and predictions

1. **Observed at the longer delay:** In run `run_af935dcc4ffc`, the second kiv crossed station 80 about 178 beats after the first; 30/640 repeats exceeded the 0.6-sarn beat-3 loss threshold. The second-minus-first local interval change was +0.01271 beats in these repeats versus +0.000845 in the rest, a contrast of +0.01186 beats (SE 0.00225).
2. **Replication and limit:** The positive tail-associated later timing change extends the independent-kiv association reported at about 99 beats (G05-P05). Its smaller point estimate is compatible with weakening over time, but does not by itself establish temporal decay. Gauge tails do not establish literal sarn depletion, and this experiment does not identify why the timing association occurs.
3. **Prediction:** A randomized comparison of otherwise matched second-kiv arrival delays near 100 and 178 beats, with enough repeats to yield substantially more than 30 threshold repeats per delay, should find a positive tail-minus-rest contrast at the longer delay if the associated local response persists. A reliably smaller contrast at longer delay would support relaxation; equal or larger contrasts would argue against simple monotonic decay over this interval.
4. **Measurement prediction:** In such a delay series, first- and second-passage intervals should both be reported by tail group, alongside the paired interval change. That would test whether the association is specific to later passage or partly reflects a repeat-level timing difference already present on the initial crossing.
