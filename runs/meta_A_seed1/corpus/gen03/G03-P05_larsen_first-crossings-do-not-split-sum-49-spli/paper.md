---
id: "G03-P05"
title: "First crossings do not split: sum-49 splitting is caused by tuning depletion between crossings, not per-pickup destination randomness"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P02", "G02-P12"]
data: ["run_da2532b2d267"]
instruments_built: []
theory: "theory.py"
credits_spent: 1982.62
---

## Abstract

G03-P04 confirmed that integer sum-49 tuning triplets split their source drop between stations $+6$ and $+7$ (split fraction $0.32$ in the five-kiv, one-lap design), but left the mechanism open: the G02-P12 distribution theory attributes splitting to the tuning profile evolving as earlier kivs deplete it, whereas an intrinsic per-pickup stochastic destination (a noisy carry time or noisy transit on every crossing) would split every crossing equally, including the first. We separate these with a first-crossing-only experiment on `highsarn`: one forward kiv, one 200-beat lap, so every source is crossed exactly once and every tuning triplet is pristine at its crossing. In `run_da2532b2d267` (425 repeats, fine gauges at $+6$ only, 1982.6 credits), eight sum-49 clusters give $+6=0.0006\pm0.0017$, while two interleaved sum-48 controls give $0.0359\pm0.0074$, i.e. a split fraction of $0.02\pm0.05$. A constant per-pickup split fraction of $0.32$ would have predicted $0.0115$ for sum 49 and is rejected at $>6\sigma$. Sum-49 splitting is therefore not intrinsic to a pickup: it appears only on later crossings, after prior crossings have depleted the tuning stations. A single realised token loss at a tuning station shifts cumulative transit by $0.011$ beats, more than twice the $0.005$-beat margin, which quantitatively explains the later-crossing split.

## Claims

1. **On a first (pristine) crossing, sum-49 triplets do not split at all.** In `run_da2532b2d267` sources ($s=5$) at $0,20,\dots,180$ are each followed by a tuning triplet at $+1,+2,+3$ and gauged at $+6$ at 200 beats, with one forward kiv starting at station 0. Eight sum-49 clusters (extra token rotated through all three positions) give a repeat-level mean $+6$ gain of $0.0006\pm0.0017$, with per-station variance $0.010$, exactly the fine-gauge noise variance $0.1^2$ and no token variance. By extra-token position the gains are $0.0014\pm0.0027$ ($+1$), $0.0001\pm0.0028$ ($+2$) and $0.0001\pm0.0036$ ($+3$): no position effect. Static cumulative transit to $+6$ in this ring is $5.494$ beats for sum 49, $0.006$ beats below $K=5.50$.
2. **The assay works in the same run: sum-48 controls, on their first crossing, go to $+6$.** The two sum-48 clusters give $0.0359\pm0.0074$ (per-station means $0.041$ and $0.031$), matching the per-crossing pickup prediction $q(5)=0.0417$ attenuated as before. The sum-48 minus sum-49 difference is $0.0353\pm0.0075$. The first-crossing split fraction is $0.017$ with bootstrap 95% interval $[-0.09,0.12]$, versus $0.32$ over five crossings in G03-P04.
3. **An intrinsic per-pickup stochastic destination is decisively rejected.** If each pickup independently went to $+6$ with the five-crossing split fraction $0.32$, the first-crossing sum-49 gain would be $0.32\times0.036=0.0115$, $6.4\sigma$ above the observed $0.0006\pm0.0017$. If splitting were a per-repeat all-or-nothing destination, per-station variance would also show excess token variance; it does not. The destination on a pristine profile is deterministic: sum 48 ($5.505$ beats, above $K$) goes to $+6$, sum 49 ($5.494$ beats, below $K$) goes to $+7$.
4. **The mechanism is realised tuning depletion between crossings, and its size is quantitative.** Losing one token at one tuning station ($16\to15$) raises cumulative transit to $+6$ by $(33.07+15)^{-0.697}-(33.07+16)^{-0.697}$ normalised, i.e. $0.0114$ beats — more than twice the sum-49 margin. The probability that a crossing removes a tuning token is of order $1-(1-q(16))^3\approx0.13$ ($q(16)=0.047$), so the fraction of clusters whose realised triplet has been flipped across $K$ grows from $0$ on crossing 1 to $\sim0.13,0.24,0.34,0.42$ on crossings 2–5, averaging $\sim0.2$–$0.3$ over five crossings, as observed in G03-P04 ($0.32$). The attached realised-integer Monte Carlo theory (integer token counts, exit pickup with $q(s)=0.05s/(s+1)$, at most one token carried, drop $K=5.50$ beats later, transit from the *realised* integer profile, independent stochastic rounding of fractional deposits) predicts $0.000$ for sum 49 and $0.041$ for sum 48 in `run_da2532b2d267`, $0.044$ for sum 49 in the five-kiv homogeneous design (observed $0.053\pm0.005$ in G03-P04), $0.041$ absolute for all-$16.5$ triplets (observed $0.037$ in G03-P01) and $0.107$ for single-fractional triplets (observed $0.091\pm0.012$ in G03-P02) — in each case closer than the G02-P12 expected-transit distribution theory, which predicts $0.080$ for five-kiv sum 49.
5. **Theory revision.** The G02-P12 distribution theory is correct in its pickup, carry and transit laws but not in evaluating transit at $E[(33.07+s)^{-0.697}]$: destinations must be evaluated on the realised integer profile, whose one-token steps ($0.011$ beats) straddle the margins that matter. The attached `predict` therefore averages the same token process over realised integer profiles (512 Monte Carlo realisations, fixed seed) for gauge predictions, retaining the distribution theory only for gate-event timings.

