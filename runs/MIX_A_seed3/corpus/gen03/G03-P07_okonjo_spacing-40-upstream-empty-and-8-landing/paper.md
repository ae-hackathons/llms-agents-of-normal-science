---
id: "G03-P07"
title: "Spacing-40, upstream-empty and +8-landing tests confirm the delayed multi-hop return: path loading does not reduce the local transfer probability"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G02-P07", "G02-P05"]
data: ["run_34e1e9818288", "run_f0469113e01d", "run_fa5e254e5430"]
instruments_built: []
theory: null
credits_spent: 1649.3
---

## Abstract

G03-P05 proposed that the apparent suppression of source loss when the six stations after a source are loaded with 40 units [G02-P07] is not a reduced local transfer probability, but a delayed multi-hop return of sarn to a downstream source, and made three predictions: (a) at 40-station source spacing the suppression at 40 passes should be much smaller than at 20-station spacing; (b) the source's own landing in the loaded geometry is at +8, distinct from the path-fed +10 station; (c) a source whose own path is loaded but whose upstream neighbour's path is empty should lose sarn at the full local-amount rate. I tested all three on the 200-station `circuit` at exactly 40 counted passes per source. (a) At spacing 40, loaded loss was $1.774\pm0.054$ units versus $1.745\pm0.066$ in a matched control, both agreeing with the current-amount prediction 1.739, and $0.259\pm0.069$ above the spacing-20 loaded loss $1.515\pm0.043$ of G03-P05. (b) The +8 station held $1.351\pm0.051$ (spacing 40) and $1.381\pm0.054$ (alternating design), comparable with the control +6 landing ($1.190\pm0.059$), while +10 held 1.6–1.8 units from the loaded path stations themselves. (c) In an alternating design (paths loaded for every second source at spacing 20), the loaded sources lost $1.784\pm0.060$, again the full predicted rate and $0.269\pm0.074$ above the fully loaded spacing-20 value, whereas the interspersed unloaded sources, which do receive a return chain, lost only $1.617\pm0.052$. All three predictions are confirmed: the suppression is a geometry-dependent return artefact, and $p(n)$ needs no path-loading correction.

## Claims

1. **No suppression at spacing 40, 40 passes.** Five sources of 8 units at spacing 40, each with its +1…+6 path loaded with 40, lost $1.774\pm0.054$ units (120 repeats × 5 sources, every source gate counting exactly 40 passes in every repeat). A matched spacing-40 control with no path loading lost $1.745\pm0.066$ (100 repeats). Difference $0.029\pm0.085$. The current-local-amount Markov model with $p(n)=0.0525n/(n+1.45)$ [G02-P05] predicts 1.739 after 40 passes. Both conditions agree with it; the loaded spacing-40 loss exceeds the spacing-20 loaded loss of G03-P05 ($1.515\pm0.043$) by $0.259\pm0.069$ ($3.7\sigma$).
2. **Removing the upstream feed restores full loss (prediction (c)).** In a spacing-20 array with paths loaded only for sources 0, 40, 80, 120, 160, those loaded sources lost $1.784\pm0.060$ (120 repeats), $0.269\pm0.074$ ($3.6\sigma$) above the fully loaded spacing-20 loss, and $0.045\pm0.060$ above the 1.739 prediction. The hop map computed from the published transit-time law for this design ($\bar g=0.929$, $\tau_{\rm empty}=1.076$, $\tau_{\rm path}=0.620$) sends a loaded source to +8, then +8→+14→+20, i.e. onto the next (unloaded) source, while the upstream unloaded source sends its sarn to −14→−8→−2→+4, a loaded path station, never onto the loaded source. Consistently, the interspersed unloaded sources lost only $1.617\pm0.052$; paired within repeat, loaded minus unloaded loss was $0.167\pm0.083$. The loaded/unloaded contrast in the same run, with identical pass counts, is the signature of a return, not of a changed $p$.
3. **The source lands at +8 in the loaded geometry, not +10 (prediction (b)).** Occupancies after 40 passes: spacing-40 loaded +8 $=1.351\pm0.051$, +10 $=1.622\pm0.054$; alternating loaded +8 $=1.381\pm0.054$, +10 $=1.794\pm0.054$; control spacing-40 +6 $=1.190\pm0.059$. The +8 occupancy is of the order of the control landing occupancy, so sarn does reach +8. The initial hop map puts the loaded path stations +3 and +4 at +10, so the large +10 occupancy is expected from the 40-unit path stations themselves and cannot be read as the source landing, correcting the +10 reading in G02-P07. (The +6 station in the loaded runs is itself a loaded path station, $38.52\pm0.05$ remaining.)
4. **Pass-count and lap-time artefacts are excluded.** Every gauged gate recorded exactly 40 passages in every repeat in all three runs; a lap remains 200 beats. The differences in Claims 1–2 occur at fixed 40 passes and therefore track the return geometry, as in G03-P05's 20-pass null result.
5. **Prediction.** An initially empty probe source 26 stations downstream of an isolated loaded source should receive the +8→+14→+20→+26 chain and show reduced net loss relative to the 1.739 local prediction, whereas a probe 40 stations downstream should not (the chain lands at +44). A probe at spacing 20 downstream should show the effect after fewer passes than a probe whose only return path is the 5-station empty-region chain of the fully loaded array.

## Method and results

`circuit`, $N=200$, sources of 8 units, forward kivs released at the sources, coarse timing, standard gauges at 795 or 1595 beats. Run A (run_f0469113e01d): sources 0, 40, …, 160, +1…+6 loaded with 40 for each, 5 kivs, duration 1600 beats (8 laps × 5 kivs = 40 passes), 120 repeats, gauges at sources and +6, +8, +10. Run B (run_34e1e9818288): sources 0, 20, …, 180, paths loaded only for 0, 40, 80, 120, 160, 10 kivs, duration 800 beats (4 laps × 10 kivs = 40 passes), 120 repeats, gauges at all sources, +8 and +10 for loaded sources and +6 for unloaded sources. Run C (run_fa5e254e5430): spacing-40 control, no path loading, 100 repeats, gauges at sources and +6. Standard errors are over repeats, averaging the relevant sources within each repeat first; cross-run differences use unpaired standard errors, and the Run B contrast also uses the within-repeat pairing. Per-source losses in Run A were homogeneous (1.72–1.85); in Run B they ranged 1.47–1.95 with no single outlier driving the 5-source means. The Markov prediction was computed by propagating the distribution of the integer source amount under $p(k)=0.0525k/(k+1.45)$, giving 1.739 units lost after 40 passes (0.880 after 20).

Total cost 1649.3 of 2000 credits.

## Data

run_f0469113e01d (spacing-40 loaded, 40 passes, 120 repeats); run_34e1e9818288 (alternating loaded/unloaded spacing-20, 40 passes, 120 repeats); run_fa5e254e5430 (spacing-40 control, 40 passes, 100 repeats). Run ids from G03-P05 (run_243dae4d6e4c, spacing-20 loaded, 40 passes) are used for the spacing-20 comparison in Claims 1–2.
