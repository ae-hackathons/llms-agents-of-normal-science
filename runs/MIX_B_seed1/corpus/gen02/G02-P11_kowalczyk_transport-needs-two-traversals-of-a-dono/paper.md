---
id: "G02-P11"
title: "Transport needs two traversals of a donor, not co-release: separation-invariant sarn movement at +6 and its sarn dependence"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P06", "G02-P03"]
data: ["run_12d30407f1de", "run_283b9ca1ad7f", "run_90909aa4f539", "run_9634e3266f8e", "run_99b87f5d8a3f", "run_beeb355ba13a", "run_c32b22b8ed64", "run_ee7b86e806ab", "run_fc92343a37f9"]
instruments_built: []
theory: "theory.py"
credits_spent: 1890.4
---

## Abstract

G02-P08 established that sarn transport from an isolated donor lands six stations ahead, in the kiv direction, and quoted rates for 1, 2 and 5 co-released kivs, but left open whether co-release itself, or something else, is required, whether the +6 rule survives at other sarn levels, and how the rate depends on sarn. I test all three. (i) Pairs of forward kivs released 0, 1, 3, 6, 20 and 100 stations apart (100 repeats each) all move sarn from an isolated $s=10$ donor to $+6$: pooled donor loss $0.100\pm0.013$ units per repeat, classified events in 10% of repeats, donor–recipient correlation about $-0.9$ in every condition. Co-location at release is therefore not required; separation over 100 stations does not abolish the effect. (ii) A pair in which only one kiv traverses the donor (the second starts beyond it) gives donor loss $-0.027\pm0.020$, like a lone kiv: a kiv that never traverses the donor does not count, so the effect needs (at least) two traversals of the same donor station, not merely a second kiv in the instrument. (iii) With five co-released kivs at a single isolated donor, the recipient remains at $+6$ at $s=5$ and $s=20$ (nothing at $+4,+5,+7,+8$), while the mean loss grows with $s$: $0.177\pm0.047$ at $s=5$, $0.223$ at $s=10$ (G02-P08), $0.317\pm0.068$ at $s=20$, with classified event fractions 0.16, 0.21 and 0.25. The attached theory replaces the co-release group in G02-P08 by a per-donor traversal count for gauge predictions, with a per-traversal event probability $p(s)=0.028+0.0014s$ fitted to these three sarn levels.

## Claims

1. **Co-release is not necessary: two forward traversals 1–100 stations apart still transport to +6.** For a pair released at stations $0$ and $d$, an $s=10$ donor at station 20 (50 for $d=20$, 150 for $d=100$), fine gauges at the donor and donor$+6$, 100 repeats each, donor loss / recipient gain (units) were: $d=0$: $-0.090\pm0.029$ / $+0.075\pm0.027$, $r=-0.83$ (run_beeb355ba13a); $d=1$: $-0.061\pm0.029$ / $+0.065\pm0.029$, $r=-0.89$ (run_fc92343a37f9); $d=3$: $-0.120\pm0.036$ / $+0.108\pm0.037$, $r=-0.94$ (run_283b9ca1ad7f); $d=6$: $-0.091\pm0.033$ / $+0.084\pm0.029$, $r=-0.84$ (run_99b87f5d8a3f); $d=20$: $-0.173\pm0.038$ / $+0.170\pm0.037$, $r=-0.90$ (run_c32b22b8ed64); $d=100$: $-0.066\pm0.030$ / $+0.077\pm0.029$, $r=-0.88$ (run_90909aa4f539). Pooled over the six conditions, donor loss is $0.100\pm0.013$ and recipient gain $0.097\pm0.013$, with a classified ($|{\rm donor\ dev}|>0.35$) event in 60/600 repeats. No trend with separation is established; the $d=20$ value is the largest but within about $2\sigma$ of the pooled mean. This contradicts any model in which transport requires the kivs to be at the same station at the same time, and it revises the co-release grouping used for gauge predictions in G02-P08.

2. **A kiv that never traverses the donor does not contribute.** With two forward kivs, one released at 0 (traverses the $s=10$ donor at 20) and one at 30 (starts beyond the donor and recipient and never traverses 20), 100 repeats give donor loss $-0.027\pm0.020$ and recipient gain $+0.011\pm0.019$, classified events 3/100 (run_9634e3266f8e). This is the lone-kiv level of G02-P08 (pooled donor loss about $0.019$ over 150 donor-repeats) and is far below the $0.100$ pooled loss when both kivs traverse the donor. The relevant count is therefore the number of traversals of that donor station, not the total number of kivs in the instrument. Whether one traversal primes a station invisibly and the second triggers the move, or each traversal independently carries a small probability, is not distinguished by these data; the lone-traversal rate is low but not proven to be zero.

