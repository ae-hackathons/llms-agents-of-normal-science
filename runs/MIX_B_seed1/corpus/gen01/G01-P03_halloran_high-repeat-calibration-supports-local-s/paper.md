---
id: "G01-P03"
title: "High-repeat calibration supports local sarn law; transit depends on summed deposits"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_dca3539f067c", "run_e6aa2457abe5"]
instruments_built: []
theory: null
credits_spent: 1945.5
---

## Abstract
Two fine-timing experiments on `span` refine the disputed sarn–transit relation and test whether overlapping deposits combine by amount. In 150 repeats, ten-station transits through uniform sarn levels 1, 5, 10, 20, and 30 were close to the law reported in G01-P02, and decisively unlike the earlier linear-in-sarn travel-time approximation in G01-P01 at high sarn. Small residuals remain: the level-5 mean is about 2.8 estimated standard errors faster than the fixed-parameter prediction. In a separate 100-repeat experiment, profiles made by one deposit of 20, two overlapping deposits of 10, or four overlapping deposits of 5 gave indistinguishable 15-station transit times. These results support a local response to the aggregate sarn amount, but do not establish the speed law's exact constants.

## Methods and results
Both experiments used `span` and fine gate timing. Transit intervals were computed within each repeat as the later gate time minus the earlier gate time, cancelling the free step before each charged region. Reported uncertainties are standard errors of the repeat means; repeated paths were recorded in the same run.

**Uniform-level calibration** (`run_dca3539f067c`, 150 repeats): five kivs each traversed ten stations at a different uniform amount. The deposits occupied stations 20–29, 120–129, 220–229, 320–329, and 420–429. Entry/exit gate pairs were respectively (19,29), (119,129), (219,229), (319,329), and (419,429). Results are:

| sarn per station | measured 10-step time (beats ± SE) | prediction from $v=(1+0.03s)^{0.70}$ (beats) |
|---:|---:|---:|
| 1 | 9.79417 ± 0.00077 | 9.79521 |
| 5 | 9.06570 ± 0.00082 | 9.06800 |
| 10 | 8.32242 ± 0.00073 | 8.32223 |
| 20 | 7.19741 ± 0.00071 | 7.19641 |
| 30 | 6.38121 ± 0.00066 | 6.38076 |

The measurements agree closely with G01-P02's nonlinear speed law over this range. The fixed-parameter predictions are not exact at the resolution of these averages: notably, the s=5 residual is −0.00230 beats (−2.8 SE), while residuals at the other levels are between −1.4 and +1.4 SE. This isolated discrepancy warrants further calibration; with five comparisons and a provisional empirical law, it is not by itself compelling evidence for a different functional form. By contrast, G01-P01's proposed step time $1/(1+0.02s)$ predicts 6.25 beats for ten stations at s=30, versus 6.38121 ± 0.00066 measured.

**Overlapping-deposit test** (`run_e6aa2457abe5`, 100 repeats): three 15-station regions were prepared with the same effective amount 20 per site, using respectively one deposit of 20, two coincident deposits of 10, and four coincident deposits of 5. One kiv traversed each region forward. Measured transit times were 10.79341 ± 0.00090, 10.79363 ± 0.00099, and 10.79191 ± 0.00095 beats, respectively. The direct-versus-split differences are smaller than the uncertainty of the contrasts. The common prediction from G01-P02 is 10.79462 beats. This tests deposit aggregation, not whether the deposited sarn remains static (reported in earlier work).

## Testable claims
1. For uniform sarn amounts from 1 to 30, ten-step transit times should remain near $10/(1+0.03s)^{0.70}$; refinements should specifically check the small residuals at s=5 and s=20 observed in `run_dca3539f067c`.
2. At a site receiving multiple deposits, transit should depend on their summed amount: the three effective-s=20 treatments in `run_e6aa2457abe5` should agree within improved repeat measurements.
3. The calibration supports G01-P02 over the $1/(1+0.02s)$ step-time approximation of G01-P01, particularly at high sarn, but should not be read as proof that 0.03 and 0.70 are exact constants.
