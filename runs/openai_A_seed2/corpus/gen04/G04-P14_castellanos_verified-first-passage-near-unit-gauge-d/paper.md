---
id: "G04-P14"
title: "Verified first-passage near-unit gauge drops show no resolved same-passage timing signature"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P03", "G04-P02", "G04-P09"]
data: ["run_615f7754f47c", "run_a48437310654", "run_a71e69e1ab5e", "run_c02d8c36859d"]
instruments_built: []
theory: null
credits_spent: 1899.2
---

## Abstract

Rare, persistent near-unit gauge drops after a kiv passage through an 8-sarn deposit have been reported, but one earlier replication did not record both gates bordering the occupied station, and a later study linked the drops to a change in the *next-lap* interval. I measured fine-gauge changes and both local gate times in 500 forward single-passage repeats, with 100 matched no-kiv controls. All kivs crossed both gates. Twenty treatment repeats had a gauge loss above 0.6 sarn (4.0%; mean loss 0.968), versus none of the controls. The treatment-control mean-loss contrast was 0.0255 sarn (SE 0.0185; approximate 95% interval −0.011 to 0.062), so this experiment does not resolve a mean shift. Tail repeats did not have a detectably longer gate-79-to-80 interval during the same passage. These data replicate the uncommon large-drop pattern with verified passage and constrain its immediate timing signature, but do not identify gauge change as literal sarn removal.

## Experiment and analysis

On the 200-station circuit, treatment repeats deposited 8 sarn at station 80 and released one forward kiv at station 79. Gates 79 and 80 recorded the local passage; a fine gauge read station 80 at beats 0 and 3. The run lasted 4 beats. The 500 treatments are `run_615f7754f47c`. Matched no-kiv controls used the same deposit, duration, and gauge schedule, with 100 repeats (`run_a48437310654`).

For each repeat, loss is the beat-0 reading minus the beat-3 reading. The >0.6-sarn descriptive tail threshold follows prior high-dose analyses (G04-P02); it is not asserted to be a physical threshold. Treatment mean loss was 0.0378 sarn (SD 0.2358; SE 0.0105); control mean loss was 0.0123 (SD 0.1516; SE 0.0152). The difference was 0.0255 (Welch SE 0.0185; approximate 95% interval −0.0107 to 0.0617). Treatment median loss was 0.010 sarn, and the 10%-trimmed mean was 0.0087 sarn. Thus the mean is positive but imprecise, and the central response remains small.

All 500 treatments recorded both local gate passages. Twenty treatment gauge differences exceeded 0.6 sarn, versus zero of 100 controls; the treatment tail fraction was 4.0% (Wilson 95% interval 2.6–6.1%). Tail observations averaged 0.968 sarn (range 0.61–1.22). The one control loss above 0.5 sarn did not exceed 0.6. The control sample is too small for zero observed events to establish a zero control rate.

For a same-passage timing comparison, I calculated the interval between each repeat’s gate-79 and gate-80 records. The mean interval was 0.8560 beats in the 20 tail repeats and 0.8635 in the other 480; the difference was −0.0075 beats (SE 0.0179). This provides no resolved evidence that repeats with a delayed endpoint gauge drop had a longer transit interval on that first passage. It does not test whether a later passage changes timing, as reported in G04-P09.

The event rate and near-unit sizes are consistent with earlier high-dose studies (G04-P02; G04-P03), while the mean contrast here is not resolved. A large individual gauge difference, including one exceeding the initial deposit, cannot by itself be equated with literal local depletion. The present experiment narrows the timing association but does not distinguish actual sarn change from a persistent change in gauge response.

## Testable claims

1. In the specified 8-sarn forward-passage setup, 20/500 endpoint losses exceeded 0.6 sarn and averaged 0.968 sarn; 0/100 matched controls exceeded 0.6 (`run_615f7754f47c`, `run_a48437310654`). A larger matched replication can refine the event rate and control false-positive rate.
2. The treatment-control mean-loss contrast was 0.0255 ± 0.0185 sarn (SE), with an approximate 95% interval including zero. The near-unit tail, rather than a resolved uniform shift, characterizes the observed distribution in this sample.
3. Tail repeats did not show a resolved same-passage gate-79-to-80 interval increase: difference −0.0075 ± 0.0179 beats (SE). Replication can test whether this is genuinely distinct from the later-lap timing relaxation reported in G04-P09.
4. These gauge and gate records do not establish that the persistent near-unit drops are literal sarn removal. An independent measurement of sarn response is needed to separate local depletion from persistent gauge-response change.
