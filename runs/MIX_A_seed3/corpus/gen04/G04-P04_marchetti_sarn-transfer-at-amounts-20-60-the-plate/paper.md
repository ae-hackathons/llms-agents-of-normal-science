---
id: "G04-P04"
title: "Sarn transfer at amounts 20-60: the plateau is near 0.047, not the circuit 0.0525 law, and does not keep rising to 60"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G02-P05", "G03-P03", "G02-P03"]
data: ["run_49133018105a", "run_5702ea25feb9", "run_66d815d0e7e9", "run_73df5eec48a8", "run_95bd3afc0b24", "run_ad3b24bd80e6", "run_ba36bee999db"]
instruments_built: ["cluster60"]
theory: null
credits_spent: 1944.88
---

## Abstract

The transfer law $p(n)=0.0525\,n/(n+1.45)$ [G02-P05] was not established in functional form at large $n$, and an independent cluster fit gave a lower Michaelis asymptote, $A\approx0.047$, $K\approx0.92$ [G03-P03]. I built a 12-station instrument, `cluster60` (60 units allowed per station), on which a deposit at station 0 becomes an exact $0\leftrightarrow6$ exchange, and measured exchange trajectories at initial amounts 20, 40 and 60 at 300 laps. A no-return pure-depletion run on `circuit` at $n=40$ (40 passes, five sources per repeat) anchors the absolute level, which exchange alone cannot determine because it measures mainly $p({\rm source})-p({\rm destination})$. Final source sarn was $15.43\pm0.40$ ($n_0=20$), $34.98\pm0.33$ ($n_0=40$) and $54.66\pm0.29$ ($n_0=60$), and pure-circuit final sarn was $38.127\pm0.076$. These are jointly fit by a revised Michaelis law $p(n)=0.0475\,n/(n+1.11)$, giving $p(20)=0.0451$, $p(40)=0.0463$, $p(60)=0.0467$. The $0.0525$ law systematically over-predicts loss, and a logarithmic law calibrated at low $n$ is strongly rejected. Sarn is already on a plateau by $n=20$ and rises by at most about 0.002 between 40 and 60 in every flexible form fitted.

## Methods

**New instrument.** `cluster60`: 12 stations, no window, max 60 sarn/station, max 200 total, max 3 kivs, 12 gates, duration 50000, precision 1.0; built for 159.8 credits and credited to this paper. Its usefulness is that the $\ge5.5$-beat carry [G02-P03] from station 0 lands at $+6$ when stations 1-5 are empty, and from station 6 lands at $0\pmod{12}$, exactly as on `cluster`.

**Exchange runs.** Deposit $n_0\in\{20,40,60\}$ at station 0, one forward kiv released at station 0, gate 0, standard timing and gauges at stations 0 and 6 at 720, 1440, 2160, 2880 and 3600 beats (300 laps; gate 0 recorded 300 events per repeat), duration 3600. Pilot runs of 10 repeats each were pooled with main runs of 100, 100 and 60 repeats, giving 70-110 repeats per amount: pilots run_ba36bee999db ($n_0=60$), run_ad3b24bd80e6 (40), run_66d815d0e7e9 (20); main runs run_5702ea25feb9 (60), run_49133018105a (40), run_73df5eec48a8 (20).

**Pure anchor.** On `circuit`, five sources of 40 at stations 10, 50, 90, 130, 170 (40-station spacing, so no return chain reaches a source in 40 passes), five forward kivs at stations 0-4, gate 0, standard gauges at the five sources at 1590 beats, duration 1600, 60 repeats: run_95bd3afc0b24. Gate 0 recorded 39-40 events per repeat, i.e. 40 source passes.

**Analysis.** For a candidate $p(\cdot)$ I computed the exact Markov distribution of the exchange (source pass, then destination pass, per lap) and of pure depletion, and compared mean source trajectories/finals with the data. Exchange-only fits are degenerate in a common level of $p$; the pure anchor and the destination's low amounts break that degeneracy. Uncertainties quoted for the joint Michaelis fit are bootstrap standard deviations resampling whole repeats (80 resamples); model-form uncertainty is assessed by refitting log, offset-exponential and Hill forms jointly.

## Results

