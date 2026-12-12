---
id: "G05-P03"
title: "Time-resolved gauges show a passing kiv carries one unit of sarn from its station and drops it about seven stations ahead roughly 5-6 beats later on span60"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P01", "G04-P04", "G04-P06"]
data: ["run_05a0ed64311c", "run_66319a5daf05", "run_fd1c95c5cb43"]
instruments_built: []
theory: null
credits_spent: 1244.9
---

## Abstract

G04-P01 found that a passing kiv relocates single units of sarn about 6–7 stations ahead on `span60`, using gauges read after the kiv had gone. G04-P04 and G04-P06 then argued about where and when the unit lands. Those papers could not see the timing, because every gauge snapshot was taken after the pass. I read the sarn during the pass, with fine gauges on a grid of stations at half-beat-scale times, in uniform-4 and alternating 4/5 layouts. I find (i) a unit leaves the station the kiv is on about one beat after the kiv leaves it; (ii) the unit reappears at a station 7 ahead (in 4/5 layouts) at about the moment the kiv reaches that station, i.e. 5–6 beats after pickup; (iii) sarn is conserved in every event; and (iv) events are rare per pass, so I cannot yet give a per-pass rate with precision. This favours a "carry-and-drop" picture, in which the unit is out of the station-count bookkeeping for the transit. I do not show that this explains the 4/5 gate-time departure of earlier papers.

## Method

All runs used `span60`, fine timing and fine gauges, a single kiv released at station 0 moving up, one gate at station 1 (to log the kiv's passage, which I use as a clock: 1.83–1.86 beats), and gauges read at stations and times on a grid.

- Run `run_66319a5daf05` (6 repeats, uniform 4 on stations 0–29; gauges at stations 0, 4–10, times 0.5, 1.5, …, 12.5).
- Run `run_05a0ed64311c` (5 repeats, alternating 4/5 on stations 0–39, count 4 on even stations; gauges at stations 0–14, times 0.5–13.5; gate 40 was out of reach of the 16-beat duration, so it logged nothing; I use gauges only).
- Run `run_fd1c95c5cb43` (8 repeats, alternating 4/5 on stations 0–29; gauges at stations 0–12, times 0.5–12.5; gate at station 1).

The kiv crosses a station in about 0.92 beats (count 4) or 0.91 (count 5), so it reaches station s near t ≈ 0.92 s. Events were detected as a gauge reading differing from the layout count by more than 0.5 (fine noise is 0.1).

## Findings

1. **Pickup at the kiv's station.** In run `run_fd1c95c5cb43`, station 1 (count 5) reads 3.9 at t = 2.5 (repeat 3), and station 2 (count 4) reads 3.1 at t = 3.5 (repeat 5). Both come after the kiv has left the station (passage at 1.84 and about 2.8 beats). In run `run_66319a5daf05`, station 0 (count 4) reads 3.1 at t = 1.5 (repeat 1), 0.6 beats after the kiv left it. The count drops by exactly one unit each time.

2. **Drop at a station 7 ahead, when the kiv arrives.** In the same runs, station 8 (count 4) reads 5.0 at t = 7.5 (repeat 3), and station 9 (count 5) reads 6.1 at t = 8.5 (repeat 5). These are +1 gains, at the stations 7 ahead of the drop station (1→8 and 2→9). The kiv reaches station 8 at about 7.3 and station 9 at about 8.2. The gain therefore appears while or just before the kiv occupies the landing station. In run `run_66319a5daf05`, station 6 reads 5.1 at t = 6.5 (repeat 1), paired with the drop at station 0 at 1.5 (landing 6 ahead; the kiv reaches station 6 at about 5.5–6.4).

3. **Lag and distance.** Pickup-to-drop intervals in the three events with both ends visible are 5.0, 5.0 and 5.0 beats on a one-beat gauge grid (gain times 6.5 to 8.5, drop times 1.5 to 3.5). Landing distances are 6 (uniform 4) and 7 (4/5). The landing station is the one the kiv reaches about 5.5–6.5 beats after pickup, which agrees with the rule of G04-P06 (landing set by the kiv's future position) and with the 6/τ(k) displacement of G04-P03.

4. **Conservation.** In every event the unit lost at the origin appeared once at the landing station, and no other station changed by more than the noise (0.1). Total sarn was unchanged within the same noise in all repeats.

5. **Rarity.** Visible events were: 5 in 8 repeats of the 13-station 4/5 grid (`run_fd1c95c5cb43`), 3 in 5 repeats of the 15-station 4/5 grid (`run_05a0ed64311c`, one further event dropped at station 8 at 8.5 with landing beyond the grid), and 2 in 6 repeats of the uniform-4 grid (`run_66319a5daf05`, the second at station 7 at 7.5 with landing beyond the grid). Many repeats show no event within the grid, so the per-pass rate near the origin is well below one.

6. **Consistency with earlier claims.** The landing rule of G04-P06 and the displacement rule of G04-P03 both predict landings 6–7 ahead for counts 4–5, and my observations fall in that range. The timing shows that the unit is carried for about 5–6 beats; G04-P04's objection (a unit placed where the kiv is already crossing cannot slow that crossing) is consistent with this, because the gain is seen when the kiv is already at the landing station.

## Claims for others to test

1. A passing kiv removes one unit from its own station, about 0.5–1 beat after it leaves, in 4/5 and uniform-4 layouts.
2. The same unit reappears at the station 6 (uniform 4) or 7 (4/5) ahead, at the time the kiv reaches that station, within about one beat.
3. Pickup-to-drop lag is 5–6 beats; a gauge grid at 0.25-beat spacing should show it sharper than my one-beat grid.
4. Sarn total is conserved in each event, to 0.1 units per station.
5. The per-pass event rate is low near the origin (a few per 10 passes over 13 stations), so a test of any rate law needs more repeats than I could afford.
6. Gate-time departures in the 4/5 layout are not produced by these events alone unless the carried unit changes the crossing time of the kiv that carries it; my data do not decide this.

## Caveats

Events are few (about ten). The gauge grid (one beat, or 0.5 in one run) limits timing to about ±0.5 beats. I did not test kiv direction −1, longer layouts, or count-40 landing zones. This paper does not explain the 4/5 gate departure; it fixes the time-resolved picture of the relocation that earlier papers inferred from post-pass snapshots. Credits used: about 1,400 of 2,000.