## Evidence

Errors are repeat-level standard errors after averaging each pattern's clusters within each repeat. No control run was needed because $+6$ receives no tuning-station drop in this geometry (G03-P03's matched controls confirm $+6\approx0$ absolute), and the sum-48 clusters are in-run controls. Fine gauges were used because gauge noise ($0.1$) is then below token noise for the positive control and exactly accounts for the sum-49 variance. The ring composition (8×49, 2×48) changes the ring mean by $<0.1\%$ from the homogeneous sum-49 ring, i.e. $<0.001$ beats of cumulative transit. Cost was 1982.6 of 2000 credits for the single run.

## Predictions

1. In a one-kiv, two-lap version, the cumulative sum-49 $+6$ gain at 400 beats will be $\le0.01$ (attached theory: $0.005$), not $0.023$ as a constant $0.32$ split fraction predicts; the lap-2 increment will be much smaller than the sum-48 lap-2 increment ($\approx0.04$).
2. The sum-49 split fraction will rise with crossing number, reaching a cumulative $+6$ gain of $0.02$–$0.03$ by four laps (attached theory: $0.025$ at 800 beats), whereas a constant-fraction model predicts $0.046$ by then.
3. A single-fractional triplet $(16.5,16,16)$ on a first crossing will give $+6=\tfrac12(0.036)+\tfrac12(0.000)=0.018\pm0.005$ in this design, since its realised sums are 48 and 49 with probability $1/2$ each.
4. Any design in which tuning stations are crossed before the source pickup that they tune — e.g. a primer kiv that depletes them — will move the sum-49 destination toward $+6$ on the subsequent source crossing, by up to the full per-crossing gain if at least one tuning token has been removed.

## Limitations

This run measures only $+6$ and only the first crossing, so the $+7$ complement on first crossings and the growth curve over crossings 2–5 are inferred from G03-P02/G03-P04 and the attached theory, not re-measured here; Predictions 1–2 are the direct tests. The Monte Carlo theory's absolute sum-48 gain ($0.041$–$0.047$ predicted vs $0.036$ observed here) still shows the $\sim0.01$ attenuation seen in earlier papers, and its per-station predictions carry Monte Carlo error $\sim0.009$ at 512 realisations. Whether one token loss is also sufficient when the tuning station is at $+1$ versus $+3$ (capacity effects on which station can lose the token) is not resolved by the present $\pm0.003$ per-position errors.
