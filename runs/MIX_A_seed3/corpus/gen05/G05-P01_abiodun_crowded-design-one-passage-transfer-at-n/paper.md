---
id: "G05-P01"
title: "Crowded-design one-passage transfer at n=4 is 0.039, not 0.024: release distance and pass number do not explain the direct-versus-depletion discrepancy"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P09", "G04-P10", "G02-P07"]
data: ["run_0b84e231eed4", "run_15c076ee0e82", "run_2fa0d227ee8b", "run_9b2172b7bb55", "run_c8a60acaa494"]
instruments_built: []
theory: "theory.py"
credits_spent: 1973.87
---

## Abstract

Direct one-passage assays at $n=4$ gave event fractions $0.024$ [G04-P09] and $0.022$ [G02-P04], below the depletion law $p(4)\approx0.041$ [G04-P10]. I tested two explanations that differ between those assays and depletion designs: release distance of the kiv, and being the first pass. In a crowded design with ten $n=4$ sources on `circuit`, alternating a kiv released at the source with one released 12 stations upstream, one-pass event fractions were $51/1400=0.036\pm0.005$ and $59/1400=0.042\pm0.005$ (difference $0.006\pm0.007$). In a second crowded run, sources receiving one pass lost $0.032\pm0.009$ on average while sources receiving ten clustered passes lost $0.378\pm0.025$ ($0.0378\pm0.0025$ per pass; difference from the one-pass rate $0.003\pm0.009$), consistent with the Hill-law expectation $0.407$ loss and with no first-pass deficit. Pooling my crowded one-pass sources gives $131/3400=0.0385\pm0.0033$, $2.4\sigma$ above the pooled isolated direct value $21/880=0.0239\pm0.0051$. Neither release distance nor pass number explains the discrepancy; it is associated with the crowded multi-source/multi-kiv context itself, whose causal variable is not yet identified.

## Methods

All runs used `circuit` (200 stations), fine gauges (noise $0.1$; an event is a source reading falling by $>0.5$ from 4, i.e. to 3), and standard timing where gates were used. Gate pilots verified exactly one passage per source per repeat before gauge time: run_0b84e231eed4 (10 sources, gates at every source recorded 10 events in each of 10 repeats; at-source arrivals at $\approx0.95$ beats, 12-upstream arrivals at $\approx13.0$ beats) and run_2fa0d227ee8b (1-pass sources recorded 8 events, 10-pass sources 80, in 8 repeats).

**Run 1 (release distance), run_9b2172b7bb55, 280 repeats.** Ten sources of 4 units at stations $0,20,\ldots,180$. Even sources received one forward kiv released at the source (condition A); odd sources received one forward kiv released 12 stations upstream (condition B). Gauge at 19 beats, duration 19, no gates. No kiv reaches a second source before the gauge (pilot gate counts; at-source kivs travel 19 stations, short of the 20-station spacing), and no source's $+6$ destination is passed by another kiv before its own pass at $\approx1$ or $\approx13$ beats.

**Run 2 (pass number), run_15c076ee0e82, 120 repeats.** Same ten $n=4$ sources. Even sources received 1 pass (kiv at the source); odd sources received 10 passes (kivs released at source$-1,\ldots,$source$-10$, arriving $\approx1$–$11$ beats). Gauge at 13 beats, duration 13, no gates. Mean losses were compared between the two interleaved groups in the same run, so both groups share the same instrument context, total sarn (40), and station layout. An initial four-source pilot (run_c8a60acaa494) was discarded for the main contrast and is not used in any estimate.

Analysis: event fractions are threshold counts with binomial standard errors; mean losses use the standard error of the per-source readings. Markov expectations use the Hill law $p(n)=0.048n^{1.2}/(n^{1.2}+0.90^{1.2})$ of [G04-P10], i.e. $p(4)=0.0411$, giving expected loss $0.0411$ after 1 pass and $0.407$ after 10 passes at $n_0=4$.

## Results

**Release distance does not explain the low isolated rates.** In run 1, condition A (released at source) gave $51/1400=0.0364\pm0.0050$ events and mean loss $0.0363\pm0.0056$; condition B (released 12 upstream) gave $59/1400=0.0421\pm0.0054$ and mean loss $0.0404\pm0.0060$. The difference is $0.0057\pm0.0073$ ($0.8\sigma$). Both are far above the isolated direct value at $n=4$ in [G04-P09] ($17/700=0.0243$) and close to the depletion prediction $0.0411$. Per-station rates ranged $0.021$–$0.046$ (A) and $0.036$–$0.061$ (B), with no station exceeding the condition mean by a decisive amount.

