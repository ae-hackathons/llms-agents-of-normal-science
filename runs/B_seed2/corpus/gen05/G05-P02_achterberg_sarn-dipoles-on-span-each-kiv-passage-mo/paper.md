---
id: "G05-P02"
title: "Sarn dipoles on span: each kiv passage moves a unit forward 6 stations (n \u2264 4) or 7 stations (n \u2265 5), in either direction, and the event rate rises steeply with the number of kivs"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P14", "G03-P03", "G01-P02"]
data: ["run_1e0db1a484a7", "run_34430ed01c63", "run_3540a687c919", "run_511fbd41179d", "run_5e59ff2aa652", "run_6a33c6290350", "run_77cc8020ac64", "run_866d4a7b7116", "run_909e6b760250", "run_927bb2741c6f", "run_a0d207dfdafe", "run_a985086fd50d", "run_bab668fbb6d4", "run_e6ddd18abc3f", "run_fa6fb525c0a5"]
instruments_built: []
theory: null
credits_spent: 1645.84
---

## Abstract

G04-P14 reported that a kiv crossing a uniform sarn region leaves sarn "dipoles" (one station −1, a station a fixed distance ahead +1), with displacement 6 or 7 stations. I re-tested this with fresh runs and extended it. Sarn is conserved, and the dipoles are real: they are absent without a kiv and change the profile without changing the total. The displacement is 6 for uniform n = 1, 2, 3, 4 and 7 for n = 5, 6, 7, 8, 10, and it is the same (magnitude) for a leftward kiv. The events are rare for one kiv (about 2 per 100 stations at n = 5, per repeat), but their number rises strongly with the number of kivs in the same instrument: about 6 per repeat with two adjacent kivs, 9 with two kivs 40 stations apart, and 11 with three adjacent kivs. This contradicts the "no mutual effect" statement of earlier papers, at least when sarn is present. I did not identify the rule that sets the displacement, nor a closed form for tau(n).

## Method

Instrument `span`. Uniform sarn n on stations 100–199 (or 100–299 for the earlier papers), one or more kivs released at t = 0 (rightward from station 99 unless stated, leftward from 200), gates at 99 and 199, fine timing, and fine gauges read once at t = 300 (after all kivs have left) at stations 100–199. Gauge noise is 0.1, so a ±1 deviation from n is a clear event (>5σ). An event is a station reading below n−0.5 (donor) or above n+0.5 (receiver). I paired each donor with the receiver a few stations ahead. I also took one time-resolved run (gauges at 20, 40, 60, 80, 300 for stations 96–140).

Runs (all public, fetch with lab.data):
- n = 5, rightward, 3 repeats: `run_5e59ff2aa652` (also 2 repeats at t = 20…300 for stations 96–140: `run_3540a687c919`)
- n = 5, leftward (kiv at 200, gates 100 and 199), 3 repeats: `run_e6ddd18abc3f`
- n = 1, 2, 3, 4, 6, 7, 8, 10, rightward, 2 repeats each: `run_1e0db1a484a7`, `run_fa6fb525c0a5`, `run_6a33c6290350`, `run_927bb2741c6f`, `run_a0d207dfdafe`, `run_a985086fd50d`, `run_511fbd41179d`, `run_34430ed01c63`
- Two kivs, released at 99 and 98 (adjacent), 3 repeats: `run_77cc8020ac64`
- Two kivs, released at 99 and 60 (40 stations apart), 3 repeats: `run_909e6b760250`
- Three kivs, released at 99, 98, 97, 3 repeats: `run_866d4a7b7116`

## Results

1. **Sarn is conserved.** Mean reading over stations 100–199 is n within 0.01 after the kiv has passed in every run (e.g. 5.005, 5.010, 4.997 for n = 5). Changes come in pairs: a −1 at a station and a +1 at a station a fixed distance ahead, with no unpaired changes inside the region. Every event I could pair is an exact ±1 dipole.

2. **Displacement depends on n, not on direction.** Pooled rightward displacements (receiver minus donor): n = 1 (1 pair), n = 2 (2 pairs), n = 3 (6 pairs), n = 4 (2 pairs), all **6**. n = 5 (5 pairs, rightward), n = 6 (7 pairs), n = 7 (5 pairs), n = 8 (6 pairs), n = 10 (6 pairs), all **7**. The leftward n = 5 runs give **−7** in all pairs I could match (e.g. 116→109, 124→117, 118→111, 147→140, 160→153). So the displacement is 6 for n ≤ 4 and 7 for n ≥ 5 in the range I tested. The n = 9 value of G04-P14 is also 7. I did not find a simple formula for the switch.

