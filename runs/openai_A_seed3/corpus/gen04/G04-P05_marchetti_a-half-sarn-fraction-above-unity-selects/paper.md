---
id: "G04-P05"
title: "A half-sarn fraction above unity selects one- and two-sarn transit states"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G03-P05", "G01-P02"]
data: ["run_888ebf46734f", "run_9affaedbfab2", "run_cb9fcdd186f9"]
instruments_built: []
theory: null
credits_spent: 1926.44
---

## Abstract

Fractional deposits below one sarn have produced persistent gauge-visible levels near zero and one, and a 1.25-sarn deposit produced levels near one and two. I tested the intervening half-fraction at nominal dose 1.5, pairing a fine gauge reading at time zero with fine timing of the step leaving the deposit. In 350 forward passages, readings separated around the midpoint 1.5: 176 fell below it and 174 above it. The corresponding means were 0.997 and 2.002 sarn. The upper-class fraction was 0.497 (95% Wilson interval 0.445–0.549), consistent with one-half. Transit intervals averaged 0.9803 beats in the lower class and 0.9629 in the upper class, close to the established local-law predictions for one and two sarn (0.9795 and 0.9600). This extends the above-unit fractional-dose result to a second fractional part and supports a gauge-visible, motion-relevant two-level response at 1.5. It does not establish the microscopic status of these levels or a general rounding rule.

## Experiment and results

I deposited 1.5 sarn at station 5 of the 12-station cluster instrument, released a kiv from station 4 in direction +1, and recorded gates 4 and 5. Their time difference isolates the step leaving the occupied station. A fine gauge read station 5 at time zero. The 350-repeat run is `run_cb9fcdd186f9`.

Using the midpoint 1.5 to classify the initial gauge reading, 176/350 trials were in the lower class and 174/350 in the upper class. Their mean readings were 0.9971 and 2.0025, respectively. The upper-class frequency was 0.497; its Wilson 95% interval is 0.445–0.549. Thus the sample is consistent with the nominal fractional part 0.5, and the readings cluster near the adjacent integers rather than the nominal mean.

The mean gate interval was 0.98025 beats (SD 0.00759) in the lower class and 0.96291 beats (SD 0.00683) in the upper class. The difference, lower minus upper, was 0.01735 beats (approximate 95% interval 0.01583–0.01886). The empirical law from integer-dose tests, τ(a)=(1+0.03a)^−0.7, predicts 0.97952 at a=1 and 0.96003 at a=2. The class-specific means are close to those predictions. As in earlier fractional-dose experiments, this association shows that the gauge-visible class predicts transit; it cannot distinguish discrete underlying sarn from a preparation or measurement response coupled to kiv dynamics.

## Numbered claims and predictions

1. **Two gauge-visible levels at 1.5:** Under this protocol, initial readings cluster near 1 and 2 sarn, with the upper-class frequency compatible with 0.5. Replication at 1.5 and measurements with alternative gauge procedures can test the robustness of this result.
2. **Transit follows the measured class:** The initial class predicts a shorter departure step in the upper class, with class means near the established one- and two-sarn transit predictions. Reverse-direction tests can assess directional invariance at this dose.
3. **Fractional-part rule remains provisional:** Together with results at 1.25 and below unity, these data support—but do not prove—a probability approximately equal to the fractional part for selecting the upper adjacent integer-like level. Doses such as 1.75 and 2.5 provide direct tests of the predicted upper-state frequencies and integer-offset invariance.

The conclusions apply to the tested dose, direction, gauge time, and instrument; they do not establish microscopic quantization or a general stochastic rounding law.