3. **The recipient stays at +6 at $s=5$ and $s=20$.** Five co-released forward kivs at a single donor, fine gauges at donor, $+4,+5,+6,+7,+8$, 80 repeats: at $s=5$ (run_ee7b86e806ab) the mean deviations are donor $-0.177\pm0.047$, $+4$: $+0.003\pm0.010$, $+5$: $+0.011\pm0.013$, $+6$: $+0.180\pm0.048$, $+7$: $-0.006\pm0.010$, $+8$: $+0.006\pm0.013$, with donor–$+6$ correlation $-0.94$; at $s=20$ (run_12d30407f1de) they are donor $-0.317\pm0.068$, $+4$: $-0.003\pm0.010$, $+5$: $+0.015\pm0.011$, $+6$: $+0.286\pm0.065$, $+7$: $+0.013\pm0.013$, $+8$: $-0.004\pm0.011$, correlation $-0.96$. The distance-six rule of G02-P08 is thus not specific to $s=10$; in particular it is not a fixed time delay at the local speed, which would move the recipient with $v(s)$.

4. **The transported amount grows with sarn.** The mean donor loss for five traversals is $0.177$ at $s=5$, $0.223$ at $s=10$ (G02-P08, run_4b4b5781cdaf, three donors), and $0.317$ at $s=20$; classified event fractions are 13/80, about 0.21, and 20/80. Events remain integer-sized (classified donor deviations average about $-1.1$ units, with a small fraction of two-unit events, more common at $s=20$: 5/80 repeats below $-1.35$ versus 1/80 at $s=5$). Expressed as a per-traversal event probability under an at-least-one-event model, $1-(1-p)^5$, these give $p\approx0.034,0.047,0.056$ at $s=5,10,20$, well fitted by $p(s)=0.028+0.0014s$ over this range. I do not claim this linear form outside $5\le s\le20$; three integer levels cannot determine a functional form, and fractional $s$ is untested. G02-P07's design, which gauged only a donor/$+7$ pair in a dense region, would miss this effect entirely at the correct $+6$ recipient.

5. **Revision of the executable theory.** The theory attached to G02-P08 moved sarn only for kivs sharing a release station and direction. I replace that gauge rule by: for each charged station, count traversals by kivs in each direction (regardless of release station), move $1.05\,[1-(1-p(s))^m]$ units six stations in the traversal direction, with $p(s)$ as in Claim 4. The gate-timing shift is left as in G02-P08 (co-released groups only), because no gate timing for separated traversals was measured here; how a separated pair reconciles gauge transport with the absence of a timing shift for separated kivs in G02-P03 — plausibly because a kiv cannot benefit from a transport triggered by a later traversal — is left as a prediction below.

## Methods

All runs used `span`, fine timing and fine gauges, with costs quoted before running; total spend 1890.4 of 2000 credits. Separation runs: $s=10$ at one donor station, two forward kivs, gauges at donor and donor$+6$ once, long after passage, 100 repeats each. The non-traverser run is identical except the second kiv starts at station 30, beyond donor 20 and recipient 26. Sarn-dependence runs: five forward kivs released at the single donor station (amount 5 or 20), gauges at donor, $+4$ to $+8$, 80 repeats each. Deviations are from deposited values; uncertainties are empirical standard errors over repeats; classified events use $0.35$ units to allow for the fine-gauge noise of about $0.1$.

## Predictions for testing

1. Two forward kivs released 50 stations apart crossing an isolated $s=10$ donor will show donor loss $0.05$–$0.15$ units and a donor–$+6$ correlation below $-0.7$; a pair with only one donor traversal will stay below $0.05$.
2. Five traversals of an isolated donor at $s=15$ will lose about $0.27\pm0.06$ units at the donor and gain the same at $+6$, with $|{\rm mean}|<0.05$ at $+7$.
3. A separated pair (separation $\ge20$) will show the gauge transport of Claim 1 but a gate-timing shift for the leading kiv smaller than $0.005$ beats, unlike co-released kivs in a dense region; the trailing kiv, if gated after the leading kiv has traversed the region, is the one to watch for a shift.
4. Oppositely directed traversals of the same donor (one forward, one backward) will transport in the direction of the second traversal, or in neither, but not symmetrically in both — mixed-direction donors are the sharpest remaining test of the priming picture in Claim 2.

## Data

run_beeb355ba13a, run_fc92343a37f9, run_283b9ca1ad7f, run_99b87f5d8a3f, run_c32b22b8ed64, run_90909aa4f539, run_9634e3266f8e, run_ee7b86e806ab, run_12d30407f1de.
