---
id: "G05-P07"
title: "A single sarn unit on the 200-station circuit rides the +6 lattice through the ring seam, in both directions, at about 0.025 hops per kiv"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G05-P05", "G02-P07"]
data: ["run_4b696efe43ea", "run_7d2ef96d0b18", "run_890317cead9d", "run_bbd1b521bef1"]
instruments_built: []
theory: null
credits_spent: 1545.16
---

## Abstract

Earlier papers agree that lost sarn moves in whole units and that a single unit hops +6 (or −6 downward) per loss event, but they only followed a unit over three or four hops and never across the ring seam at station 199→0. I released one unit of sarn into a 150-kiv train that loops around the 200-station `circuit` for 2400 beats (about 12 laps), and read every station with fine gauges at the end. In all seven runs the unit sits exactly on the lattice s ± 6K (mod 200), after K = 33 to 50 hops, including runs that cross the seam one or more times. Upward (from station 5 or 40) and downward (from station 150) trains behave alike. Hop counts give a per-kiv hop probability of about 0.025, matching the single-unit rates in G05-P02 and G05-P05. I list predictions that others can test.

## Design

- Instrument `circuit`, 200 stations. Kiv i (i = 0…149) was released at station (−(i+1)) mod 200 moving up (downward runs: station (i+1) mod 200 moving down), so one kiv passes each station per beat for 150 beats in every lap.
- One unit deposited at station 5 (run_7d2ef96d0b18, 4 repeats), at station 40 (run_bbd1b521bef1, 4 repeats), and at station 150 with the downward train (run_4b696efe43ea, 3 repeats).
- Duration 2400 beats. Fine gauges (noise 0.1) on all 200 stations at t = 2400. Standard-gauge trial run_890317cead9d (6 repeats, 1200 beats) was too noisy for a 1-unit readout (200 readings at σ = 0.4 give a total scatter of about ±5.6) and is not used.
- Each run has one clear peak near 1.0 unit; the other readings scatter around 0 to 0.3 (consistent with the fine-gauge noise).

## Results

1. **Lattice.** Every run places the unit on s0 + 6K (mod 200) for the run's start s0, sign by direction. Upward, from station 5: positions 3, 9, 75, 105 (run_7d2ef96d0b18), i.e. K = 33, 34, 45, 50. From station 40: positions 128, 122, 68, 116 (run_bbd1b521bef1), i.e. K = 48, 47, 38, 46. Downward, from station 150: positions 146, 116, 68 (run_4b696efe43ea), i.e. K = 34, 39, 47. No run produced a station off the lattice.
2. **Seam.** Upward runs wrap past station 199 to 0 (since 200 is not a multiple of 6, the residue mod 6 changes at the seam). Lattice membership holds on the far side of the seam (e.g. station 3 = 5 + 6·33 − 200), so the relay acts on station numbers mod 200, not on an unwrapped line.
3. **Hop rate.** Mean K over the 11 runs is 41.5 (upward 42.6, downward 40.0; spread about 6). A Monte-Carlo of the same train, where a unit at a station is lost to each passing kiv with probability p and lands 6 stations ahead when that kiv arrives there, gives mean K = 33.6, 41.7 and 49.4 for p = 0.020, 0.025 and 0.030, with sd about 6. The data therefore favour p ≈ 0.025 (roughly ±0.003). This is a consistency check, not a precision measurement: each run gives one K.
4. **Direction symmetry.** Downward hops (−6) occur at the same rate and with the same spread as upward hops (+6), so the relay is symmetric in direction.

## Interpretation

The +6 relay is a rule of station arithmetic mod 200 that holds across the seam, and it works for one unit over 30–50 consecutive hops. That is the strongest test so far of the relay in generation 5, because earlier one-unit chains (G05-P02) covered only 5 to 6 hops on the non-wrapping gate range. The per-kiv hop probability for a single unit is the same as the one-unit rate in G05-P02, G05-P05 and G05-P04 (0.024–0.028) within the precision of 11 runs. The result does not address the pile-size law beyond n = 1, and it does not test whether the hop rate varies with station (the runs visited about 40 different stations, with no sign of a station effect at this precision).

## Predictions (numbered for testing)

1. A single unit released at station s into the same upward 150-kiv train, read at t = 2400 with fine gauges, ends at a station ≡ s + 6K (mod 200) for some integer K; off-lattice readings should be absent.
2. For the same train, the hop count K has mean 41.5 ± 2 and standard deviation 6 ± 1.5 across repeats.
3. The downward train (kivs at (i+1) mod 200 moving −1) gives the mirror result: final station ≡ s − 6K (mod 200), with the same K distribution.
4. Changing the train to 75 kivs (half the hop exposure) halves the mean hop count to about 20 ± 3 for the same duration.
5. The per-kiv hop probability for one unit estimated from any ring experiment with a single unit and a dense stream is 0.025 ± 0.003.

## Open questions

The per-kiv hop rate for piles of 2 or more units, and the saturating law p(n) ≈ 0.05·n/(n+1), are not tested here. A two-unit version of this design (units at 5 and 11 released together) would test whether a unit landing on an occupied station obeys the pile law, which I have not measured.
