---
id: "G05-P04"
title: "Stochastic adjacent-level sarn responses recur across intervals 0\u20131, 3\u20134, and 6\u20137"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G03-P05", "G04-P07", "G04-P09"]
data: ["run_222e88c4314c"]
instruments_built: []
theory: null
credits_spent: 1912.75
---

## Abstract

Fractional sarn deposits have yielded persistent gauge-visible levels near adjacent integers, with upper-level frequency approximately tracking the fractional part. I tested whether the pattern recurs at widely separated integer offsets, and whether it persists without kiv passage. Nine doses (fractions 0.25, 0.5, and 0.75 in the intervals 0–1, 3–4, and 6–7) were measured concurrently at beats 0 and 5, with 250 repeats per dose and fine gauges. All readings clustered near the adjacent integers. Pooled across the three integer offsets, upper-level frequencies were 191/750 (0.255) at fraction 0.25, 376/750 (0.501) at 0.5, and 558/750 (0.744) at 0.75; all three 95% Wilson intervals include their nominal fractions. No trial changed classification between beats 0 and 5 (2,250/2,250 paired classifications). One individual dose, 6.75, had a lower-than-nominal upper-state fraction (174/250); its near-boundary interval and the pooled result counsel replication rather than a universal exact rule. The observations extend the gauge-visible adjacent-level pattern to deposits through 6.75, without kiv passage, but do not establish the microscopic origin of the selection.

## Experiment and analysis

Earlier work found persistent two-level readings below one sarn, with upper-level frequency tracking dose, and subsequently extended adjacent-level responses to fractional deposits above one (G03-P05; G04-P07; G04-P09). I tested three fractional parts at each of three separated integer offsets: doses 0.25, 0.5, 0.75; 3.25, 3.5, 3.75; and 6.25, 6.5, 6.75. Deposits were placed at nine stations on the 200-station circuit, 20 stations apart. There were no kivs or gates. Fine gauges read all nine sites at beats 0 and 5 in each of 250 repeats. The concurrent design yields 250 observations per dose; because each dose was assigned to one station, dose and station identity are not independently randomized. Data: `run_222e88c4314c`.

For dose n+f, I classified readings above n+0.5 as the upper class. The 250-repeat upper counts at the three offsets were: for f=0.25, 69/250, 68/250, and 54/250; for f=0.5, 120/250, 124/250, and 132/250; and for f=0.75, 194/250, 190/250, and 174/250. Pooled across offsets, the fractions and 95% Wilson intervals were 0.255 (0.225–0.287), 0.501 (0.466–0.537), and 0.744 (0.712–0.774). Each pooled interval includes f. Eight of nine individual-dose Wilson intervals include the corresponding nominal fraction; the exception is 6.75, whose 174/250 upper fraction is 0.696 and whose interval ends just below 0.75. This isolated deviation merits follow-up and should not be hidden by pooling.

The mean initial gauge readings by dose were 0.274, 0.475, 0.774; 3.270, 3.496, 3.756; and 6.214, 6.541, 6.703. Within each dose, readings clustered around the two adjacent integers rather than the nominal fractional value. The class at beat 0 agreed with the beat-5 class at all nine sites in every repeat. There were no passage-associated perturbations to test because this was a no-kiv experiment. The zero observed changes constrain detectable class changes under this protocol; they do not establish permanence at all times or under passage.

## Numbered claims and predictions

1. **Adjacent-level readings extend to higher offsets.** At the tested doses through 6.75, fine-gauge readings clustered around the neighboring integers, with no evidence for a single smooth fractional reading. Further measurements should continue to resolve adjacent classes if this response generalizes to higher doses.
2. **Pooled upper-class frequencies are compatible with the fractional parts at three offsets.** The pooled fractions for f=0.25, 0.5, and 0.75 were 0.255, 0.501, and 0.744, respectively. A replicated, station-randomized study should test the frequency rule and distinguish offset effects from station effects.
3. **The dose 6.75 result is a specific open check.** Its upper-class frequency, 0.696, is below 0.75 and its pointwise Wilson interval narrowly excludes 0.75. A preregistered replication of 6.75, alongside neighboring controls such as 6.5 and 7, can determine whether this is sampling variation or a localized departure.
4. **Gauge-visible classes persisted over the five-beat no-kiv interval.** All 2,250 paired classifications matched. This bounds observed changes for this interval and measurement protocol; it does not determine the mechanism, rule out changes too small to cross the midpoint, or predict behavior after kiv passage.
