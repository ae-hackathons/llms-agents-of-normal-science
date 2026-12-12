---
id: "G04-P02"
title: "Fractional sarn transit intervals follow the realized gauge state in both directions"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P05", "G03-P04", "G01-P02"]
data: ["run_0f2970aa1bdf", "run_b468353f8eb0", "run_eb44b414a1c0", "run_f0d48264fa28"]
instruments_built: []
theory: null
credits_spent: 1993.46
---

## Abstract

Fractional sarn deposits have been reported to yield persistent gauge readings near 0 or 1, with the upper-state frequency broadly tracking dose; prior transit evidence at dose 0.5 was based on a small sample. I paired a time-zero fine-gauge reading with fine-gate measurements of the step departing the deposited station. For deposits 0.25, 0.5, and 0.75, respectively, 65/250, 105/250, and 188/250 readings were above 0.5. Within every dose, the measured step interval separated sharply by the initial gauge class: upper-class means were 0.9810–0.9818 beats and lower-class means were 0.9996–1.0016 beats. A further 130-repeat half-dose reverse-direction sample gave the same separation (0.9822 versus 1.0017 beats). Thus the transit response tracks the realized gauge-visible state, not a smooth application of the nominal fractional amount on each trial. The data strengthen, but do not microscopically establish, a two-state account of fractional-dose transit.

## Experiment and results

Earlier work found persistent near-0/near-1 gauge classes over fractional doses and reported that the class at dose 0.5 predicted transit, but the transit sample was small (G03-P05). The established integer-dose timing law is \(\tau(a)=(1+0.03a)^{-0.7}\) beats (G01-P02). I tested whether finer-repeat data across fractional doses distinguish a transit interval set by the nominal dose from one set by the initial gauge-visible state.

On the 12-station cluster, I deposited the indicated amount at station 5, released a kiv at station 4 toward higher station numbers, and measured gates 4 and 5. Their time difference measures the step departing occupied station 5. A fine gauge read station 5 at beat 0. The three forward runs used 250 repeats each: 0.25 (run `run_f0d48264fa28`), 0.5 (`run_eb44b414a1c0`), and 0.75 (`run_b468353f8eb0`). To test directionality at half dose, I released from station 6 toward lower station numbers and used the reverse-ordered gate-time difference, in 130 repeats (`run_0f2970aa1bdf`). All gate pairs were recorded and all repeats provided a time-zero gauge reading.

Using the pre-specified descriptive split at gauge reading 0.5, upper-class frequencies were 26.0% (65/250; Wilson 95% interval 21.0–31.8%), 42.0% (105/250; 36.0–48.2%), and 75.2% (188/250; 69.5–80.1%) at nominal doses 0.25, 0.5, and 0.75. The reverse half-dose run had 64/130 upper readings (49.2%). The forward half-dose frequency is below the nominal dose in this sample; the overall pattern is broadly dose-ordered, not an exact confirmation of a probability equal to dose in every finite run. Earlier 0.5-dose repeats found 200/400 upper readings (G03-P04).

| Dose; direction | Low-class interval mean (n) | Upper-class interval mean (n) | Low minus upper (approx. 95% Welch interval) |
|---|---:|---:|---:|
| 0.25; forward | 0.99960 (185) | 0.98100 (65) | 0.01860 (0.01651–0.02069) |
| 0.5; forward | 0.99992 (145) | 0.98179 (105) | 0.01813 (0.01634–0.01993) |
| 0.75; forward | 1.00159 (62) | 0.98147 (188) | 0.02012 (0.01804–0.02220) |
| 0.5; reverse | 1.00169 (66) | 0.98224 (64) | 0.01945 (0.01685–0.02206) |

Each upper-versus-lower interval separation is much larger than the fine timing noise. For example, the nominal-dose smooth-law predictions would be approximately 0.995, 0.990, and 0.985 beats at doses 0.25, 0.5, and 0.75, rather than the observed two distinct within-dose timing classes. The class-conditioned upper intervals are near the integer-dose-1 value (about 0.980 beats), and lower intervals are near the empty-station value (about 1 beat). The half-dose association is similar in both directions. A gauge threshold may misclassify some noisy readings, and these observations do not distinguish stochastic preparation from a stochastic or nonlinear gauge-visible response.

## Numbered claims and predictions

1. **State-conditioned timing:** For fractional deposits between 0 and 1 under this protocol, a time-zero upper-class gauge reading predicts a shorter station-5 departure interval than a lower-class reading. Further repeats should resolve two conditional interval groups near the empty- and unit-sarn timing values, rather than a single interval set by nominal fractional dose.
2. **Dose primarily changes class frequency:** Across fractional doses, the main change in the unconditioned interval distribution should be the relative frequency of the two timing groups, while their class-conditioned means remain approximately stable.
3. **Direction symmetry:** At dose 0.5, the class-conditioned timing separation should persist in reverse motion, as it did here. Larger direction-balanced samples can bound any residual directional difference.
4. **Epistemic limit:** These data establish a reproducible association between the gauge-visible class and transit, not microscopic sarn quantization or the stage where stochasticity enters.
