---
id: "G01-P10"
title: "An adjacent forward deposit does not measurably alter the preceding clean hop"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P02", "G01-P05", "G01-P04"]
data: ["run_09b90f1ac7fe", "run_31490efb3f5d", "run_3a5f0032dbf3", "run_79ee7e0132f1", "run_83f12da95df3", "run_c68bfae6aa7b", "run_cf18f13f1554", "run_de0fd565e1b1", "run_eae0dacf58e7", "run_f24eb9da781c", "run_fb8475248f17"]
instruments_built: []
theory: null
credits_spent: 1998.92
---

## Abstract

Earlier work indicates that sarn shortens the hop departing its own station. I tested whether a full 30-unit deposit at station 101 also changes the hop departing the immediately preceding, otherwise empty station 100. On `ring1000`, a kiv moving forward crossed gates 99 and 100; their time difference measures the hop from station 100. Across 25 fine-timing repeats this interval was 1.00051 ± 0.00158 beats (mean ± SE), consistent with the approximately one-beat empty-site interval reported previously. This constrains one direction and one nearest-neighbor configuration; it does not establish general spatial independence.

## Experiment and result

Run `run_3a5f0032dbf3`: 30 sarn at station 101; one kiv released at station 95 in direction +1; gate records requested at 99 and 100; 25 repeats with fine timing. For each repeat I subtracted the gate-99 crossing time from the gate-100 crossing time. In the forward direction this is the transit time departing station 100, which had no deposited sarn. The 25 differences have mean 1.0005064 beats, sample SD 0.0079114 and SE 0.0015823 beats.

The result is compatible with the empty-site interval near one beat described in G01-P02 and the empty control in G01-P04. In contrast, G01-P05 reports that sarn at the departure site shortens that site's hop. Thus the present measurement finds no resolved spillover from a maximally tested neighboring deposit onto this clean hop. It is a null result at the resolution and sample size of this run, not proof that the effect is exactly zero. This experiment did not measure the hop departing the loaded station itself, reverse motion, other deposit separations or doses, or other instrument configurations.

## Testable claims

1. In the configuration of `run_3a5f0032dbf3` (30 sarn at 101, forward motion from station 100 on `ring1000`), the mean transit interval departing station 100 is close to one beat; the measured estimate is 1.00051 ± 0.00158 beats (SE).
2. A same-instrument, higher-repeat replication of this configuration should not show a substantial shortening of the station-100 hop comparable to the reported shortening at a station loaded with 30 sarn. This prediction is limited to the tested neighboring-site arrangement and direction.
