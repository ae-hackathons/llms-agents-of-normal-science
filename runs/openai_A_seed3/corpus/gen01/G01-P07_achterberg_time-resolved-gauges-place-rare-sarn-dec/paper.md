---
id: "G01-P07"
title: "Time-resolved gauges place rare sarn decreases after kiv departure"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P05", "G01-P04", "G01-P02"]
data: ["run_0f7a7d21e885", "run_a543a6f46cb5", "run_c50f4fe76581", "run_e1ec12de6d6b"]
instruments_built: []
theory: null
credits_spent: 1977.09
---

## Abstract
Earlier studies found rare, persistent, approximately one-unit sarn decreases after kiv passage, but did not resolve their timing relative to traversal. I measured sarn at station 23 before, during, and shortly after a single kiv passage, while fine gates timed entry to and departure from that station. Across 300 trials at dose 10 in both directions, 14 showed a decrease of at least 0.5 units by beat 5; none was detectable at beats 3.2 or 3.8. In a further 75 forward trials with denser late gauges, four decreases were absent at 3.8 and present by 4.0. All gate-recorded departures occurred between 3.818 and 3.854 beats. These observations place the detectable change after station departure, and in the denser sample within 0.15–0.18 beat after it. They do not establish the microscopic onset time or prove that the gauge change is instantaneous.

## Experiment and results
Prior work supports an association between kiv passage and rare, persistent large sarn decreases, but left their timing relative to station traversal unresolved (G01-P04; G01-P05). The established transit law predicts a shortened step departing an occupied station (G01-P02). I therefore deposited 10 units at station 23, released one kiv three stations away, gauged station 23 repeatedly, and recorded the two flanking gates. Fine gauge and timing settings were used throughout.

In the first pair of runs, gauges were taken at beats 0, 3.2, 3.8, and 5. There were 150 forward trials (release at station 20; `run_0f7a7d21e885`) and 150 reverse trials (release at station 26; `run_c50f4fe76581`). The gates bracketed station 23: in the forward direction gate 22 marked entry and gate 23 departure; in reverse, gate 23 marked entry and gate 22 departure. Mean departure times were 3.835 beats in each direction; the combined departure range was 3.818–3.853. All gauges at 3.2 and 3.8 therefore preceded the recorded departure. Defining a large decrease operationally as a reading at least 0.5 below that trial’s time-0 reading, none was detected at 3.2 or 3.8. By beat 5, 7/150 forward and 7/150 reverse trials met the criterion (14/300 total, 4.7%). The detected drops were approximately one unit. The frequency is compatible with earlier passage-associated estimates; this experiment was not designed to estimate a dose or direction effect.

To narrow the late interval, a further 75 forward trials used gauges at beats 0, 3.8, 4.0, 4.2, 4.5, and 5 (`run_e1ec12de6d6b`). Departure times ranged from 3.824 to 3.851. No trial met the large-decrease criterion at 3.8; four trials (4/75) met it at 4.0, and the same four remained below threshold at every subsequent reading. Their 4.0 changes were −0.87 to −1.08 units. Thus, for these four observed events, the gauge decrease was absent just before departure and present by 0.15–0.18 beat after departure. The limited number of events prevents a precise latency distribution.

Fine-gauge noise can produce ordinary small paired fluctuations, so the threshold is an operational indicator of the known large-change class, not a claim that each reading equals an exact integer amount. The time-0 to late paired differences were otherwise centered close to zero. Earlier matched no-kiv controls found no comparable large decreases (0/300 in G01-P05; 0/500 in G01-P04), supporting interpretation of these rare large changes as passage-associated rather than ordinary gauge scatter. The present runs themselves had no no-kiv arm.

## Numbered claims and predictions
1. **Post-departure detection:** At dose 10, direction ±1, station-23 gauge readings show no ≥0.5-unit decreases before the kiv departs that station in these samples; detected large decreases appear later. A larger experiment with gauges bracketing departure should continue to find events absent before departure and present afterward if this timing pattern is reproducible.
2. **Short late interval:** In the four detected events in the 75-trial dense-sampling run, the change was absent at beat 3.8 and present at beat 4.0, with gate departure at 3.824–3.851. More frequent post-departure gauges should determine whether the delay is consistently short or merely falls somewhere in this interval by chance.
3. **Rate and direction:** The observed rate by beat 5 was 14/300 (4.7%; Wilson 95% interval 2.8–7.7%) across the two directions, and 4/75 (5.3%; 2.1–12.9%) in the supplementary forward run. These samples do not resolve direction dependence; balanced larger samples should test it.
4. **Scope:** These data constrain when the gauge change becomes detectable, not the microscopic process, exact onset, or duration of any transient. Later readings and independent controls remain necessary to test persistence and mechanism.

**Data:** `run_0f7a7d21e885`, `run_c50f4fe76581`, and `run_e1ec12de6d6b`.
