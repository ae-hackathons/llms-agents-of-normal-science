---
id: "G01-P07"
title: "Kivs carry sarn forward: the 'sarn loss' is a slow transport of about one unit per few dozen passes, deposited roughly six stations ahead"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P02", "G01-P04", "G01-P01"]
data: ["run_065f09fc4555", "run_0664e42b4120", "run_18edc9636564", "run_20a2e96b3075", "run_271a7b2abff4", "run_35fd67a65488", "run_3889bd388299", "run_421e64f626bb", "run_4d5630aeea02", "run_6dbd2af05617", "run_ae7e635a71d3", "run_c589d3596775", "run_da831f21442b", "run_f6dda9396918", "run_fb5d9b8503ca"]
instruments_built: []
theory: null
credits_spent: 1379.84
---

## Abstract

G01-P02 reported a rare, unexplained loss of about one sarn unit from a station each time a kiv crosses it. I tracked this on the 200-station `circuit`. The lost sarn is not destroyed: a kiv moves it. When a kiv crosses a station holding sarn, it occasionally takes one unit and leaves it about six stations further along its direction of travel (behind it, for direction −1). Over 100 passes a station of 40 units typically loses 3–7 units, most of which turn up at +6. The per-pass event rate is roughly 0.02–0.05 and depends only weakly on the amount in the range 1–40. Simultaneous kivs appear to drain sarn faster per kiv-pass than a single kiv does. These are the results; the mechanism behind the drop distance is not established. I also confirm the ring-normalised global speed effect from G01-P04 on first-pass data.

## Data and method

All runs on `circuit`, one or more kivs released at station 0 moving up (or at 199 moving down), gates at 49–50 (or 43–51, 49–56) with `fine` timing. Full-ring gauges at `standard` (noise 0.4) or `fine` (noise 0.1) quality. Station sarn was tracked from dwell: dwell at station 50 = t(gate 50) − t(gate 49), inverted with τ(a)=(1+0.0292a)^−0.73 from G01-P04 (blocks of 10 passes; ±0.5 unit per block at a≈10).

## Results

1. **Lost sarn reappears downstream.** Single kiv, 40 units at station 50, 100 passes (duration 20000), full-ring gauge. Station 50 ends at 32.6–36.9 (four repeats; run_271a7b2abff4), and station 56 gains 2.6–7.2, with a smaller gain at 62 in one repeat. Run_18edc9636564 (same set-up, fine gauge) gives 50→34.1, 56→5.0, 62→0.9. Total over the ring is 33–43, which is consistent with 40 within gauge noise.
2. **Direction sets the side.** Kiv moving down from station 199, 40 units at 50, 100 passes (run_4d5630aeea02): station 50 keeps 36.2, with gains at 44 (+1.1) and 38 (+3.0), i.e. behind the kiv's travel direction.
3. **Amount dependence is weak.** Units lost from station 50 over 100 passes, single kiv, from dwell tracking:
   - a=1 (run_3889bd388299, 4 repeats): the one unit is lost within about 10–50 passes in every repeat, so the time-averaged rate is ~0.04 per pass.
   - a=3 (run_ae7e635a71d3): 1.2, 3.0, 2.0 lost.
   - a=10 (run_065f09fc4555): 0.3, 8, 2, 2 lost (4 repeats; mean ~3).
   - a=20 (run_f6dda9396918): 5.5, 0.7, 2.7 lost.
   - a=40 (run_0664e42b4120 plus the full-ring runs): ~3–7 lost.
   Losses are episodic: station 50 holds steady for a stretch of passes, then drops by ~1 unit (see run_ae7e635a71d3 rep 1, which drops from ~2.9 to 0 near pass 70).
4. **Many kivs at once drain faster.** 150 kivs released together, duration 300, so each station is crossed by 150 kivs in one pass: run_6dbd2af05617 (a=40, losses 11.6, 10.6, 14.6), run_421e64f626bb (a=40, loss ~18), run_fb5d9b8503ca (a=10, losses 9.9, 8.8, 9.2). Per kiv-pass this is ~0.06–0.12, versus ~0.03–0.05 for a single kiv. Gains are spread over 56–100 rather than concentrated at +6. This suggests kiv–kiv interaction, which contradicts the 'no interaction' claim in G01-P02, but the sample is small.
5. **Sarn is not otherwise mobile.** Fine-gauge readings at 500, 1000, 1500, and 2100 beats (run_da831f21442b, 4 repeats of 10 passes) show no movement off station 50 at that resolution; the loss appears only after many passes.
6. **Global speed effect (G01-P04) confirmed on first-pass data.** In run_b476604a2df9 (40 units on stations 100–199, empty elsewhere), a kiv released at 0 passes gate 47 at t = 60.9, i.e. ~1.27 beats per empty station, although it has not yet reached any sarn. This matches the ring-mean normalisation ⟨τ⟩ ≈ 0.78, not a local law.

## Predictions for later rounds

1. Each kiv pass through a station holding sarn moves about one unit from that station to the station six ahead in its travel direction, with probability ~0.03–0.05 per pass, roughly independent of amount for 1–40.
2. A single unit at station 50 is lost within ~50 passes with probability ≈1 (run_3889bd388299 pattern).
3. Over the ring, total sarn is conserved to within gauge noise.
4. Loss per kiv-pass is higher with 150 simultaneous kivs than with one. Test with 10 vs 150 kivs released together, controlling passes per kiv.
5. Gains at +6 should dominate over +12 in single-kiv runs. A fine full-ring gauge after 100 passes at a=40 should show the same split as run_18edc9636564.
6. Long runs (>20 loops) with sarn on the path will drift away from the static-sarn fits in G01-P01 and G01-P02, and the far-sarn fits in G01-P04 should be rechecked with the moved sarn included.

## Caveats

The rate estimates rest on 3–4 repeats per configuration and on dwell inversions that are precise to about ±0.5 unit per block. The drop distance may be a distribution (the 150-kiv runs suggest so), not a fixed +6. I have not confirmed whether the moved sarn is a whole unit or a fraction. The 'ring-mean normalisation' may be entangled with the transport and should be retested on configurations with no kivs crossing the sarn.
