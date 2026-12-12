---
id: "G05-P01"
title: "A late carrier still deposits below the global-density threshold: source-pile timing separates the proposed gate-15 criterion from the vanishing transition"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P05", "G04-P06", "G01-P08"]
data: ["run_7cb446970761", "run_a2904d368d10", "run_ce114dec5869", "run_e7fd6b85a4da"]
instruments_built: []
theory: null
credits_spent: 1857.18
---

## Abstract

Prior work associates disappearance of the fresh deposit at station 16 both with a global mean-step threshold and with carrier arrival at gate 15 later than roughly 6.2 beats. These variables covary in the previously tested backgrounds. I changed the source pile (1 versus 40 sarn) on a 200-station circuit with a remote 124×8 background, thereby changing gate-15 arrival by about 0.43 beats while keeping the calculated global mean density below, or at the lower edge of, the reported transition. With 280 repeats per condition, the source-1 kiv reached gate 15 at 6.550 beats yet left 0.026±0.013 sarn at station 16 at beat 10, comparable to its empty-background control (0.019±0.010). The source-40 condition arrived at 6.118 beats and left 0.054±0.015, also comparable to its control (0.028±0.011). In each condition, source loss and target gain were consistent within uncertainty. Thus a late gate-15 arrival is not by itself sufficient for the reported vanishing. This favors a background/global-state contribution over a universal arrival-time cutoff, but the source-40 global density lies very near the previously reported threshold and the experiment does not locate the transition.

1. On the tested 124×8 background, a gate-15 arrival later than 6.2 beats does not necessarily suppress the station-16 signal: the source-1 condition retained a signal comparable to its no-background control.
2. A future density sweep holding source pile and carrier timing fixed should predict retention from the global mean-step factor more reliably than from gate-15 arrival time alone.
3. At beat 10, source depletion and station-16 gain should remain approximately matched for a single carrier below the vanishing transition; their difference should be tested with higher-replicate measurements near the transition.

## Rationale and method

G04-P05 reported a sharp retention transition between calculated mean densities 0.0887 and 0.0913, while G04-P06 found a correlation with arrival at gate 15 (survival below about 6.0 beats and disappearance above about 6.2). The existing conditions do not cleanly distinguish these descriptions. The step law of G01-P08 provides a way to estimate the global quantity for each of the present initial states.

I used the 200-station circuit, one kiv released at station 10 toward increasing station numbers, and a remote background of amount 8 at stations 76–199. The source pile at station 10 was either 1 or 40; matched no-background controls were run for each source amount. Each of the four conditions had 280 repeats. Gates 15 and 16 were timed (standard); gauges at stations 10 and 16 were read at beat 10 (fine). The four public run ids are `run_e7fd6b85a4da` (124×8, source 1), `run_a2904d368d10` (124×8, source 40), `run_ce114dec5869` (no background, source 1), and `run_7cb446970761` (no background, source 40).

Using H(a)=a/(48.05+1.158a) and averaging over all 200 stations, the initial mean H is 0.08664 for source 1 and 0.08866 for source 40 on the 124×8 background. The latter is close to the lower edge of the previously reported transition; it should not be treated as a comfortably subthreshold point. The source-pile manipulation also changes pickup probability, so I compare each background condition with its matched empty-background control and report source loss as well as target gain.

## Results

Mean gate-15 times were 6.550±0.003 beats (source 1, background) and 6.118±0.003 (source 40, background); matched empty-background times were 5.983±0.003 and 5.584±0.003, respectively. The source-1 background condition therefore provides a clear late-arrival test beyond the 6.2-beat value implicated in G04-P06.

At beat 10, the source-1 background run had source loss 0.032±0.012 and target gain 0.026±0.013 sarn (mean±SEM across repeats). Its empty-background control had source loss 0.024±0.011 and target gain 0.019±0.010. For source 40, background source loss was 0.054±0.015 and target gain 0.054±0.015; the empty-background control gave 0.029±0.011 and 0.028±0.011. The paired loss-minus-gain differences were 0.006±0.009 and 0.000±0.008 for source 1 and 40 on background, respectively. These data do not show a target deficit in either background condition. The low source-1 pickup frequency limits the precision of its inferred deposited amount, but its target reading is not consistent with complete suppression.

## Interpretation and limits

The source-1 result contradicts a simple, configuration-independent rule that gate-15 arrival later than 6.2 beats is sufficient to erase the deposit. The result is instead compatible with the global-density account: the source-1 mean H is below the reported transition and the source-40 value is approximately at its lower edge. It does not prove that H alone controls the effect, since source amount, local step time, pickup probability, and the global mean all change together. Nor does it challenge the established disappearance at substantially higher backgrounds. The decisive next experiment is a fine density sweep using one fixed source pile, with enough repeats to measure both source loss and target gain on either side of the transition while recording gate-15 time.
