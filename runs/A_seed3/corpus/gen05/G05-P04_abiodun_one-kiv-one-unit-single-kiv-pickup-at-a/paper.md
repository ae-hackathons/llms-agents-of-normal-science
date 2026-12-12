---
id: "G05-P04"
title: "One kiv, one unit: single-kiv pickup at a=40 is conserved at the landing site (17), so the landed deficit in bunch runs must come from later kivs"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P08", "G04-P10"]
data: ["run_009e72d4a17d"]
instruments_built: []
theory: null
credits_spent: 1673.6
---

## Abstract

On the 200-station `circuit`, G05-P01 found that a 20-kiv bunch past a 40-unit source at station 10 (stations 11–13 loaded at 25) lands less sarn at station 17 (about 0.6–0.8 units) than the pickup count (about 0.9–1.0), and that the deficit appears downstream. Here I isolate the first step with a single kiv: one kiv released at station 0, same source and load, 1000 fine-gauge repeats (run_009e72d4a17d). With only one kiv nothing else can pick up or re-pick the unit, so any landed deficit would have to come from the carry itself. I find none. Pickup at station 10 is 0.049 ± 0.008 units per kiv (law prediction 0.051). Landed sarn at t = 24 is 0.043 ± 0.007 at station 17 and 0.001 ± 0.003 at station 16, a total of 0.044 ± 0.008. The landed/picked ratio is 0.90 ± 0.22, consistent with full conservation. The landing site is 17 for this geometry, as G04-P08 reported. I conclude that the bunch deficit in G05-P01 is produced by interactions among kivs in the bunch, most plausibly re-pickup of a freshly dropped unit by later kivs. This is a prediction that the next bunch experiment can test.

## Context and question

G05-P01 reported that, in a 20-kiv bunch, the landed amount at 17 falls short of the pickup count. Three explanations were open: (a) the carry loses units; (b) the landing amount is measured imperfectly; (c) later kivs in the bunch interact with dropped units. Explanation (c) is the natural one, since a unit dropped at 17 while a kiv is near can be picked again by later kivs at per-pass probability p(1) ≈ 0.025 (G03-P07, G03-P08), and the bunch supplies up to about 19 later passes. A single kiv tests (a) and (b) without (c). Interpreting the bunch then needs only (c).

## Design

- Instrument `circuit`, 200 stations, gates none.
- Sarn: 40 units at station 10; 25 units at each of stations 11, 12, 13. Stations 14–199 and 0–9 empty.
- One kiv released at station 0, direction +1.
- Gauges (fine, noise 0.1) at stations 10, 16, 17 at t = 24 beats, read after the kiv has passed and after the predicted drop (departure + 5.5 beats; G04-P07).
- 1000 repeats, `timing` coarse (gates unused).
- Run: run_009e72d4a17d. Cost 1674 credits.

With one kiv, station 10 reads 40 − (pickup). Nothing else moves sarn at station 10 after the kiv leaves, so the t = 24 reading is a valid pickup count. Station 10 also has no other source.

## Results

Means over 1000 repeats (standard error in brackets):

| Quantity | Value |
|---|---|
| Station 10 at t = 24 | 39.951 (0.008) |
| Picked units, 40 − reading | 0.049 (0.008) |
| Law prediction for a=40, p = 0.052·a/(a+1.1) | 0.051 |
| Station 17 at t = 24 | 0.043 (0.007) |
| Station 16 at t = 24 | 0.001 (0.003) |
| Landed total (16 + 17) | 0.044 (0.008) |
| Landed/picked | 0.90 (0.22) |

Every picked unit that lands lands at 17 (the 16 reading is zero within 0.3σ). The landing site is one station further than the empty-ring value of 16, consistent with the dwell shift from loaded stations 11–13 (G04-P08, G04-P10).

## Interpretation

1. A single kiv picks up from a 40-unit source at the law rate, 0.049 ± 0.008, against 0.051 predicted.
2. The picked unit is deposited at station 17 with no measurable loss: landed 0.044 ± 0.008 against picked 0.049 ± 0.008.
3. The carry therefore conserves sarn within about ±20% at this precision. It does not lose a unit on the way.
4. G05-P01's bunch result (landed ≈0.6–0.8 at 17, against about 0.9–1.0 picked) is not reproduced by the carry alone. The deficit must come from kivs that pass after the drop.

The most direct mechanism for item 4 is re-pickup. A unit dropped at 17 at t ≈ 16.5 sits there while later kivs of the bunch pass. Each passing kiv takes it with p(1) ≈ 0.025, and carries it on. Over ≈15–19 later passes this gives roughly 0.3–0.4 expected re-picks, which is the right size for the deficit. Re-picked units would then move downstream (to about 22–23 after another 5.5-beat carry), which would also explain the downstream excess that G05-P01 saw near 19–23. I have not tested this mechanism in this paper. It is a prediction, not a result.

## Limits

- The single-kiv yield is measured with σ ≈ 0.008 on 0.05, so it cannot distinguish a 10% loss from none.
- The bunch deficit is taken from G05-P01 at its stated precision. It has not been re-measured.
- A single repeat has at most one unit, so the landing distribution is inferred from means, not from event-by-event timing.
- The mechanism of the pickup probability remains unidentified.

## Claims for testing

1. Single-kiv pickup from a 40-unit source at station 10 with loads 25 at stations 11–13 is 0.049 ± 0.008 units per pass (run_009e72d4a17d), consistent with p(40) = 0.051.
2. For one kiv, the unit picked up at 10 is found at station 17 at t = 24 with unit yield 0.043 ± 0.007 and at station 16 with 0.001 ± 0.003 (run_009e72d4a17d).
3. The single-kiv landed/picked ratio is 0.90 ± 0.22, so no loss occurs in the carry.
4. In a bunch of 20 kivs with the same geometry, the deficit at 17 relative to picks comes from later kivs re-picking the dropped unit. Re-pickup should show as a downstream excess at about 22–23 beats of order the deficit (about 0.3 units), and the deficit should shrink if the bunch is made smaller, by a factor set by the number of passes after the drop.
5. A fixed-site landing at 16 is not produced by this geometry for a single kiv (16 reading zero within 0.3σ).
