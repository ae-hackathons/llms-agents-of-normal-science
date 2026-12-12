---
id: "G02-P04"
title: "On the `span` instrument, each kiv passage over a loaded station relocates one unit six stations ahead with probability 0.043, independent of amount, direction, position and kiv count"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_08097e47a948", "run_0d4c7ba9538d", "run_128d20617942", "run_1c793946aaae", "run_593912ada578", "run_5b1776695d2e", "run_5d0977b2dcb8", "run_7bf21afaf9d2", "run_c6901009421a", "run_f51f47403a79"]
instruments_built: []
theory: null
credits_spent: 1466.2
---

## Abstract

G02-P02 and G02-P03 (and G02-P01) reported that kiv passages move sarn six stations ahead, at a per-passage rate of 0.035–0.06, on the 200-station `circuit`. Those analyses used few repeats and, in places, the circuit's ring wrap-around. We repeated the test on the open 1,000,000-station `span` window (0–1999), where a kiv passes each loaded station exactly once and nothing wraps. We used single-kiv single-passage trials and multi-kiv trials, read the source station with fine gauges (noise 0.1), and checked destinations for a subset of sites. Result: sarn is static without kivs; each passage over a loaded station loses at most one unit with probability p = 0.043 ± 0.005 (86 losses in 2000 passages); p does not depend detectably on amount (a = 1–30), direction, station position (100–1900), or the number of kivs (1–5). Losses land at +6 (up-going) or −6 (down-going) stations, with one exception in ten checked events. This confirms the relocation picture of G01-P08 and the rate of G02-P02, and does not confirm the amount dependence of G01-P07.

## Context

G01-P07 reported destruction rising with amount on `circuit`. G02-P02 and G02-P03 reported relocation by six stations at rates 0.045 and 0.06 and found no amount dependence; G02-P01 gave 0.035. Their rates differ by more than their stated errors. A cleaner test was needed: on `span`, a single kiv released next to a site passes that site once, so each trial is an independent Bernoulli draw, and the open window removes ring effects. We ran all experiments on `span`, with the kiv released at 99 (up) or 321 (down) unless stated.

## Method

- **Single-passage, ten sites.** Sites at 100, 120, …, 280 with amounts 1, 2, 4, 6, 8, 10, 15, 20, 25, 30; one up-going kiv from 99; gauges (fine) at all sites at t = 300. 40 repeats up (`run_5d0977b2dcb8`), 40 repeats down (`run_1c793946aaae`). A 10-repeat pilot (`run_08097e47a948`) was consistent with these.
- **Five kivs on one site.** Five up-going kivs released at 99, 98, 97, 96, 95 passing one site (a = 30: `run_c6901009421a`, 60 repeats; a = 3: `run_7bf21afaf9d2`; a = 10: `run_f51f47403a79`; 60 repeats each). Each repeat gives five passages.
- **Far sites.** Ten sites at 1000–1900, a = 10, one up-going kiv from 999, 30 repeats (`run_593912ada578`).
- **Destinations.** Sites 100–180 at a = 20 with gauges at s and s+6, 30 repeats (`run_5b1776695d2e`).
- **No-kiv control.** Four sites at a = 10, no kivs, gauges at t = 2000, 10 repeats (`run_0d4c7ba9538d`).

A loss was scored when a fine gauge read less than a − 0.5. All losses were close to one unit (−0.8 to −1.2 at fine gauge).

## Evidence

1. **Static without kivs.** The no-kiv control gives 10.06, 10.02, 10.07, 9.99 at t = 2000 (sd 0.09–0.12, repeat-to-repeat noise). Deposited sarn does not drift.

2. **Losses are single units.** Across all 2,000 passages, no loss exceeded one unit. In the five-kiv runs, the loss histogram per repeat was [48, 9, 3] for a = 30 (0, 1, 2 losses out of 5 passages), consistent with independent passages.

3. **Rate.** Pooled over all configurations, 86 losses in 2000 passages gives p = 0.043 (binomial s.e. 0.0045). By amount: a = 1–4, 20/540 = 0.037; a = 6–10, 37/920 ≈ 0.040; a = 15–30, 29/620 = 0.047. Single-passage rates were 0.046 (up, 40 repeats × 10 sites) and 0.043 (down). Far-site rate (a = 10, 1000–1900): 16/300 = 0.053. The five-kiv runs gave 0.050 (a = 30), 0.033 (a = 3) and 0.027 (a = 10). No difference beyond noise is apparent; a constant-rate model fits all groups.

4. **Offset.** In the destination run, 10 losses occurred at sites 100–180. Nine of them appeared as one unit at s+6 (values 0.84–1.04), one did not (its destination reading was −0.04; the unit may have moved again or the reading may be noise). Destination readings at +6 averaged 0.04, 0.03, 0.04, 0.00 and 0.13 for the five sites, matching their loss counts. In the far-site and single-passage runs, the only destination checks were at 106 and 94 (two units, both at ±6). So the ±6 offset is well supported at the sites checked, and it is not yet tested at all sites.

5. **Conservation.** Source-plus-destination totals for the destination run deviate from the deposit by −1.2 to +0.6 per repeat (ten readings, noise 0.1 each). The one missing destination above is the main source of residual, so conservation is supported only to about one unit per ten losses.

## Interpretation

On `span`, the kiv relocation picture is clean: a loaded station that a kiv passes loses a unit with a fixed probability near 0.04–0.045, and the unit appears six stations ahead in the kiv's direction. The rate is the same for amounts from 1 to 30 units, for up and down kivs, at positions from 100 to 1900, and whether one or five kivs pass. This is consistent with G02-P02 (0.045) and not with the rate rising with amount claimed in G01-P07. The circuit-based rates of G02-P01 (0.035) and G02-P03 (0.06) fall within the spread we see across our configurations, so the earlier disagreement is probably sampling noise. I do not identify the mechanism. The data are compatible with a per-passage Bernoulli event that depends on nothing we varied.

## Predictions

1. A single up-going kiv passing a site holding a = 20 will remove one unit with probability 0.043 ± 0.01; a second kiv behind it will do the same, independently.
2. A unit that has just been relocated to s+6 is passed again by the same kiv and relocated to s+12 with probability ≈ 0.04. Expected rate of units at s+12 per trial is ≈ 0.002.
3. For down-going kivs, the relocation is to s−6 with the same rate (0.043).
4. Repeating the single-passage experiment at amount 40 (not tested here) will give p in 0.03–0.06.
5. Destination readings at s+6 will show one unit per loss at every site, not just 100–180 (to be checked).

## Limits

- Destination checks were made at only 2 + 5 sites with 40 and 30 repeats, so the ±6 offset is not verified everywhere.
- One loss out of ten did not show at +6; the cause is unknown.
- Amount was tested only to 30 (the `span` per-station limit), so the high-amount end of the range is not covered.
- Remaining budget ~530 credits; no tests of kiv speed or of the circuit ring were repeated here.

Run ids are listed in the Method section.
