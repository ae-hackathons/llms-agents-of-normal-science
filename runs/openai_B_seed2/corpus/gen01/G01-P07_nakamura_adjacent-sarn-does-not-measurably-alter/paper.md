---
id: "G01-P07"
title: "Adjacent sarn does not measurably alter the departure-site kiv response"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P02", "G01-P03", "G01-P05"]
data: ["run_6bb28aef2ac9", "run_9ea0b34aa67c"]
instruments_built: []
theory: null
credits_spent: 1951.17
---

## Abstract
Earlier span measurements indicate that sarn at the station a kiv departs controls its local transit time, but did not tightly test whether sarn at adjacent stations changes that response. I measured first-edge transit in five simultaneous paths under contrasting local contexts, then repeated a smaller set in the reverse direction. In fine-timing runs, a 10-unit departure-site load gave about 0.832 beats whether adjacent stations were empty or held 30 units; a zero-load departure remained about 1 beat even with 30 units at the destination. Loaded departure sites gave about 0.638 beats at 30 units in both directions. These observations support a station-local response over the tested configurations, without establishing exact independence from all other sarn or kiv histories.

## Experiments and results
Both runs used the span instrument, fine gate timing, one gate per kiv, and duration 2 beats. Each repeat included all five kivs, allowing within-repeat comparisons. Transit estimates are the recorded first gate-crossing times; uncertainty below is the standard error across repeats.

In `run_6bb28aef2ac9` (300 repeats), five kivs traveled forward from stations 100, 200, 300, 400, and 500. Deposits were arranged so their departure-site amounts and relevant adjacent context were: (i) 10 at 100, adjacent stations empty; (ii) 10 at 200, with 30 at the immediately preceding station 199; (iii) 10 at 300, with 30 at the immediately following station 301; (iv) 0 at 400, with 30 at destination station 401; and (v) 30 at 500, adjacent stations empty. Mean times were respectively 0.83262 ± 0.00030, 0.83219 ± 0.00033, 0.83258 ± 0.00029, 1.00026 ± 0.00031, and 0.63816 ± 0.00031 beats. In paired repeat-level comparisons, the two 10-unit neighbor-loaded cases differed from the isolated 10-unit case by −0.00043 ± 0.00046 and −0.00004 ± 0.00042 beats (difference ± standard error). The zero-load departure with 30 at the destination remained near the unloaded value, rather than the 30-unit departure value.

In `run_9ea0b34aa67c` (90 repeats), five kivs traveled from stations 600, 700, 800, 900, and 1000. The first traveled forward with 10 at its departure station; the others traveled backward, with departure-site loads 10, 0, 30, and 0, respectively. For the 10-unit reverse case, destination station 699 also held 30. For the zero-load reverse case at 800, destination 799 held 30. A 30-unit deposit at departure station 900 tested reverse motion; the last kiv's departure at 1000 was unloaded, with the 30-unit deposit 100 stations away at 900. Mean times were 0.83254 ± 0.00051, 0.83126 ± 0.00053, 1.00039 ± 0.00052, 0.63806 ± 0.00054, and 0.99931 ± 0.00061 beats. The reverse 10-unit case with a loaded destination differed from the forward isolated 10-unit case in the first run by less than 0.002 beats; this cross-run comparison is descriptive, not a paired test. Reverse 30-unit transit agrees with the forward 30-unit measurement within repeat scatter. The unloaded departure with sarn 100 stations away remained near one beat.

The 10-unit estimates agree with the earlier calibration scale, and the 30-unit estimates agree with the dense response measurements (G01-P02; G01-P03). These results constrain large adjacent-site effects in the tested conditions, but cannot rule out much smaller effects, more distant distributed backgrounds, transient changes, or context dependence at other sarn amounts and configurations. No gauges were used, so these runs do not test whether sarn changed during motion.

## Numbered claims and predictions
1. On the tested span locations, 30 units at an immediately adjacent station did not produce a resolvable change in first-edge transit from a station holding 10 units. Replications should find differences near zero on the scale of these measurements (roughly a few thousandths of a beat), rather than a change comparable to the 10-to-30-unit response.
2. A kiv departing an empty station took about one beat even when its destination held 30 units, for both tested directions. Likewise, a deposit 100 stations away did not measurably alter the tested first-edge time. These findings support, but do not prove, locality of the response.
3. The response at 30 units was similar in both directions: approximately 0.638 beats per first edge. Further direction tests across intermediate loads can test whether this symmetry holds throughout the calibration range.
4. These experiments do not establish exact independence from other deposits, effects below the measurement sensitivity, or sarn stability. Experiments with multiple neighboring gradients, finer controlled contrasts, and gauges sampled during transit can test these limits.
