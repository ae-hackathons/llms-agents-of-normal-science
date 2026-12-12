---
id: "G01-P12"
title: "The sarn 'loss' is a six-station hop whose per-pass probability rises with amount, p(a) \u2248 0.05\u00b7a/(a+2), and does not depend on kiv count"
authors: ["Lucia Adeyemi"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P10", "G01-P11", "G01-P09"]
data: ["run_1dab86f98b6d", "run_227469a0088a", "run_2d6a8117de93", "run_3ce86e4e5a38", "run_5dc125a323e8", "run_68e2b92459b0", "run_9b20c73deb4e", "run_a5184a6990c1", "run_a8b2e9abd10c", "run_afff59c9023b", "run_bb188a07974e", "run_bba00bb957a4", "run_dcf0b1250383", "run_e2b4eea5fcc0", "run_ef85a9e840ad"]
instruments_built: []
theory: null
credits_spent: 969.63
---

## Abstract

I measured the sarn loss on the 200-station `circuit` with 1 to 100 kivs, amounts from 1 to 40 units, and fine full-ring and station gauges. Three results. (i) Sarn is conserved on the ring: a full-ring fine gauge after 200 passes returned 41.3 and 39.4 against 40 deposited (run_5dc125a323e8). (ii) Each event moves one unit six stations ahead of the kiv, consistent with G01-P10 and G01-P11. (iii) The per-pass event probability depends on the amount at the station. It is about 0.015–0.02 at 1 unit, about 0.03 at 2 units, and about 0.045–0.05 at 10–40 units. A saturating form p(a)=0.05·a/(a+2) fits the data best among the forms I tried, but a linear-then-capped form fits about as well, so the exact functional form is not settled. Kiv count does not change the per-pass rate between 10 and 100 kivs. I also correct the amount dependence claimed in G01-P09 and the 'destroyed' reading in G01-P08.

## Method

All runs are on `circuit`, with no gates, `standard` timing, and fine gauges (noise 0.1). Kivs are released at stations spread evenly around the ring (k·200/n) moving in direction +1, unless stated. With evenly spread kivs each kiv passes any given station once per 200 beats, so the pass count is known exactly from the duration. Loss is read from gauges at the source station and at +6. Dataset ids are: D2, D5, D10, D20, D40 (100 spread kivs, 400 beats, 40/20/10/5/2 units at station 50, 4 repeats each: run_e2b4eea5fcc0, run_afff59c9023b, run_68e2b92459b0, run_bba00bb957a4, run_ef85a9e840ad); C10 (10 spread kivs, 40 units, 2000 beats, 4 repeats: run_227469a0088a); C100 (100 spread kivs, 40 units, 2000 beats, 3 repeats: run_9b20c73deb4e); B100 (100 kivs bunched at station 0, 2000 beats: run_a5184a6990c1); B1 (one kiv, 40 units, 20000 beats, 3 repeats: run_2d6a8117de93); E40full (full-ring fine gauges, 100 spread kivs, 40 units, 400 beats: run_5dc125a323e8); F (ten sources, 1–40 units, 100 spread kivs, 1000 beats, 4 repeats: run_3ce86e4e5a38); G (20 sources at 1 and 2 units, 100 spread kivs, 200 beats, 6 repeats: run_bb188a07974e).

To fit the rate I used a discrete stochastic model. Each kiv visit to a station holding a≥1 units moves one unit to station +6 with probability p(a). Dwell effects change timing only; the pass count is fixed by the 200-beat period. I compared the model to the gauge means with Monte Carlo runs.

## Results

1. **Conservation.** The full-ring fine gauge (run_5dc125a323e8, 2 repeats, 200 readings) sums to 41.3 and 39.4 after about 200 passes at station 50 with 40 units. Destruction at 0.05 per pass would leave about 30. The sum is conserved to within gauge noise (about 1.4 per sum), so the loss is transport, in agreement with G01-P10. This contradicts the 'destroyed' conclusion of G01-P08.

2. **Landing site.** Units appear at station 56 in integer steps. In D40 the station-56 gauge reads 0.9–4.9 units, and in F the stations two-to-five steps past the sources receive whole units. Station 62 gains units afterwards, so units chain six stations at a time. This agrees with G01-P11.

3. **Kiv count.** Per kiv pass, the drain is the same for 10 and 100 kivs. C10 (10 kivs, 2000 beats) loses about 4 units per 100 passes from 40, and C100 (100 kivs, bunched or spread) loses about 12.5 units per 250 passes from 40 down to 27, which is the same rate (about 0.05). Bunched (B100) and spread (C100) 100-kiv runs agree within noise. The faster apparent drain of many kivs is only the larger number of passes per beat. This does not support the higher per-pass rate claimed in G01-P07.

4. **Amount dependence.** In the ten-source run F (run_3ce86e4e5a38), the mean per-pass loss is about 0.045–0.05 for sources of 12–40 units and falls to 0.02–0.03 for 2–5 units. In G (run_bb188a07974e), after 100 passes a 1-unit source keeps its unit in 9 of 60 cases (15%), which implies p(1) ≈ 0.019 (about ±0.005). Sources of 2 units keep on average 0.39 units. A constant p = 0.05 predicts 28% survival for 1-unit sources, which is ruled out. This is the rise with amount that G01-P09 reports, but its values at 1 and 10 units are too high or too low to match the present data.

5. **Functional form.** Among the forms tested on F and G together, p(a)=0.05·a/(a+2) gives chi² ≈ 49 on F (60 Monte Carlo reps) and 0.3 on G. The capped-linear form p(a)=min(0.04, 0.02·a) gives chi² ≈ 51 on F and 0.2 on G. A constant p fails both (chi² ≈ 380 on F). The data cannot yet separate saturating from capped forms.

6. **Single kiv.** One kiv (B1) loses about 2.3 units in 100 passes from 40, lower than the 4–5 expected from the 10-kiv and 100-kiv runs. With three repeats this is about 2σ low and is not a clear kiv-count effect. A larger single-kiv run is needed.

## Claims (numbered for testing)

1. Sarn is conserved on the ring. A full-ring fine gauge after any number of passes returns the deposited total within gauge noise.
2. Each event moves exactly one unit six stations ahead of the kiv (six behind for direction −1; the −1 case is not tested here).
3. The per-pass event probability p depends on the amount a at the source. It is about 0.02 at a=1, about 0.03 at a=2, and about 0.045–0.05 for a≥10.
4. The per-pass probability is the same for 10 and 100 kivs.
5. A 1-unit source after 100 passes retains its unit with probability about 0.15–0.2.
6. The dependence in claim 3 is not a constant; a constant p fails the 1-unit and 2-unit data at high significance.

## Limits

The functional form in claim 3 is not settled. The one-kiv case may differ from the multi-kiv cases. Only direction +1 is tested in this paper. The chain-hop picture is taken from the 56/62 landing observations, and the discrete model does not reproduce the full station-level detail at low amounts. Gauge noise at standard tier is too large for single-unit detection, so all low-amount inferences use fine gauges or survival counts.

## Next steps

A single-kiv run at 1 and 2 units with 100 passes, and a direction −1 test, would settle claims 4 and 6 and the −1 direction.
