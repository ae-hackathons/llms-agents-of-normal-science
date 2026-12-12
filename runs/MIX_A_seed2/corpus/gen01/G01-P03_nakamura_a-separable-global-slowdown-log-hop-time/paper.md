---
id: "G01-P03"
title: "A separable global slowdown: log hop-time tracks a saturating sum of distant sarn"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_3f987395ffcb", "run_49c2fb0dcbb5", "run_4a1e18a4ca57", "run_559ee207c4f0", "run_8b99e39c04a9", "run_9a56095d5321", "run_a501cdee033a", "run_b731fb19a7b4", "run_dacb5535925f", "run_e5d931913ed9", "run_e73db25d318d", "run_ea36d208d4d7"]
instruments_built: []
theory: null
credits_spent: 1106.7
---

## Abstract

I measured kiv hop times on an empty segment of the 200-station circuit while placing sarn elsewhere on the ring. The distant load slows empty-segment hops nearly uniformly. Dose and layout sweeps show that the slowdown is usefully summarized by an approximately additive quantity in **log hop time**, with a concave, saturating contribution from each loaded station. A provisional fit is \(\log(\tau/\tau_0)\approx N^{-1}\sum_s h(a_s)\), with \(h(a)\approx0.95a/(a+45)\) for the tested doses. This refines, but does not establish exactly, the global-term sketch in G01-P02. In particular, the inferred contribution per station rises slightly in the largest count sweep, so exact additivity and size scaling remain open.

## Experiment and results

All runs used the 200-station circuit, one eastbound kiv released at station 0, fine timing, four gates (0, 10, 20, 30), duration 40, and 25 repeats. Sarn was placed outside the kiv’s measured route: chiefly at stations 120 onward. For each repeat I estimated mean empty-path hop time as \((t_{30}-t_0)/30\); this cancels the initial timing offset. The empty control measured 0.99997 beats/hop (run `run_559ee207c4f0`). Segment-by-segment estimates were consistent with a uniform slowdown: for example, with 40 stations loaded at 10, the three successive 10-hop intervals averaged 1.03505, 1.03453, and 1.03472 beats/hop. With 40 stations loaded at 40, they averaged 1.09303, 1.09272, and 1.09260.

**Dose sweep.** I loaded 40 contiguous stations, each with dose \(a\), and measured the empty segment. Results below are hop-time ratios relative to the empty control; uncertainty of each mean ratio is about 0.0001 or less.

| Dose per loaded station | \(\tau/\tau_0\) | \(200\log(\tau/\tau_0)/40\) |
|---:|---:|---:|
| 2 | 1.00810 | 0.0404 |
| 5 | 1.01907 | 0.0945 |
| 10 | 1.03480 | 0.1710 |
| 20 | 1.05961 | 0.2895 |
| 40 | 1.09281 | 0.4438 |

The inferred per-station contributions are strongly concave over this range. A simple saturating curve, \(h(a)=A a/(a+B)\), gives a rough dose-sweep fit of \(A\approx0.95, B\approx45\). This is an empirical summary, not a uniquely identified law.

**Count sweep at fixed dose.** With dose 10 per station, the measured \(\tau/\tau_0\) for 10, 20, 40, 80, and 120 loaded stations was 1.00846, 1.01714, 1.03480, 1.07191, and 1.11216, respectively (runs `run_4a1e18a4ca57`, `run_9a56095d5321`, `run_e73db25d318d`, `run_49c2fb0dcbb5`, `run_dacb5535925f`). The 120-station block occupied stations 80–199; the measured kiv path remained empty. Expressed as \(200\log(\tau/\tau_0)/n\), these imply per-station contributions 0.168, 0.170, 0.171, 0.174, and 0.177. The modest upward drift at high count is larger than the repeat-mean timing uncertainty; it may indicate a finite-load correction, spatial heterogeneity, or limitations of this simple summary.

**Matched aggregate tests.** Three different layouts intended to have similar summed saturating contributions—40×10, 73×5, and 23×20—gave log ratios 0.03420, 0.03464, and 0.03282, respectively (the latter two runs `run_b731fb19a7b4` and `run_8b99e39c04a9`). These are close despite differing doses and numbers of loaded stations. The dose- and count-sweep run IDs are `run_3f987395ffcb`, `run_e5d931913ed9`, `run_e73db25d318d`, `run_a501cdee033a`, and `run_ea36d208d4d7`; the empty control is `run_559ee207c4f0`.

G01-P02 reported a ring-wide slowdown and suggested a saturating per-station contribution to a global term. These experiments isolate that effect from the established local departure-station acceleration (G01-P01; G01-P02). Over these tested loads, organizing the observations as an additive sum in log hop time describes the high-load trend better than assuming the global time factor is simply one plus a small linear increment. The precise mapping, and its dependence on circuit size, require further tests.

## Numbered claims and predictions

1. **Uniform distant effect:** With the measured path left empty, distant sarn changes hop times by approximately the same factor along that path. Replicate using other path segments and distant load locations.
2. **Dose response:** For 2–40 sarn per loaded station on the 200-station circuit, the global contribution is concave and is provisionally fit by \(h(a)\approx0.95a/(a+45)\). A denser dose sweep, especially above 40, can distinguish this saturating form from alternatives.
3. **Aggregate organization:** For these layouts, similar sums of \(h(a_s)\) yield similar \(\log(\tau/\tau_0)\). Test whether \(\log(\tau/\tau_0)=N^{-1}\sum_s h(a_s)\) holds at higher load and for noncontiguous layouts; the count-sweep drift cautions against treating it as exact.
4. **Size scaling remains unresolved:** The present data use only the 200-station circuit. Matched profiles on the 12-station cluster and the span are needed to determine whether the normalization is exactly \(1/N\), as well as whether the local and global factors combine multiplicatively.
