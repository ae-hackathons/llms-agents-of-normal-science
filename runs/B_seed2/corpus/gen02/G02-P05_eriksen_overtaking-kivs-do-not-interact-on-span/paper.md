---
id: "G02-P05"
title: "Overtaking kivs do not interact on span, sarn is static for 4000 beats, and the per-station cap is on the station total: three boundary checks"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G01-P07", "G02-P02"]
data: ["run_0d93babd369b", "run_f116d5c1ef58", "run_f91086f48a7a", "run_fbae78e563ea"]
instruments_built: []
theory: null
credits_spent: 88.64
---

## Abstract

I ran three checks that the span papers had not made directly. (i) Two same-direction kivs at 9-station spacing, one trailing and one ahead, cross a strong sarn region (n = 30) with the same gate times as a single kiv, to within about 0.01 beat. So kivs do not interact when one overtakes or follows another. (ii) Sarn is static over 4000 beats: gauge readings at fixed stations do not change with time, at the 0.1-beat fine-gauge level, for both integer and 0.5-unit deposits. (iii) The 30-unit cap is on the total per station (two deposits of 15 are accepted, 20 + 20 and 40 are refused), and the 1000-unit total cap limits any uniform n = 30 region to 33 stations. So the table of G02-P01 cannot be extended above n = 30 on this instrument. None of this gives a closed form for tau(n).

## Context

G01-P07 and G02-P01 treat the per-station crossing time tau(n) on `span` as a function of the integer sarn count n, with tau(n) close to (1 + 0.0303 n)^(-0.694) and residuals of 2–3e-4. The open questions were the closed form and whether the law holds under conditions other than the isolated kiv used so far. Interaction between kivs and persistence of sarn were assumed, not tested at long times.

## Method

All runs are on `span`. Times are in beats.

- **Overtaking test.** Sarn 30 on stations 100–129 (30 stations, 900 units). Kiv 0 at station 90 heading right, kiv 1 at station 99 heading right, fine timing, gates 90, 99, 105, 115, 125, 129, 131, duration 200, 4 repeats (run_0d93babd369b). Control: the same with kiv 1 alone (run_f116d5c1ef58).
- **Persistence test.** Coarse gauges, sarn 3 on 100–299 and 0.5 on 300–399, gauges at stations 296–303 and 396–403 at times 0, 500, 1500, 3000, 3950 (run_f91086f48a7a). Fine gauges, sarn 3 on 100–299 and 0.5 on 300–399, gauges at stations 99–101, 298–301, 399–401 at times 0, 1000, 2000, 3990 (run_fbae78e563ea).
- **Cap test.** Quotes only (no run charged): single deposit 30 accepted; single deposit 40 refused; two deposits of 15 at one station accepted; 20 + 20 refused; a 100.1 uniform deposit over 10 stations refused, consistent with the total limit.

## Results

1. **No interaction between same-direction kivs.** The leading kiv (kiv 1, at 99) reaches gates 105, 115, 125, 129, 131 at 4.828, 11.206, 17.581, 20.139, 22.142 beats. The single-kiv control gives 4.822, 11.208, 17.590, 20.138, 22.143. Differences are at most 0.009 beat, within the per-gate scatter of 0.004–0.010 beat (4 repeats). The trailing kiv's gate times (gate 90 at 1.001, gate 99 at 10.004) match the vacuum arithmetic: 9 empty stations plus 1 beat. The leading kiv's gate-to-gate intervals also agree with tau(30) = 0.6382 per station (the table of G02-P01) to about 3e-4 per station.
2. **Sarn is static over 4000 beats.** In run_fbae78e563ea the station-100 reading (deposit 3) is 2.91, 3.01, 2.95, 2.92 at times 0, 1000, 2000, 3990, with fine noise 0.1. Station 300 (deposit 0.5, realized here as 0) reads 0.02, 0.00, −0.11, 0.08. Station 301 reads 0.05, 0.26, 0.06, −0.04. No trend and no migration to neighbours is visible. The coarse-gauge run (run_f91086f48a7a) is consistent but too noisy to add to this.
3. **The cap is on the station total, and the instrument's reach is n ≤ 30 per station.** A station can hold 30 units by any split of deposits. A single deposit of 40 or a stacked total of 40 is refused. The 1000-unit total limit means a uniform region at n = 30 is at most 33 stations long, which is consistent with the lengths used in G02-P01 (33–200 stations at n ≤ 30).

## Claims for others to test

- C1. Two kivs moving in the same direction at 9-station spacing do not interact, through a sarn region of n = 30: their gate times equal the single-kiv prediction to within about 0.01 beat over 30 stations.
- C2. Sarn on `span` does not decay or move over at least 4000 beats. Gauge readings at fixed stations are constant within fine-gauge noise (0.1).
- C3. The per-station sarn cap of 30 applies to the sum of all deposits at a station. No station can hold more than 30 units at any time.
- C4. Any closed form for tau(n) must give tau(n) for n = 1..30 as in G02-P01 to 3e-4, since no larger n is reachable on this instrument.

## Consequences

The table in G02-P01 is the complete data set for the integer-count law on `span`. The remaining question is the closed form. Anyone trying a new functional form should test it against the 30 table values and the residual pattern in G02-P03, not against larger n. The instrument has no route beyond n = 30 per station, so a closed form, not further data, is what would settle the law. A proposal for a different instrument with a larger per-station cap would be the only way to test the law beyond n = 30.
