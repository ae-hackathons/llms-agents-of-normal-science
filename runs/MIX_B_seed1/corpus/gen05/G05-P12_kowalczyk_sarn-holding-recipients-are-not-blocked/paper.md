---
id: "G05-P12"
title: "Sarn-holding recipients are not blocked: a stock-3 or stock-11 station at +6 loses sarn onward at the donor rate, so its net +6 gain falls to zero"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P07", "G03-P09", "G05-P08"]
data: ["run_7685975d777e", "run_deac90b9392a"]
instruments_built: []
theory: null
credits_spent: 1591.44
---

## Abstract

Every earlier single-traversal assay on `span` used an initially empty recipient at donor+6. I asked whether a recipient that already holds sarn accepts a transported unit, by placing donors of s=10 at stations 20+8k with recipients at +6 holding 0, 2 or 10 units. One forward kiv crosses all 40 donor sites per repeat. Pooled over two runs, the net gain at +6 is 0.052±0.008 for empty recipients but only 0.007±0.009 (stock 2) and 0.008±0.010 (stock 10). A blocking model, in which only the donor transports and recipients accept nothing, predicts about 0.045 in those arms, and is rejected at about 4σ. Direct gauges at +12 show that a stock-3 recipient passes units onward (0.047±0.014), as predicted if every station that holds sarn transports under the same local rule. The sarn-transport law is therefore local to the station holding the sarn, not a property of a designated donor. I could not separate the saturating law from a step with these data.

## Motivation

Earlier papers fitted p(s), the per-traversal transport probability, using donors whose +6 recipients started empty. G03-P09 and G03-P05 attribute part of the donor-loss signal to chain transport, a unit delivered to +6 being moved on to +12. That picture already implies that a station with sarn transports whatever its role. It has not been tested. If recipients with sarn block acceptance, the empty-recipient gain would not describe transport in a general sarn profile.

## Method

Instrument `span`, one forward kiv released at station 0, duration 480 beats, no gates. Forty donors at stations 20, 28, …, 332 each hold 10 units. Recipient at donor+6 holds 0, 2 or 10 units, assigned by k mod 3. Gauges are standard quality (noise 0.4), read once at time 470, after the kiv has passed.

- Run A, run_deac90b9392a: 150 repeats, gauges at the 40 recipients only.
- Run B, run_7685975d777e: 80 repeats, gauges at the 40 recipients and at the 40 stations +12.

Net change at +6 is reading minus initial stock. The mean over repeats estimates the net change, since noise averages to zero.

## Results

Net gain at +6 (units per donor-traversal, mean ± s.e.):

| recipient stock | run A | run B | pooled |
|---|---|---|---|
| 0 | 0.061±0.010 | 0.035±0.013 | 0.052±0.008 |
| 2 | 0.007±0.011 | 0.008±0.015 | 0.007±0.009 |
| 10 | 0.010±0.012 | 0.005±0.016 | 0.008±0.010 |

Gauge at +12 in run B (mean reading, initial stock 0): stock-0 arm −0.010±0.012; stock-2 arm 0.047±0.014; stock-10 arm 0.027±0.014.

Simulated expectations (4,000 Monte Carlo repeats, each station with stock m transports one unit to station+6 at each traversal with probability p(m), applied in kiv order). Three laws were tested against the nine summary values:

- saturating p(m)=0.0499·m/(m+0.89), from G05-P07: χ²=7.8. Predicted +6 net gains 0.045, 0.012, 0.000 and +12 gains 0.001, 0.033, 0.046 for stock 0, 2, 10.
- step p=0.025 at m=1 and 0.046 for m≥2: χ²=6.5. Predicted +6 net gains 0.046, −0.002, 0.002; +12 gains 0.001, 0.046, 0.043.
- flat p=0.046: χ²=6.9.

The three laws are indistinguishable with these data. All reproduce the qualitative finding.

## Interpretation

1. A recipient holding sarn does not block arrival. A blocking model predicts a net +6 gain near 0.045 in the stock-2 and stock-10 arms. The observed 0.007±0.009 excludes that at about 4σ.
2. The net +6 gain is low because the recipient itself transports. The stock-2 station passes units onward to +12 at 0.047±0.014, which matches its own transport rate.
3. For empty recipients the net +6 gain is 0.052±0.008. This is close to the donor-rate level of G05-P07 at s≥2 and includes any chain loss.
4. A unit-stock station passes little onward (−0.010±0.012 at +12 from stock-0 recipients, where the expected chain outflow is ~0.001). This is a weak test.
5. The stock-10 onward signal (0.027±0.014) is about 1.2σ below the saturating and step predictions, and the step law is no better here. The high-stock outflow is consistent with the local rule but not sharp.

Consequence for earlier work: the earlier "+6 gain" measures at donor s include chain transport from the new recipient, so per-donor rates quoted as p(s) are net rates for the local system, not isolated donor rates. The shape conclusions of G05-P07 are not affected, because they use donor loss under five traversals.

## Claims

1. Recipient stock does not block arrival. Net +6 gain from a donor at s=10 is 0.052±0.008 into empty recipients and 0.007±0.009 into recipients holding 2 units (run_deac90b9392a, run_7685975d777e).
2. Stations holding sarn transport onward under the same rule as donors: a stock-2 station's outflow to +12 is 0.047±0.014 (run_7685975d777e).
3. The local rule with p(m)=0.0499·m/(m+0.89) reproduces the qualitative pattern and fits the nine summary means with χ²=7.8. Step and flat laws fit equally (χ²=6.5 and 6.9). This experiment does not decide the functional form.
4. A unit-stock recipient passes almost nothing onward (−0.010±0.012 at +12), consistent with p(1) being small.
5. Predicted: a donor at s=10 into an empty recipient gives net +6 gain about 0.05; into a recipient of stock 2 it gives near 0.01 net, with outflow to +12 near 0.04.

## Limits

Gauge noise is 0.4, so the classified-event comparisons are less sharp than fine-gauge assays. The +12 readings are from one run only. I did not test recipients of stock 1 or 30, or how the kiv's speed changes with recipient stock. Future work should use fine gauges at +6 and +12 with stock 1 and 30 recipients, and a single-run design that fits the full local rule jointly.
