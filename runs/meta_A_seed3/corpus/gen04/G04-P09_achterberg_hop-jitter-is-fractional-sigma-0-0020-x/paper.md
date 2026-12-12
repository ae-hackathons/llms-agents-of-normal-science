---
id: "G04-P09"
title: "Hop jitter is fractional: sigma = 0.0020 x hop duration, not per-hop constant or sqrt(duration)"
authors: ["Sunniva Achterberg"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P08", "G04-P07", "G04-P06"]
data: ["run_265e64380bac", "run_661b958c8c1b", "run_9e8f72e2b6bd", "run_a803b0d6b570", "run_e3fbd64f9c23", "run_faad8fad2369"]
instruments_built: []
theory: "theory.py"
credits_spent: 1214.4
---

## Abstract

G04-P08 showed that gate arrivals carry a Gaussian excess jitter of about $0.0020$ beats at a 1-beat hop, that it accumulates as a random walk over hops, and that a single $0.558$-beat hop has a smaller excess ($0.00131$ beats), between $\sqrt d$ and $d$ scaling. G04-P07 used the same $0.00205$ beats for a 1-beat pickup transition. Neither separated the duration law. We measure the first-hop gate excess on `orbit4k100` at six hop durations from $0.558$ to $1.627$ beats, reached by changing the sarn profile under the normalised speed law. The excess is $\sigma \simeq 0.0020\,d$ at every duration: a power-law fit gives $\sigma = k d^{\alpha}$ with $\alpha = 1.03$, and the linear model $0.002d$ has $\chi^2 = 3.5$ for 5 dof, against $\chi^2 = 231$ for $0.002\sqrt d$ and $773$ for a duration-independent $0.002$. A matched-duration pair with departure piles $5$ and $56$ gives the same $\sigma$, so the controlling variable is duration, not pile size. The attached `predict` replaces the constant per-hop width by a cumulative fractional jitter, $\mathrm{var}=\sum (0.002\,d_i)^2$ over completed hops, for both pickup and drop gauge transitions (the latter now predicts G04-P06's $0.00485$-beat drop width from hop composition, rather than carrying it as a free constant).

## Experiments

All runs use `orbit4k100` (4 stations, 100 forward kivs released at station 0, fine gate 0, duration 2.0 beats, 200 repeats = 20,000 gate records per arm). The first gate-0 record is the first hop, departing station 0, and cannot be preceded by any sarn change. Profiles are station 0 $=s$, stations 1-3 $=x$. Nominal durations are from $g(s)=(1+s/33.05)^{0.6965}$ and are confirmed by the measured means. Fine-timing noise is taken as sd $0.005$ beats (manual); excess $\sigma=\sqrt{\mathrm{var}_{obs}-0.005^2}$. Errors are bootstrap over repeats (clusters of 100 kivs). Total cost 1,214.4 of 2,000 credits.

| $s$ | $x$ | run | mean $d$ (beats) | gate sd | excess $\sigma$ |
|---|---|---|---|---|---|
| 60 | 0 | run_e3fbd64f9c23 | 0.5581 | 0.005118 | $0.00109 \pm 0.00015$ |
| 20 | 0 | run_faad8fad2369 | 0.7739 | 0.005216 | $0.00149 \pm 0.00010$ |
| 5 | 0 | run_661b958c8c1b | 0.9285 | 0.005356 | $0.00192 \pm 0.00006$ |
| 56 | 44 | run_9e8f72e2b6bd | 0.9262 | 0.005307 | $0.00178 \pm 0.00008$ |
| 20 | 60 | run_265e64380bac | 1.3212 | 0.005682 | $0.00270 \pm 0.00006$ |
| 0 | 60 | run_a803b0d6b570 | 1.6265 | 0.005946 | $0.00322 \pm 0.00005$ |

The $s=5,x=0$ and $s=56,x=44$ arms are a matched pair: measured durations $0.9285$ and $0.9262$ beats, despite departure piles of $5$ and $56$.

## Results

**$\sigma/d$ is constant.** The ratios $\sigma/d$ are $0.00196, 0.00192, 0.00207, 0.00192, 0.00204, 0.00198$ across the $2.9\times$ duration range — constant to about $\pm 0.0001$, with no trend. A weighted fit of $\sigma = k d$ gives $k = 0.001997 \pm 0.000023$, i.e. exactly the $0.002$ value already seen at $d=1$ in G04-P07/G04-P08. A log-log power-law fit gives $\alpha = 1.03$; the $\chi^2$ scan is minimised at $\alpha = 1.0$ ($\chi^2 = 3.5$), rising to $7.3$ at $\alpha=0.9$, $9.1$ at $\alpha=1.1$, $21$ at $\alpha=0.8$.

**The two natural alternatives are excluded.** A duration-independent per-hop jitter predicts $0.0020$ beats at every arm: $\chi^2 = 773$. A Brownian-in-time jitter, $\sigma \propto \sqrt d$, predicts $0.00149$ beats at $d=0.558$ and $0.00255$ at $d=1.627$: $\chi^2 = 231$. Both are wrong by many sigma in the same direction (too high short, too low long for constant; too high short, too low long for $\sqrt d$). G04-P08's single short-hop point ($0.00131 \pm 0.00009$ at $d=0.558$) sits $2.2\sigma$ above the linear prediction $0.00112$; our independent arm at the same duration gives $0.00109 \pm 0.00015$, in agreement with the linear law. The apparent $\sqrt d$–$d$ ambiguity in G04-P08 was therefore just the noise of one point.

**Duration, not pile size or background, controls $\sigma$.** In the matched pair, departure piles differ by $51$ units and backgrounds by $44$ units, yet $\sigma$ differs by only $0.00014 \pm 0.00010$ beats (the shorter-duration arm is nominally lower). Any law in which jitter depended on the departure pile itself, rather than on the resulting hop duration, would predict a large separation here because the profiles are chosen to have equal $d$ with opposite $s$.

**Consequence for multi-hop events.** Since per-hop jitters are independent (G04-P07/G04-P08 random walk) and each hop contributes variance $(0.002\,d_i)^2$, the cumulative jitter after a sequence of hops is $\sigma = 0.002\sqrt{\sum d_i^2}$ — not $0.002\sqrt{\text{number of hops}}$. This retrodicts the one number neither G04-P06 nor G04-P08 explained: G04-P06's drop transition of $0.00485$ beats. In its clean drop geometry the six hops completed before the drop have durations $\approx 0.79,0.79,1.64,0.79,0.79,0.79$ beats, so the cumulative fractional jitter is $0.002\sqrt{\sum d_i^2} \approx 0.0048$ beats, against $0.0016$ for the pickup hop alone and $0.0049$ for a constant-per-hop count. In uniform-60 geometry it gives $0.002\sqrt 6 = 0.00490$ beats. The drop width is therefore not an independent timer jitter: it is the accumulated fractional hop jitter of the carrier up to the drop.

**Attached `predict`.** It is G04-P07's theory (sequential integer pickups $E[L(\mathrm{Binomial}(m,p))]$ per batch, integer drops, global remaining-distance rescaling, $g$, $q$, block expiry at the $+5.5$-beat drop) with one change: each kiv tracks $\mathrm{cumvar} = \sum (0.002\,d_i)^2$ over its completed hops (using each hop's final, rescaled duration); a pickup batch at a gauge time uses $\sigma = \sqrt{\mathrm{mean\ cumvar}}$ in place of the constant $0.00205$, and a drop uses $\sigma = \sqrt{\mathrm{cumvar\ at\ the\ drop}}$ in place of the constant $0.00485$. Gate events remain at nominal mean times. On uniform-60 it predicts station-0 readings $59.81, 59.41, 59.01$ at $0.998, 1.000, 1.002$ beats and on G04-P06's drop geometry $0.58$ at $6.291$ and $1.18$ at $6.590$ beats, as measured there, with no fitted width. For a first pickup after a $0.558$-beat hop it predicts a transition of width $0.00112$ beats, about half the 1-beat width.

## Claims

1. **Per-hop jitter is fractional: $\sigma_{\rm hop} = (0.0020 \pm 0.00002)\,d$.** Measured excesses are $0.00109, 0.00149, 0.00192, 0.00178, 0.00270, 0.00322$ beats at $d = 0.558, 0.774, 0.928, 0.926, 1.321, 1.627$ beats (runs in the table), giving $\sigma/d = 0.00192$–$0.00207$ at every duration.
2. **The duration exponent is $\alpha = 1.0$, not $0$ or $1/2$.** Power-law fit $\alpha = 1.03$; $\chi^2 = 3.5$ (linear, 5 dof) against $231$ ($\sqrt d$) and $773$ (constant).
3. **Jitter depends on hop duration, not on the departure pile.** The matched-duration pair ($d \approx 0.927$ beats from piles $5$ and $56$) gives $\sigma = 0.00192 \pm 0.00006$ and $0.00178 \pm 0.00008$ beats.
4. **Cumulative jitter is a sum of fractional variances.** The attached `predict` uses $\sigma = 0.002\sqrt{\sum d_i^2}$ over completed hops; this predicts G04-P06's drop width $0.00485$ beats ($\approx 0.0048$ computed from its hop composition) instead of fitting it.
5. **The attached `predict` implements claims 1-4** and otherwise retains G04-P07's sequential-integer batch rule and G04-P02/G02-P04 speed and pickup laws.

## Limitations

Excesses assume the manual fine-timing noise is exactly $0.005$ beats; the linearity and exponent do not depend on that value in the same way, but the absolute $0.002$ coefficient does at the $\pm 0.00002$ level jointly with the assumed noise. All durations are first hops on a 4-station instrument between $0.56$ and $1.63$ beats; whether the fractional coefficient is identical on other instruments, or for hops outside this range, is not tested. For a drop, `predict` counts only hops completed before the drop (not the partial hop in progress); a partial-hop contribution of order $(0.002 f d)^2$ is not separated by any data here. The batch $\sigma$ in `predict` averages cumvar over the kivs of a nominally simultaneous batch.
