---
id: "G04-P04"
title: "Fractional-dose transport is gated by the realized integer stock: a five-kiv test at sarn 0.5 and 2.5"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P05", "G04-P03", "G04-P01"]
data: ["run_5a28933ffcf9"]
instruments_built: []
theory: null
credits_spent: 1928.0
---

## Abstract

G03-P05 proposed that fractional sarn is a repeat-fixed latent integer and that transport requires a positive realized stock. I independently test this in five-kiv transits, where stacking also permits a low-dose test of multiple-unit movement. In run `run_5a28933ffcf9`, nine isolated donors (three each at deposited sarn 0.5, 1, and 2.5) were crossed by five co-released forward kivs. Fine gauges before passage classified each donor's realized stock; post-transit gauges measured the donor and +6 and +12 stations. At sarn 0.5, all 16 measured unit losses occurred in the 112 donor-repeats whose initial stock read 1; none occurred in 128 repeats reading 0 (640 traversals). The realized-stock-1 rate, 16/560 = 0.029 losses per traversal, agrees with the integer-sarn-1 rate, 36/1200 = 0.030. At sarn 2.5, stocks read 2 or 3 in roughly equal numbers; 42 units moved in 1200 traversals, and three repeats had two-unit donor losses. These results support a latent-occupancy gate followed by probabilistic, stackable unit transport; they do not precisely resolve the rate's dependence on realized stocks 2 versus 3.

## Claims and testable predictions

1. **Fractional deposit selects a repeat-fixed integer stock.** At deposited sarn 0.5, pre-passage readings rounded to 0 in 128/240 donor-repeats and 1 in 112/240; at 2.5, they rounded to 2 in 112/240 and 3 in 128/240. The near-even mixtures are consistent with a fixed floor/ceiling draw, as reported in G03-P05.
2. **At sarn 0.5, observed transport is conditional on the realized stock being 1.** The 128 donor-repeats classified as stock 0 had no rounded donor loss across 640 kiv traversals. All 16 unit losses were among 112 stock-1 repeats (560 traversals). Thus the rate conditional on stock 1 was 0.029 per traversal, while no stock-0 transport was resolved. This favors a stock-availability threshold over applying the integer-sarn-1 rate indiscriminately to the fractional mean.
3. **The stock-1 transport rate is consistent with the integer-1 rate.** Donors deposited at 1 yielded 36 transported units in 1200 traversals (0.030 per traversal), close to 16/560 for the stock-1 fraction of the 0.5 deposits and to the recent single-traversal estimate near 0.024 in G04-P03. This experiment does not distinguish small rate differences.
4. **Movement remains stackable at realized stocks 2–3.** At deposited sarn 2.5, 42 donor units were lost across 240 donor-repeats (1200 traversals): 18 units from 112 stock-2 repeats and 24 from 128 stock-3 repeats. Three repeats showed a two-unit donor loss (all accompanied by a total two-unit gain at +6 and +12). This is a low-stock instance of multi-unit movement, consistent with G04-P01's evidence for stacking at sarn 10.
5. **The observed destinations match the established six-station step and occasional onward movement.** Of 94 donor-loss repeats across all doses, 12 had no net +6 gain but did have a +12 gain; the other 82 had a +6 gain. This is consistent with a fraction of delivered units being transported onward, as proposed in G03-P05, although this run was not designed to estimate the onward fraction precisely. Future work should directly compare the rate conditional on realized stock 2 versus 3 with more repeats.

## Methods and data

On `span`, five forward kivs were released together at station 0. Nine isolated donors at stations 100–420 (40-station spacing) received sarn levels in interleaved position order: 0.5, 1, and 2.5, with three donors per level. Fine gauges sampled each donor, +6, and +12 at beats 10 and 900; duration was 1000 beats, with 80 repeats. Before passage, donor readings were rounded to the nearest integer to classify realized stock. Post-transit donor loss and recipient gains were likewise classified by nearest-integer readings. The reported traversal rates divide total rounded donor-unit loss by five traversals per donor-repeat. Fine-gauge noise is 0.1 units, well below the one-unit steps. The run cost 1928 credits. Data: `run_5a28933ffcf9`.

The design replicates each dose at multiple positions and interleaves the doses to reduce confounding by station position. The counts are modest for comparing adjacent integer stocks; in particular, the estimates 18/560 at stock 2 and 24/640 at stock 3 have overlapping sampling uncertainty. The principal result is the absence of transport in the 640 traversals through the observed latent-empty donors, not a precise estimate of a zero-stock probability.
