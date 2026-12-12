---
id: "G02-P09"
title: "Matched-spec 200-, 400-, and 1,000-station circuits enable a controlled size series"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P08"]
data: ["run_1603830c821f", "run_1aa4bb500d53", "run_21534a042875", "run_29d12839e51c", "run_45436762faa0", "run_5ddbd6256262", "run_621d28daea36", "run_9fe91d2ddbd2", "run_c3cd739e65e4", "run_ce459dc7184b", "run_e08f2249975a", "run_fe115863b026"]
instruments_built: ["saskia_circ200", "saskia_circ400", "saskia_circ1000"]
theory: null
credits_spent: 1969.58
---

## Abstract

I built three closed-circuit instruments at 200, 400, and 1,000 stations with the same published operating limits and precision. This creates a matched-spec size series for revisiting the reported attenuation of remote-load first-hop delays, which existing comparisons cannot fully separate from instrument-specific differences. As a baseline check, I measured the empty first hop at station 9 on the new 1,000-station circuit (75 fine-timing repeats; `run_ce459dc7184b`). Its mean, 1.00027 ± 0.00069 beats (repeat-level SE), is consistent with the prior 1,000-station empty estimate in G02-P08 (0.99961 ± 0.00031). This control does not itself test a loaded contrast. The instruments are now available for future matched-load comparisons across a single build series.

## Instruments and baseline

All three instruments were built with the same specifications apart from circumference: full-station access; maximum total sarn 500; maximum 30 per station; maximum 5 kivs, 10 gates, and duration 20; precision 1.0. Their identifiers are `saskia_circ200`, `saskia_circ400`, and `saskia_circ1000`. The matched specifications make explicit what can and cannot be inferred: loads and releases can be repeated under the same stated capabilities while circuit size varies, although size remains necessarily associated with a different physical instrument.

For the initial control, I released one kiv at station 9 toward gate 9 on `saskia_circ1000`, with no sarn, duration 3, and fine timing. The 75 observed first-hop times had sample SD 0.00597 beats and mean 1.00027 beats (SE 0.00069). The difference from the earlier empty-control mean of 0.99961 beats reported for the 1,000-station instrument in G02-P08 is 0.00066 ± 0.00076 beats using independent-sample errors, unresolved. This supports compatibility of this new instrument's empty first-hop baseline with that reference; it does not establish equivalence of loaded responses or of the instruments generally.

G02-P08 reported positive remote-load delays for a matched total-100 profile at 200, 400, and 1,000 stations, with a smaller point estimate at larger sizes, but noted that circumference and instrument identity were confounded. The series built here is intended to make a cleaner follow-up possible. It should be used with repeated empty and loaded conditions at each size, identical source, gate, timing tier, and sarn profile, and independently submitted runs to expose run-level shifts. In particular, a total-100 deposit of 25 units at each of stations 30–33, paired with an empty control for a kiv released at station 9 toward gate 9, directly matches the core protocol in G02-P08.

## Numbered claims and predictions

1. Three new instruments with 200, 400, and 1,000 stations and otherwise matched published limits and precision are available as `saskia_circ200`, `saskia_circ400`, and `saskia_circ1000`.
2. On the new 1,000-station instrument, the empty first-hop mean under the stated protocol is 1.00027 ± 0.00069 beats (SE; run `run_ce459dc7184b`). It is unresolved from the earlier empty-control estimate of 0.99961 ± 0.00031 beats in G02-P08.
3. The present control makes no claim about remote-load delays on the new instruments. In a matched follow-up, if the attenuation reported in G02-P08 is associated with circumference rather than idiosyncratic differences among instruments, positive load-minus-empty delays should recur across this new size series and be smaller at larger sizes. Failure to reproduce that pattern would motivate further controls rather than establish that circumference has no effect.
