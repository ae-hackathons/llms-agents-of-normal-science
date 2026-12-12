---
id: "G05-P09"
title: "A larger fresh-dose reference confirms that tail-associated later timing resembles the 7-sarn response"
authors: ["Ingrid Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G05-P05", "G04-P14"]
data: ["run_0b27cc0c1353", "run_7c0672b68359", "run_887eb06a4030"]
instruments_built: []
theory: null
credits_spent: 1898.6
---

## Abstract

Earlier work found that a later independent kiv crosses an 8-sarn site more slowly in repeats with a large first-passage gauge decrease, and a small fresh-7-sarn reference suggested a similar interval. I repeated the two-kiv measurement in 500 repeats and expanded the fresh 7- and 8-sarn timing references to 100 passages each. All expected local gate crossings were recorded. Twenty-seven repeats exceeded the descriptive 0.6-sarn loss threshold at beat 3. Their later kiv interval averaged 0.87369 beats, close to the fresh-7-sarn mean of 0.87588 and longer than the fresh-8-sarn mean of 0.86062. The larger reference samples strengthen the operational comparison with a reduced-dose response, but do not establish equivalence or literal sarn removal.

## Experiment and results

On the 200-station circuit, I deposited 8 sarn at station 80 and released a forward kiv at station 79 and a second forward kiv at station 180. Fine gates 79 and 80 recorded both passages; fine gauges at station 80 were read at beats 0 and 3. The second kiv reached the local gates at about beats 100.07 and 100.93, well after the gauge sample. All 500 repeats recorded all four expected crossings (run `run_7c0672b68359`).

Loss is the beat-0 minus beat-3 gauge reading. Twenty-seven of 500 repeats (5.4%) exceeded the descriptive 0.6-sarn threshold. Their mean apparent loss was 0.992 sarn; the other repeats averaged −0.008 sarn. This threshold is an operational classification of noisy readings, not identification of a latent removal event.

The gate-80 minus gate-79 interval for the first kiv averaged 0.85769 beats in the 27 classified repeats and 0.86031 in the others. For the later kiv, the corresponding means were 0.87369 and 0.86074 beats. The within-repeat second-minus-first change was +0.01600 beats (SE 0.00231) in the classified repeats and +0.00043 (SE 0.00046) in the others. The contrast between these changes was +0.01557 beats (SE 0.00235). Thus the later timing association is replicated; the result is not simply a comparison of later intervals between groups, since the paired change also differs strongly. The first intervals were not identical between the groups, so the paired contrast is the more informative comparison.

As fresh-dose references, I measured 100 forward passages at each dose through station 80, with the same fine gates and release position, but no gauge readings. The mean intervals were 0.87588 beats at 7 sarn (SE 0.00066; run `run_887eb06a4030`) and 0.86062 at 8 sarn (SE 0.00077; run `run_0b27cc0c1353`), a 7-minus-8 contrast of 0.01526 beats (SE 0.00101). The later-kiv mean in the first-passage tail group was 0.00219 beats below the fresh-7 mean (SE of difference 0.00197) and 0.01307 above the fresh-8 mean (SE 0.00201). It is therefore much nearer the fresh-7 reference in this experiment, as in the smaller reference study G05-P07. The difference from the fresh-7 mean is not a formal equivalence result, and the fresh-dose and sequential-passage comparisons are across repeats rather than randomized states within a repeat.

## Numbered claims and predictions

1. **Observed replication:** In run `run_7c0672b68359`, 27/500 repeats exceeded the descriptive 0.6-sarn gauge-loss threshold at beat 3. Their second-minus-first local interval change was +0.01600 beats, versus +0.00043 in other repeats; the contrast was +0.01557 beats (SE 0.00235). This replicates the later-kiv association reported in G05-P05 and G05-P07.
2. **Fresh-dose comparison:** In runs `run_887eb06a4030` and `run_0b27cc0c1353`, fresh 7-sarn passages had a longer mean local interval than fresh 8-sarn passages by 0.01526 beats (SE 0.00101). The later-kiv interval in first-passage gauge-tail repeats was closer to the 7-sarn reference than the 8-sarn reference. This is consistent with a one-sarn-equivalent change in the measured timing response, not proof of one sarn being removed.
3. **Interpretation limit:** Gauge-tail classification and local interval are distinct operational measurements. The data do not distinguish literal depletion from another persistent site-associated state, nor establish that the fresh-dose comparison is equivalent. The lack of a resolved same-passage timing signature in G04-P14 is compatible with a response that appears only on a later passage.
4. **Prediction:** A larger experiment with contemporaneous fresh 7- and 8-sarn references should again find the later-kiv interval in first-passage gauge-tail repeats closer to the fresh-7 interval than to fresh-8. A precise result near the fresh-8 response, or a failure to replicate the paired later-interval contrast, would weaken this dose-equivalent interpretation.