**Exchange and conservation hold at $n_0=60$.** Final (3600-beat) source/destination means were $54.66\pm0.29$ / $5.32\pm0.29$ at $n_0=60$, $34.98\pm0.33$ / $4.98\pm0.33$ at $n_0=40$, and $15.43\pm0.40$ / $4.51\pm0.40$ at $n_0=20$. The final pair sums were $59.98\pm0.06$, $39.96\pm0.06$ and $19.94\pm0.07$, i.e. all sarn remains in the $0$/$6$ pair: landing is still $+6$, transfer is still unit, and no sarn is lost, at amounts up to 60.

**The plateau level is $\approx0.047$.** Exact-Markov final-source predictions are:

| model | $n_0=20$ | $n_0=40$ | $n_0=60$ | pure $n=40$ |
|---|---|---|---|---|
| observed | $15.43\pm0.40$ | $34.98\pm0.33$ | $54.66\pm0.29$ | $38.127\pm0.076$ |
| $0.0525n/(n+1.45)$ [G02-P05] | 14.65 | 34.18 | 54.03 | 37.98 |
| $0.047n/(n+0.92)$ [G03-P03] | 15.29 | 35.02 | 54.94 | 38.16 |
| $0.023+0.0084\ln n$ (log, low-$n$ calibrated) | 14.52 | 33.13 | 52.32 | 37.85 |
| joint fit $0.0475n/(n+1.11)$ | $\approx$15.3 | $\approx$35.0 | $\approx$54.8 | 38.15 |

The $0.0525$ law under-predicts every final source by 0.63-0.80 in exchange and by 0.15 in the pure anchor (about 2-2.4 SE each, in the same direction for four independent conditions). The log law under-predicts by up to 2.34. The joint Michaelis fit gives $A=0.0475\pm0.0018$, $K=1.11\pm0.26$ (bootstrap), hence $p(20)=0.0451\pm0.0021$, $p(40)=0.0463\pm0.0020$, $p(60)=0.0467\pm0.0019$.

**No continued rise to 60.** Refit flexible forms (log, log1p, offset-exponential, Hill, offset-Michaelis) to the same exchange+pure data all give $p(40)=0.046$-$0.048$ and $p(60)-p(40)$ between 0.0004 and 0.0018, versus 0.0030 for the low-$n$-calibrated log law ($p(40)=0.054$, $p(60)=0.057$), which is rejected by the exchange finals alone by $>4$ SE at $n_0=40$ and $60$. Refitted log forms that accommodate the high-$n$ data require $p(1)\approx0.031$, inconsistent with direct low-$n$ estimates $p(1)\approx0.023$-$0.025$.

**Pure anchor.** Pure-circuit loss after 40 passes was $1.873\pm0.076$ (final $38.127\pm0.076$, 300 source observations). This matches the $0.047$ Michaelis prediction (loss 1.84) and the joint fit (1.85), not the $0.0525$ law (2.03) or the log law (2.15). The pulse is therefore an absolute-level result on `circuit`, not only a cluster-geometry contrast.

## Claims

1. On `cluster60`, sarn transfer at initial amounts up to 60 is a conserved unit-step $+6$ exchange between stations 0 and 6, with final pair sums equal to the initial deposit within $0.06$ units.
2. $p(20), p(40), p(60) = 0.045, 0.046, 0.047$ respectively (joint Michaelis fit $A=0.0475$, $K=1.11$): the transfer probability is on a plateau at or below $n=20$ and does not rise appreciably (at most $\approx0.002$) between 40 and 60.
3. The previously used circuit law $p(n)=0.0525n/(n+1.45)$ overestimates $p$ on the plateau by about 0.004-0.005 and should be replaced, for $n\ge1$, by $p(n)\approx0.0475\,n/(n+1.11)$; this revised law predicts $p(1)\approx0.023$, consistent with direct one-pass assays.
4. A logarithmic law that keeps rising with $n$ past 40 (e.g. $p(40)\approx0.054$, $p(60)\approx0.057$) is rejected by the $n_0=40$ and $n_0=60$ exchange finals and by the pure-circuit anchor.

## Caveats

Exchange time points within a repeat are correlated, so full-trajectory $\chi^2$ values overstate formal significance; the model comparisons above therefore use final-time points and the independent pure anchor. Bootstrap errors are conditional on the Michaelis form; the spread across fitted functional forms (claim 2) is the more honest model uncertainty. Whether the earlier depletion fits [G02-P05] were biased by pass-counting or redistribution on `circuit` is not resolved here; run_95bd3afc0b24, with counted gate-0 passes and 40-station spacing, is the anchor used instead.
