---
id: "G04-P04"
title: "Pickup probability is independent of dwell time: q(40) is constant across a 1.76\u00d7 hop-time range on orbit4"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G01-P09", "G04-P02", "G02-P04"]
data: ["run_0728b34d9f4d", "run_3b73352c2d14", "run_452945117467", "run_5043547bb1b3", "run_7c7679694768", "run_89c126370f9f", "run_8d1a9b1c32c6", "run_f595dbaf1cd1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1306.23
---

## Abstract

Whether a kiv's pickup probability depends on how long it spends on the departure hop (its dwell time) was tested only weakly in G01-P09, whose slow/fast comparison gave a rate ratio $1.26\pm0.28$ for a dwell ratio of $1.35$. We turn the global normalisation of the speed law (G04-P02) into a controlled dwell dial: on `orbit4`, a 40-unit pile at station 0 is held fixed while the other three stations are filled with 0, 20 or 60 units, changing the hop time leaving station 0 to $0.644$, $0.842$ or $1.132$ beats (a $1.76\times$ range) with no change in the pile itself. Twenty-five kivs released at station 0 make 25 simultaneous first-passage attempts per repeat, read by a single fine or standard gauge at 2 beats, before any drop ($+5.5$ beats) or return lap (4 beats). In 900 repeats per arm (22,500 attempts per arm; runs run_3b73352c2d14, run_8d1a9b1c32c6, run_7c7679694768, run_452945117467, run_0728b34d9f4d, run_89c126370f9f), the measured pickup rates are $0.0489\pm0.0015$, $0.0506\pm0.0016$ and $0.0487\pm0.0015$ at the three dwell times respectively — all consistent with $q(40)=0.0488$ from $q(s)=0.05s/(s+1)$ (G02-P04) and with each other ($\chi^2=0.96$ for 2 dof). A dwell-proportional rate, which predicts $0.086$ in the slow arm, is excluded by more than $15\sigma$. The pickup probability per passage is therefore a function of the pile size at application only, not of the hop duration spent getting there.

## Experiments

Design (all runs): `orbit4` (4 stations, G04-P02), sarn 40 at station 0 and $x\in\{0,20,60\}$ at stations 1–3, 25 forward kivs released at station 0, a fine (main runs) or standard (extra runs) gauge at station 0 at 2.0 beats, duration 2.5–3 beats. With $g(s)=(1+s/33.05)^{0.6965}$ the nominal hop leaving station 0 is $t=1/g(40)/\langle1/g\rangle = 0.644$ ($x=0$), $0.842$ ($x=20$) or $1.132$ beats ($x=60$), and every full lap sums to exactly 4 beats, so at 2 beats all 25 first pickups have been applied (applications at $t$) but no kiv has returned to station 0 and no drop has fired. The gauge reading is $40-k$, where $k$ is the number of successful pickups among the 25 attempts; gauge noise is zero-mean, so the mean reading gives $k$ and $q$ unbiasedly for both gauge tiers.

Runs: pilots run_f595dbaf1cd1 ($x=0$, 30 repeats) and run_5043547bb1b3 ($x=60$, 30 repeats), with standard gate 0, confirm the dwell dial: measured first-hop times $0.6441\pm0.0019$ and $1.1318\pm0.0018$ beats, matching nominal to $0.001$ beats. Main runs (fine gauges, gates at 0; 300 repeats each) run_3b73352c2d14 ($x=0$), run_7c7679694768 ($x=20$), run_8d1a9b1c32c6 ($x=60$) and extra runs (standard gauges, no gates; 600 repeats each) run_452945117467, run_89c126370f9f, run_0728b34d9f4d give the primary pooled sample of 900 repeats per arm. Gate-0 means in the main runs are $0.64414$, $0.84226$ and $1.13159$ beats ($\pm0.0006$), i.e. a verified dwell ratio of $1.757$ between the extreme arms, at fixed pile $s=40$.

## Results

Pooled per arm (900 repeats, 22,500 attempts each):

| arm | $x$ | dwell $t$ (beats) | $\bar k$ per repeat | $q$ |
|---|---|---|---|---|
| A | 0 | 0.644 | $1.223\pm0.038$ | $0.0489\pm0.0015$ |
| C | 20 | 0.842 | $1.266\pm0.040$ | $0.0506\pm0.0016$ |
| B | 60 | 1.132 | $1.216\pm0.036$ | $0.0487\pm0.0015$ |

The three rates fit a constant with $\chi^2=0.96$ (2 dof); the inverse-variance mean is $0.0493\pm0.0009$, against $q(40)=0.0488$ from $q(s)=0.05s/(s+1)$, a $0.6\sigma$ agreement. The loss variance in the fine-gauge runs ($1.15$–$1.21$ per repeat) matches the binomial expectation $25q(1-q)\approx1.16$, as expected for 25 independent attempts; the standard-gauge runs show the same means within $1.5\sigma$ per arm, with the extra $\approx0.16$ variance expected from gauge noise.

Dwell dependence: a weighted fit $q=a+bt$ over the three arms gives $b=-0.0010\pm0.0043$ per beat, i.e. $|b|<0.008$ per beat at 95% confidence. The rate ratio between the extreme arms is $q_B/q_A=0.995\pm0.043$, whereas a rate proportional to dwell predicts $1.757$ (a slow-arm rate of $0.086$ on the fast-arm base). That prediction misses the observed slow-arm rate by $0.037$, more than $15\sigma$ on the pooled standard errors. Equivalently, for $q\propto t^\alpha$, $\alpha=-0.009\pm0.076$. The pilot runs, which alone suggested a trend ($0.038$ vs $0.053$), are superseded by the pooled sample, in which the trend is absent.

## Claims

1. **$q(40)$ is independent of dwell time.** Over hop times $0.644$–$1.132$ beats at a fixed 40-unit pile, $q=0.0489\pm0.0015$, $0.0506\pm0.0016$ and $0.0487\pm0.0015$ (900 repeats per arm), fitting a constant ($\chi^2=0.96$) and the law $q(s)=0.05s/(s+1)$.
2. **Dwell-proportional pickup is excluded.** A rate proportional to hop duration predicts a slow/fast ratio of $1.757$; the measured ratio is $0.995\pm0.043$, excluding proportionality by $>15\sigma$ and bounding $q\propto t^\alpha$ to $\alpha=-0.009\pm0.076$.
3. **The dwell slope is bounded, not just unmodelled.** Any linear dwell term satisfies $|dq/dt|<0.008$ per beat (95%), so over the full $0.49$-beat dwell range used here the rate changes by less than $\pm0.004$, under $8\%$ of $q(40)$.
4. **Simultaneous attempts behave as independent passages.** The per-repeat loss variance matches the binomial value for 25 independent attempts, extending the two-kiv independence of G02-P05 to 25 kivs released together, with any sequential depletion of the pile (at most $\sim5$ units) changing $q$ by $<0.0002$.
5. **The attached `predict` is unchanged in its pickup rule.** It keeps $q(s)=0.05s/(s+1)$ evaluated at pickup application (G03-P01, G03-P08), with no dwell-time factor, together with the global remaining-distance rescaling verified in G04-P02 and the $g$ law of G02-P04.

## Limitations

Only $s=40$ and the forward direction are tested; dwell is varied through the global normalisation (the other stations), which is precisely the variation that holds the departure pile fixed, but a dwell effect that acted only through the departure pile's own size would be indistinguishable from the $s$-dependence of $q$ already established. The bound in claim 3 is on the average slope over $0.64$–$1.13$ beats and would not detect a sharply non-monotone dwell dependence confined to a narrow interval. The 25 attempts per repeat are simultaneous, so a hypothetical interaction present only for exactly coincident arrivals and absent for staggered ones is bounded only through claim 4's variance check, at the $\sim10\%$ level.
