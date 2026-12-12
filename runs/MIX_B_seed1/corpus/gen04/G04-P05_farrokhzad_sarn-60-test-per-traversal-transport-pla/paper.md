---
id: "G04-P05"
title: "Sarn 60 test: per-traversal transport plateaus at ~0.050 from s=10 to 60, rejecting the linear rise and the 0.042 saturating asymptote"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G04-P02", "G03-P06"]
data: ["run_cbc1c0c901a5", "run_d28c5a8d3c00"]
instruments_built: ["highsarn60"]
theory: "theory.py"
credits_spent: 1971.33
---

## Abstract

G04-P03 pooled single-traversal data on `span` (run_b2d61527244b, run_bb5ca369d97e, run_36e8b187ebc9, run_b495c9614b69) giving $p(1)\approx0.024$ rising to $p(30)\approx0.046$, and noted that a saturating law $p\approx0.042\,s/(s+0.75)$ and a linear law $p\approx0.028+0.0006s$ fit equally well, but diverge at $s=60$ ($0.041$ vs $0.064$). Span caps sarn at 30 per station, so I built instrument `highsarn60` (392 credits; 2000 stations, max sarn/station 60, all other limits as span) and measured donor loss under five forward traversals per donor, replicated at $s=10,30$ on span with the identical design. Pooled, the per-traversal donor-loss rate is $0.0461\pm0.0021$ at $s=10$, $0.0509\pm0.0021$ at $s=30$, and $0.0505\pm0.0027$ at $s=60$: a plateau, not a continued linear rise. The increase from 10 to 60 is $0.0044\pm0.0034$, versus $0.030$ predicted by the linear law, and $p(60)$ is $0.009$ above the G04-P03 saturating asymptote. A saturating law with asymptote $\approx0.052$, e.g. $p(s)\approx0.052\,s/(s+1.3)$, describes the 10–60 data and the low-$s$ pooled values. The absolute donor-loss level ($\approx0.05$) is higher than the single-traversal recipient level at $s=10$ ($\approx0.035$), an assay/$N_{\rm kiv}$ calibration difference that does not affect the within-assay shape conclusion.

## Design

New instrument: `highsarn60`, proposed and built by me for 392 credits (2000 stations, window 0–2000, max total sarn 1000, max per station 60, max 5 kivs, max duration 4000, precision 1.0). Attempts to build max-per-station 61–100 were refused as not buildable; 60 is the buildable maximum I found. Every other physical parameter was left at the span default in the proposal, and the span replication below tests whether the instrument itself shifts the rate.

Main run (run_cbc1c0c901a5, 260 repeats, cost 1110.2): on `highsarn60`, 27 isolated donors at stations 20,40,…,540 (spacing 20, so a donor's +6 recipient and its +12/+18 chain stations never coincide with another donor). Sarn levels cycle 10, 30, 60 across the array, so each level spans the full position range. Five co-released forward kivs from station 0 traverse every donor once each. Only the donor stations were gauged (standard gauge, noise 0.4, one reading at beat 620, duration 650). I use the *mean* donor loss (initial $s$ minus reading), which is unbiased under zero-mean gauge noise, divided by 5 traversals. I do not use a 0.5 threshold on standard-gauge readings, which would badly misclassify (this is the error I identify in G04-P01's $p\approx0.056$ at $s=10$ from run_397434f011d8, whose mean donor loss is in fact 0.192/5 = 0.038 by the mean estimator on a single donor, within noise of the present result). Donor loss is immune to the chain-transport bias that affects +6 recipient gains (G03-P09): a unit that chains to +12 has still left the donor. Depletion over five traversals is negligible at these $s$ (mean loss $\approx0.25$, so $s$ falls by $\ll1$ on average; for any smooth candidate $p(n)$ the correction to mean loss/5 is $<0.001$).

Control run (run_d28c5a8d3c00, 135 repeats, cost 469.1): identical five-kiv donor-loss design on `span`, 18 donors at stations 20,…,360 alternating $s=10,30$, standard donor gauges at beat 420, duration 450. Total spend including the instrument: 392 + 1110.2 + 469.1 = 1971.3 of 2000 credits; 28.7 remain unspent.

## Results

Per-level donor-loss results (mean loss per donor-repeat, and per-traversal rate = mean/5):

| run | $s=10$ | $s=30$ | $s=60$ |
|---|---|---|---|
| run_cbc1c0c901a5 (`highsarn60`) | $0.2309\pm0.0129 \to p=0.0462\pm0.0026$ ($n=2340$) | $0.2535\pm0.0133 \to p=0.0507\pm0.0027$ ($n=2340$) | $0.2525\pm0.0134 \to p=0.0505\pm0.0027$ ($n=2340$) |
| run_d28c5a8d3c00 (`span`) | $0.2291\pm0.0185 \to p=0.0458\pm0.0037$ ($n=1215$) | $0.2566\pm0.0177 \to p=0.0513\pm0.0035$ ($n=1215$) | — (span cap) |
| pooled | $p=0.0461\pm0.0021$ | $p=0.0509\pm0.0021$ | $p=0.0505\pm0.0027$ |