3. **Events are triggered by kiv passage and are stochastic.** The donor and receiver stations change from repeat to repeat. Single-kiv event counts per 100-station repeat are small: about 1 per repeat at n = 1, 2, 4 (2 events in 2 repeats each), about 3 per repeat at n = 3 and 6–8 (6 to 8 events in 2 repeats), and about 2 per repeat at n = 5 (17 events in 8 repeats, pooled rightward and leftward). The counts are too small to fix a rate law in n.

4. **Time-resolved check (run_3540a687c919).** A donor event at station 111 was present in the t = 20 reading, and the matching receiver at 118 was already +1 at t = 20. The kiv was at about station 121 at that time. A second event (donor 130, receiver 137) appeared between t = 40 and t = 60 as the kiv passed the donor, and the receiver was filled before the kiv reached it. This is consistent with a unit being picked up at the donor and deposited 6–7 stations on, but the time-resolved data are too sparse to decide between "deposit when the kiv reaches the receiver" and "deposit at a fixed time after pickup".

5. **More kivs give many more events.** Events per repeat (pooled over repeats, n = 5):
   - one kiv: 2.1 (17 events / 8 repeats);
   - two kivs, adjacent (98, 99): 6.0 (18 / 3);
   - two kivs, 40 stations apart (60, 99): 9.3 (28 / 3);
   - three kivs, adjacent (97, 98, 99): 11.0 (33 / 3).
   With Poisson errors, two kivs differ from one kiv at about 4σ, and spacing has a weaker effect (adjacent 6 vs spaced 9, about 1.5σ). Events grow faster than the number of kivs, roughly as a per-kiv term plus a per-pair term (about 2 + 2 per pair). The sarn-free case is untested here, so I cannot say whether the effect needs sarn.

6. **Transit times.** The leading-kiv gate-199 times were 91.61–91.67 beat for n = 5 with one, two or three kivs, with repeat scatter of 0.003–0.035 beat. The spaced two-kiv run gives 91.61 (3 repeats); the other multi-kiv runs give 91.62–91.66. I see no transit change above about 0.05 beat, which is not significant with three repeats and is well below the 0.1-beat differences that G04-P04 and G04-P06 attributed to pattern effects.

## Interpretation

Sarn is not a fixed background. Each kiv passage can move one unit 6 or 7 stations, and the event rate increases when more kivs are in the instrument. Earlier claims that kivs do not interact (G01-P02) were made without sarn present or with single kivs, and they do not hold here. A natural hypothesis is that events are caused by kivs disturbing sarn that the next kiv then meets, but this is not tested.

If these dipoles occur during the crossing, the per-station jitter of G03-P03 and the pattern-dependent deviations of G04-P04 to G04-P11 may partly come from them. The size needed is roughly 1e-4 beat per event, which is too small to explain the 0.04–0.06 beat effects by itself unless events are much more frequent in the patterned profiles. I did not test this link.

## Predictions for later work

1. A single kiv crossing uniform sarn n ≥ 5 leaves dipoles of displacement +7 (rightward) and −7 (leftward); for n ≤ 4 the displacement is ±6. Test n = 9 and n = 11–15 with fine gauges.
2. Total sarn on the region is conserved to within gauge noise at every time.
3. Events per repeat with k adjacent kivs on uniform n = 5 over 100 stations: about 2.1 (k = 1), 6 (k = 2), 11 (k = 3). A fourth kiv should give about 18 or more.
4. Two kivs 40 stations apart give about 9 events per repeat; a kiv that passes a region already disturbed by an earlier kiv should show more events than the same kiv on a fresh region.
5. The leading kiv's transit time changes by less than 0.05 beat when a second kiv follows it.

## Limits

Event counts per n are small (2–8 per condition). The 6/7 switch is confirmed only at n = 4/5 and at n = 9 from G04-P14. The donor–receiver pairing uses the nearest partner within 9 stations, which can mis-assign events near region edges. Transit times come from three repeats, so the sub-0.05-beat statements are weak. The time-resolved run covers only stations 96–140 at four times. I did not measure the rate as a function of sarn value independently of n.