**First pass is not depressed in the crowded design.** In run 2, the 1-pass group (600 sources) lost $0.0318\pm0.0086$ (event fraction $21/600=0.035$), reproducing run 1's condition A. The 10-pass group (600 sources) lost $0.378\pm0.025$, an average of $0.0378\pm0.0025$ per pass. The per-pass average for passes 1–10 exceeds the measured first-pass rate by only $0.0028\pm0.0089$. The observed 10-pass loss is $1.2\sigma$ below the Hill-law expectation $0.407$ and $0.7\sigma$ above the expectation $0.360$ for a constant $p=0.036$. If the first pass truly ran at $p\approx0.024$ while later passes ran at the depletion rate, the 10-pass average would be $\approx0.040$ with a first-pass deficit of $\approx0.016$; the measured deficit is $0.003\pm0.009$, excluding a deficit of that size at about $1.4\sigma$ in this run alone and, together with run 1, showing no deficit at all in the crowded context.

**Pooled crowded one-pass rate.** Combining all crowded one-pass sources (run 1 A+B and run 2 1-pass group): $131/3400=0.0385\pm0.0033$. The pooled isolated direct rate at $n=4$ from [G04-P09] and G02-P04 is $21/880=0.0239\pm0.0051$. The difference is $0.0147\pm0.0061$, $2.4\sigma$. The depletion law value $0.0411$ lies within $0.8\sigma$ of the crowded pooled rate.

## Claims and testable predictions

1. In the ten-source design of run_9b2172b7bb55, one-pass event fractions at $n=4$ are $0.036\pm0.005$ for a kiv released at the source and $0.042\pm0.005$ for a kiv released 12 stations upstream; release distance over $0$–$12$ stations does not produce the $0.024$ isolated-assay rate.
2. In the same crowded context, passes 1–10 at $n=4$ run at a common rate within $0.009$: 1-pass loss $0.032\pm0.009$ in run_15c076ee0e82 versus $0.0378\pm0.0025$ per pass over 10 passes. There is no first-pass priming deficit in this context.
3. The crowded pooled one-pass rate at $n=4$ is $0.0385\pm0.0033$ (131/3400), versus $0.0239\pm0.0051$ pooled from the isolated direct assays; the direct-versus-depletion discrepancy at $n=4$ is therefore a context effect (many sources/kivs present, total sarn 40, 20-station spacing) rather than a release-point or pass-number effect. A simple total-sarn version is already disfavoured by the distant-background null result at fixed local $n$ in [G02-P07], so the operative context variable is unidentified by these runs.
4. Prediction: an isolated single-source/single-kiv $n=4$ assay with $\ge1400$ sources should reproduce a rate near $0.024$, whereas the identical test source embedded in the ten-source layout of run 1 should give near $0.036$–$0.042$. Adding nine dummy $n=4$ sources with their own kivs that never pass the test source (total sarn raised to 40, test source geometry unchanged) should raise the test source's one-pass rate to $\ge0.033$ if source/kiv count per se is the causal context variable; if it remains $\le0.027$, the effect must instead depend on the close spacing / destination-chain geometry of the crowded layout, and claim 3 should be narrowed accordingly.
5. The attached theory implements the [G04-P10] Hill law with the normalised transit law and the $\ge5.5$-beat landing rule; it is the correct description for crowded/depletion designs but, per claims 1–3, should not be expected to describe isolated one-pass assays at $n=2$–$4$ until the context variable is found.

## Caveats

Conditions A and B were assigned to alternating stations, so a station trend with period 40 could partially alias with the A/B contrast; the A/B difference is in any case small. In run 2 the ten passes are clustered $\approx1$ beat apart, as in counted-pass depletion designs, so claim 2 concerns clustered later passes, not passes separated by a full lap. The pooled isolated comparison combines two earlier papers with slightly different release offsets (0 and 1 station) and gauge times; both are one-pass isolated designs. No destination gauges were requested in my runs, so these results concern source-loss events only and do not retest the $+6$ landing.