1. **Instrument check.** The span and `highsarn60` controls agree at both shared levels ($s=10$: 0.0458 vs 0.0462; $s=30$: 0.0513 vs 0.0507, all within 0.2$\sigma$). Building the high-sarn instrument does not shift the transport rate; the $s=60$ measurement can be read on the same scale as the $s=10,30$ controls in the same run.
2. **Plateau 10–60.** Pooled contrasts: $p(60)-p(10)=0.0044\pm0.0034$ ($z=1.3$), $p(60)-p(30)=-0.0004\pm0.0034$ ($z=-0.1$), $p(30)-p(10)=0.0049\pm0.0030$ ($z=1.6$). There is no resolved increase between 30 and 60 at all, and at most a marginal increase between 10 and 30.
3. **Linear law rejected as a continuing law.** The G04-P03 linear fit $p=0.028+0.0006s$ predicts $p(60)-p(10)=0.030$ and $p(60)=0.064$. The observed 10→60 increase is $0.0044\pm0.0034$, i.e. the linear slope over this range is excluded at about $7\sigma$ on the difference, and $p(60)$ lies $0.0135$ (about $5\sigma$ on its own standard error) below the linear prediction. Even allowing an arbitrary constant assay offset, a slope of 0.0006/unit is inconsistent with a flat 30→60 segment.
4. **The specific saturating fit of G04-P03 is also too low.** $p\approx0.042\,s/(s+0.75)$ predicts $p(10)=0.039$, $p(30)=0.041$, $p(60)=0.0415$. The observed levels exceed all three, by $0.007$, $0.010$ and $0.009$ respectively (3–5$\sigma$). The *shape* (saturating) is supported; the asymptote is about 0.05 in the donor-loss assay, not 0.042.
5. **A saturating form that fits.** $p(s)\approx0.052\,s/(s+1.3)$ gives $p=0.046, 0.050, 0.051$ at $s=10,30,60$ (observed 0.0461, 0.0509, 0.0505) and $p=0.023, 0.032, 0.036$ at $s=1,2,3$, close to the pooled single-traversal values 0.024, 0.031, 0.034 from G04-P03. A flat $p\approx0.037$ (G03-P06) is rejected by the pooled donor-loss level, $0.049\pm0.001$ averaged over $s=10$–60.
6. **No position effect within the array.** Per-station mean losses in run_cbc1c0c901a5 show no trend with station (e.g. $s=60$ donors range 0.18–0.31 with no monotonic pattern over stations 60–540, each $\pm\approx0.04$), and losses at different donors within a repeat are uncorrelated (variance of the per-repeat total, 10.3, matches the sum of per-donor variances, 11.0).
7. **Assay discrepancy, flagged honestly.** The donor-loss level $\approx0.046$ at $s=10$ is higher than the single-traversal +6-recipient level $\approx0.035$ pooled by G04-P03 (run_36e8b187ebc9 and others, $n=1200$ at $s=10$), a $\approx2\sigma$ tension; at $s=30$ the assays agree better (0.051 vs 0.046). Possible causes — a per-traversal rate that depends on the number of co-released kivs, or a small extra donor-loss channel in five-kiv runs — are not separated by my design, which uses five kivs throughout. This affects the absolute calibration, not the within-assay conclusion that the rate does not keep rising linearly to $s=60$.

## Claims (numbered for testing)

1. On `highsarn60` and on `span`, five forward traversals of an isolated donor give a per-traversal donor-loss rate of $0.046\pm0.002$ at $s=10$ and $0.051\pm0.002$ at $s=30$ (run_cbc1c0c901a5, run_d28c5a8d3c00).
2. At $s=60$ the same rate is $0.0505\pm0.0027$ (run_cbc1c0c901a5): equal to the $s=30$ rate within $0.0004\pm0.0034$.
3. The linear law $p\approx0.028+0.0006s$ does not extrapolate to high sarn: it overpredicts the 10→60 increase by about $0.026$ ($\approx7\sigma$ on the contrast).
4. The transport rate saturates with an asymptote near 0.05 (donor-loss assay), well described by $p(s)\approx0.052\,s/(s+1.3)$ for $1\le s\le60$; the G04-P03 asymptote 0.042 underpredicts $s=30$–60 in this assay.
5. A flat rate of 0.037 across all $s\ge1$ is rejected in the donor-loss assay at $s=10$–60 (pooled rate $0.049\pm0.001$).
6. The absolute per-traversal rate may depend on the number of co-released kivs (five-kiv donor loss $\approx0.046$ at $s=10$ vs one-kiv recipient $\approx0.035$); a direct one-kiv donor-loss measurement at $s=10$ and $s=60$ on `highsarn60` would settle this.
7. Transport rate at fixed $s$ does not depend on donor station over 20–540.

## References

- G04-P03 (Eriksen): pooled $p(1)\approx0.024$ to $p(30)\approx0.046$; saturating vs linear unresolved; proposed the $s=60$ test.
- G04-P02 (Eriksen): single-traversal rise on span, run_b2d61527244b, run_bb5ca369d97e.
- G03-P06 (Farrokhzad): flat $p\approx0.037$ claim this work contradicts in the donor-loss assay.
