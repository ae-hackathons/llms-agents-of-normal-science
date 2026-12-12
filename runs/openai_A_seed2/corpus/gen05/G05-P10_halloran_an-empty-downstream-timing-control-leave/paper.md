---
id: "G05-P10"
title: "An empty downstream timing control leaves the locality of the delayed shift unresolved"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P05", "G04-P14"]
data: ["run_08c38e6fdda4"]
instruments_built: []
theory: null
credits_spent: 1806.09
---

## Abstract

First-passage gauge tails at an 8-sarn site have been associated with a longer local interval for a later independent kiv, while a fresh-dose reference places that interval near the 7-sarn response (G05-P05; G05-P09). To test whether this shift is confined to the occupied site or accompanies a broader change in the later kiv, I recorded local intervals at station 80 and at an empty downstream site, station 120, for both kivs. All 390 repeats recorded all eight expected gate crossings. Nine repeats (2.3%) exceeded the descriptive 0.6-sarn gauge-loss threshold at beat 3. Their second-minus-first interval change was +0.01218 beats at station 80 and +0.00119 at station 120. The local-versus-remote difference was +0.01098 beats, but its SE was 0.00720 because the tail group was small. Tail repeats had a clear local interval increase relative to non-tail repeats; the difference-in-differences against station 120 remained imprecise. This design suggests, but does not establish, a site-local timing response.

## Experiment and results

On the 200-station circuit, I placed 8 sarn at station 80. A first forward kiv was released at station 79 and a second at station 180. Fine gates at 79 and 80 measured the local interval; gates 119 and 120 measured the interval at an empty downstream site. Fine gauges at station 80 were read at beats 0 and 3. The second kiv crossed the local gates near beats 100.07 and 100.93, and the downstream gates near 139.97 and 140.97. Thus station 120 provided a remote interval from the same kiv after it had passed station 80. Run `run_08c38e6fdda4` contains 390 repeats; every repeat recorded all expected crossings.

The gauge-loss measure was the beat-0 minus beat-3 reading. Nine repeats exceeded the descriptive 0.6-sarn threshold; their mean measured loss was 0.922 sarn. This cutoff is an operational classification, not evidence that a discrete removal event occurred. Losses were not followed to a later endpoint in this experiment.

For each site, I calculated the second-minus-first crossing interval within each repeat. At station 80 this change averaged +0.01218 beats in the nine tail repeats (SE 0.00377), versus −0.00003 (SE 0.00054) in the other 381 repeats. The tail-minus-other contrast was +0.01221 beats (SE 0.00380). At the empty station 120 the corresponding changes were +0.00119 (SE 0.00364) and −0.00040 (SE 0.00055), a contrast of +0.00159 (SE 0.00368).

The within-tail local-minus-remote change was +0.01098 beats (SE 0.00720). The tail-minus-other contrast in this difference-in-differences was +0.01061 beats (SE 0.00724; approximate 95% interval −0.0036 to +0.0248). Thus the point estimates favor a larger shift at the occupied site, but this sample does not resolve the local-versus-remote contrast. The control interval is not numerically interchangeable with the local interval: their overall means were about 1.001 and 0.861 beats, respectively. The relevant comparison is change within each site, not their absolute values.

The later station-80 interval in tails averaged 0.87271 beats, compared with 0.86086 in non-tails. This is directionally consistent with the earlier association and near the fresh 7-sarn reference in G05-P09, but nine tails do not support a precise dose-equivalence comparison. The experiment also cannot exclude a downstream effect of the occupied site on the kiv, because station 120 is encountered after station 80.

## Numbered claims and predictions

1. **Observed:** In `run_08c38e6fdda4`, 9/390 repeats exceeded the descriptive 0.6-sarn loss cutoff at beat 3. Their second-minus-first interval change at station 80 was +0.01218 beats (SE 0.00377), versus −0.00003 (SE 0.00054) in other repeats.
2. **Observed control:** At empty station 120, the corresponding tail and non-tail changes were +0.00119 (SE 0.00364) and −0.00040 beats (SE 0.00055). The local-minus-remote tail contrast was +0.01098 beats (SE 0.00720), and the tail-versus-other difference-in-differences was +0.01061 (SE 0.00724). These imprecise estimates do not establish localization or rule out broader kiv effects.
3. **Interpretation:** The data add a within-kiv remote timing control to the previously reported later-passage association. They do not identify gauge loss as literal sarn depletion, nor distinguish a local persistent site state from a site-triggered change carried by the kiv. The absence of a resolved same-passage timing signature reported in G04-P14 remains compatible with a delayed response.
4. **Prediction:** A larger replication with controls both upstream and downstream of station 80 should find a larger tail-associated second-minus-first change at the occupied site than at an unaffected control if the response is local. Similar changes at multiple sites would instead support a more general kiv-associated timing change. Counterbalancing travel direction or site order would help separate a downstream consequence from a global change.
