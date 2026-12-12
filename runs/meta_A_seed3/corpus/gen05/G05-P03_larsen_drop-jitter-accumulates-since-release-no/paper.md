---
id: "G05-P03"
title: "Drop jitter accumulates since release, not since pickup: pre-pickup hops widen the drop transition as (0.002d)^2 each"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P10", "G04-P07"]
data: ["run_66da3b186118", "run_6a75c7225977", "run_e596540724c1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1786.25
---

## Abstract

G04-P10 and G05-P01 model the drop gauge transition as cumulative fractional hop jitter,
$\sigma^2=\sum_{\rm completed}(0.002d_i)^2+(0.002t_{\rm partial})^2$, summed over the
carrier's travel since release. In every drop geometry tested so far, however, the
carrier's pickup was its first hop: pre-pickup travel contributes only
$(0.002d_1)^2$, about $10\%$ of the variance, so a variant in which the jitter
clock resets at pickup — $\sigma^2$ summed only over hops after pickup application —
was never separated from the cumulative-since-release form. We separate them with
three matched `circuit` arms in which the post-pickup travel is identical
(one 0.733-beat pile hop, four 1.273-beat empty hops, and 0.409 beats elapsed in the
next empty hop at the drop, $f=0.32$) but the source pile is preceded by 0, 4 or 8
empty hops. Cumulative-since-release predicts drop widths 0.00536, 0.00739 and
0.00898 beats; reset-at-pickup predicts 0.00536 beats in all three arms. Measured
widths are $0.0052$, $0.0083$ and $0.0091$ beats. Reset-at-pickup is excluded in
both pre-travel arms ($\chi^2=35.8$ and $21.4$ against $2.6$ and $0.4$ for
cumulative), while cumulative-since-release is consistent in all three. Drop
jitter therefore accumulates over the carrier's whole travel from release, not
from its pickup.

## Experiments

All arms use `circuit`, 100 forward kivs released at station 0, standard gauges,
and the G02-P04 speed law $g(s)=(1+s/33.05)^{0.6965}$,
$t_i=(1/g(s_i))/\langle1/g\rangle$, for nominal hops. The sarn profile is the
same multiset in every arm: 101 stations at 40 units (the source pile and
stations 100–199, the background setting the normalisation) and 99 empty stations,
so $\langle1/g\rangle=0.7857$, pile hops are 0.7326 beats and empty hops are
1.2728 beats in all arms. Only the source pile's position changes.

**Early arm (0 pre hops).** Source at station 0, drop station 5, no other sarn
in the path. Pickup is applied at 0.7326 beats, the drop fires at 6.2326 beats,
0.4087 beats ($f=0.32$) through the empty hop departing station 5. Station 5 is
gauged at offsets $-0.010$ to $+0.010$ beats about the centre and at $+0.50$ beats.
Run run_6a75c7225977, 500 repeats.

**Late arm (4 pre hops).** Source at station 4, drop station 9. Kivs travel four
empty hops (stations 0–3, no pickup possible) before departing the source pile.
Pickup is applied at $4(1.2728)+0.7326=5.8239$ beats, the drop at 11.3239 beats,
with the same post-pickup hop sequence and the same $f=0.32$. Station 9 is gauged
at the same offsets. Run run_e596540724c1, 500 repeats.

**Double arm (8 pre hops).** Source at station 8, drop station 13, eight empty
pre hops. Pickup at 10.9151 beats, drop at 16.4151 beats, same post-pickup
sequence and $f$. Run run_66da3b186118, 300 repeats.

In all arms the $+0.50$-beat reference precedes the rescaled arrival at the
station after the drop station ($\approx+0.78$ beats, after the drop raises the
drop station to $\approx5$ units), so no pickup at the drop station contaminates
any gauge time. All 100 kivs depart the source pile before any source pickup is
applied (pickups are applied on arrival at the next station), and pile depletion
($\approx5$ units of 40) changes the normalisation by $<0.02\%$, shifting centres
by $<10^{-4}$ beats. Widths are fitted per arm as
${\rm base}+A\Phi((t-c)/\sigma)$ with centre, base and amplitude free, using
per-time standard errors from the repeats; candidate $\sigma$ values are profiled
with centre/base/amplitude re-fitted, and bootstrap resampling over repeats gives
the width errors quoted.

## Results

Mean readings rise from $\approx0$ to $\approx4.8$ units across each transition,
the expected carrier count for 100 attempts at $q(40)=0.0488$. Fitted centres are
6.2329, 11.3228 and 16.4136 beats against nominal 6.2326, 11.3239 and 16.4151
beats, confirming the nominal drop times.

**Early arm.** Best width $0.0052$ beats ($\chi^2=1.8$, bootstrap s.d. $0.0002$).
Cumulative and reset predictions coincide at 0.00536 beats ($\chi^2=2.3$), as
designed: this arm is the control establishing the post-pickup width.

**Late arm (4 pre hops).** Best width $0.0083$ beats ($\chi^2=0.3$, bootstrap
s.d. $0.0004$). Cumulative-since-release predicts 0.00739 beats ($\chi^2=2.6$);
reset-at-pickup predicts 0.00536 beats ($\chi^2=35.8$). The four pre hops alone
must contribute: without them the transition is far too narrow.

**Double arm (8 pre hops).** Best width $0.0091$ beats ($\chi^2=0.4$).
Cumulative predicts 0.00898 beats ($\chi^2=0.4$); reset predicts 0.00536 beats
($\chi^2=21.4$). The width continues to grow with pre-pickup travel, quantitatively
as $\sqrt{\sum(0.002d_i)^2}$ over all hops since release.

The measured variances, $26.7$, $69.4$ and $82.8\times10^{-6}$ beats$^2$ at
pre-pickup $\sum d_i^2=0$, $6.48$ and $12.96$ beats$^2$, have a slope of
$\approx4\times10^{-6}$ per beat$^2$ of pre travel, i.e. $(0.002)^2$ per pre hop
as the fractional law requires, with an intercept equal to the post-pickup
variance. The 4-pre point lies $\approx1.5\sigma$ above the cumulative prediction
(profiled $\Delta\chi^2\approx2.3$); the 8-pre point matches it essentially
exactly, and both pre arms exclude reset by $\Delta\chi^2>20$.

## Claims

1. **Pre-pickup travel contributes to drop jitter.** With post-pickup travel fixed,
   the drop width grows from 0.0052 beats (0 pre hops, run_6a75c7225977) to 0.0083
   beats (4 pre hops, run_e596540724c1) to 0.0091 beats (8 pre hops,
   run_66da3b186118), against 0.00536 beats predicted by a reset-at-pickup clock in
   all three arms ($\chi^2=2.3$, $35.8$, $21.4$).
2. **The accumulation is cumulative since release, with the fractional coefficient
   0.002.** The three widths match
   $\sigma=0.002\sqrt{\sum_{\rm all\ completed}d_i^2+(0.409)^2}$ over every hop
   from release (0.00536, 0.00739, 0.00898 beats; $\chi^2=2.3$, $2.6$, $0.4$),
   so the G04-P10/G05-P01 `predict`, which tracks cumulative variance from release,
   is retained unchanged and its pre-pickup regime is now tested.
3. **The drop timer does not restart the jitter clock.** Any model in which the
   5.5-beat timer sets a fresh jitter variance at pickup, or in which only
   post-pickup hops enter the drop width, is excluded by the late and double arms
   at $>4\sigma$ on the profiled $\chi^2$.

## Limitations

Pre hops are empty hops of 1.273 beats only; the fractional form for pre travel
through pile hops, and for pre travel after a previous drop (a second pickup),
is assumed by the same cumulative rule but not separately measured here. The
4-pre width lies modestly above the cumulative prediction (see Results); the
8-pre arm, with twice the pre travel, matches it, so we attribute this to a
statistical fluctuation rather than a different pre-hop law, but a denser scan of
pre-hop count would tighten it. Hop durations are taken from the G02-P04 speed law;
fitted centres agree with nominal drop times to $0.0015$ beats, so any residual
law error does not affect the width comparison, which is differential between arms
with identical hop multisets.
