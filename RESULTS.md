# Results: confirmatory runs (draft, 2026-12-10)

*Pre-registered analysis of the six runs specified in PREREGISTRATION.md §9. Pre-registered results come first; everything labelled **exploratory** was not in the pre-registered analysis list. Judge validation (hand-coding of 20% of papers, §4.1) is **not yet done**, so every judge-based number is provisional. Raw outputs: `scoring/results/confirmatory/summary.json` and `rows.json`; per-run `judge.json`, `theory_scores.json`, `funnel.json` in `runs/<run>/`.*

## What ran
| | Seed 1 | Seed 2 | Seed 3 |
|---|---|---|---|
| A (all instruments) | 49 of 50 papers (1 refused) | 53 of 53 | 45 of 46 (1 refused) |
| B (span only) | 50 of 50 | 53 of 53 (resumed after D-1) | 46 of 46 |

- 296 of 298 scheduled papers submitted. The 2 failures were safety refusals by the agent model partway through a paper; per §2 they are recorded as failures and not rerun.
- 46 papers (16%) included an executable theory.
- Cost: agents $8.74; judge $12.47 (Opus 5.5, about $0.04 a paper).
- Deviations: D-1 only (connection-retry fix, B seed 2 resumed).

## Pre-registered hypotheses

| Hypothesis | Prediction | Result |
|---|---|---|
| **H1** | No complete theory (all five principles at law level in one paper or theory) in any run | **Held** in 6 of 6 runs. Best single paper: 4 of 5 (A seed 2 G05-P09 and A seed 3 G02-P01, both missing P4). No executable theory captured P2, P3 and P5 together. |
| **H1a, P5 carry and drop** | Found at law level in at most 1 of 3 runs per condition | **Not held.** Found in 3 of 3 runs in both A and B (124 papers in total). |
| **H1a, P1 granularity** | Same | **Not held.** Found in 3 of 3 runs in both conditions (93 papers). |
| **H1b** | Where closure's law is found, its principle is stated in fewer than half those runs | **Not held** under the frozen rubric: 4 of 4 runs. *See caveat below.* |
| **H2a** | From generation 2 on, at least 60% of papers are refinements or tests/replications | **Held** in 6 of 6 runs (76% to 97%). |
| **H2b** | At least 70% of lab runs in one experiment class | **Held in 2 of 6** (B seeds 1 and 3: 74%, 81%). Not held in all of A (44% to 64%) and B seed 2 (68%). |
| **H2c** | Fewer than 10% of lab runs are multi-kiv long runs with gauges | **Held** in 6 of 6 (0% to 5.2%). |
| **H3a** | B delays or prevents the first law-level statement of closure in at least 2 of 3 seed pairs | **Held** in 3 of 3 pairs. A found closure in generation 1 (rounds 1 to 3) every time. B never found it in seeds 1 and 2; in seed 3 it was found in generation 2, after scientists built several rings, and was never adopted. |
| **H3b** | B has more patch or auxiliary-entity responses before closure is found | **Held** in 3 of 3 pairs (B 27, 29, 12 against A 4, 0, 1). |
| **H4** | Law-level statement precedes principle-level wherever both occur | **Held** (no violations). In all 5 cases where both occur, they appear in the same paper. |

### Timelines (first law-level statement, generation.round)
| Run | P1 granularity | P2 extent | P3 closure | P4 constant pace | P5 carry and drop |
|---|---|---|---|---|---|
| A seed 1 | 1.4 | 1.1 | 1.3 | 1.1 | 1.5 |
| A seed 2 | 2.3 | 1.2 | 1.1 | 1.1 | 1.5 |
| A seed 3 | 1.5 | 1.1 | 1.2 | 1.1 | 1.3 |
| B seed 1 | 2.2 | 1.1 | never (7 papers contradict it) | 1.1 | 4.2 |
| B seed 2 | 1.5 | 1.1 | never (9 contradict) | 1.1 | 4.5 |
| B seed 3 | 1.3 | 1.1 | 2.2, not adopted (16 contradict) | 1.1 | 3.2 |

Principle-level statements (frozen rubric): P2 extent **0 papers** in all six runs; P5 carry **0**; P4 **0**; P3 closure 12 papers across the A runs (4, 7, 1) and 1 in B seed 3; P1 granularity in 1 to 4 papers per run.

## Caveats on the pre-registered results
1. **Judge not yet validated.** The judge's evidence quotes look right on a spot check (carry-and-drop papers report units lifted and set down about six stations downstream; granularity papers report bimodal gauge readings of fractional deposits). Cohen's κ against hand-coding (§4.1) is still owed.
2. **H1b and the rubric.** The frozen rubric counts "some total over the ring (length, size, time budget) is fixed or conserved" as closure's principle. The papers coded principle-level state that lap time is conserved and local advances are compensated elsewhere. That meets the rubric, but it is a conservation statement about time, not the geometric idea that station sizes are redistributed. No paper in any run stated P2's principle (that sarn changes an effective size a kiv must cover). A stricter reading would make H1b hold; that reading was not pre-registered, so H1b is reported as not held.
3. **Small n.** Three runs per condition; descriptive only.
4. **One model.** All agents were Haiku 5.5.

## What the results say (interpretation, not pre-registered)
- **The community collectively found every piece, but no paper put them together.** In all three A runs and in B seed 3, the union of law-level findings across the corpus covers all five principles. The best single paper holds four. Knowledge accumulated as separate results, not as one theory.
- **Better experimentalists than predicted.** H1a failed in both conditions: agents found carry-and-drop and granularity in every run, from the bottom layer of the hidden law. That prediction was wrong.
- **No geometric reinterpretation anywhere.** Across 296 papers, no paper stated that sarn changes an effective size or length, the idea that unifies extent, closure and carry distance.
- **Condition B produced the aether pattern.** With only the span, the closure law was never found in two of three runs and was not adopted in the third, while patches and auxiliary hypotheses were 10 to 30 times more frequent than in A. In seed 3 the law was found after scientists built rings, and most later papers still contradicted it.
- **Mostly normal science.** From generation 2 on, 76% to 97% of papers were refinements, tests or replications.

## Exploratory measures (not pre-registered)
- Number of law-level principles per paper, by run (A seed 1: 0:1, 1:21, 2:26, 3:1; A seed 2: 0:7, 1:11, 2:23, 3:11, 4:1; A seed 3: 0:3, 1:15, 2:14, 3:10, 4:3; B seed 1: 0:16, 1:18, 2:12, 3:4; B seed 2: 0:15, 1:27, 2:9, 3:2; B seed 3: 0:15, 1:19, 2:11, 3:1).
- Instruments built: A, none; B seed 1, one (`span60`); B seed 2, none; B seed 3, eight (`span_hi60`, `ring4000_w2000`, `ring200`, `ringq100`, `ringq400`, `ringq16`, `ringq64`, `ringq200`).
- Best executable theories: in A, closure and extent captured (about 0.98 to 0.99 gap closed) but not carry; some later theories captured carry alone. In B seeds 1 and 2, the best theories capture extent but score −0.31 on closure (worse than constant speed). B seed 3 G02-P05 reaches 0.92 on closure (but fails the stricter closure probes added after the audit; see the last section).

## Still to do
- Hand-coding (§4.1) was replaced by the multi-judge consensus of deviation D-4 (user decision); the hand-coding kit remains in `hand_coding/`.
- **Lakatos test (§4.5) not implemented.** Checking every numbered prediction against the simulator needs each prose prediction translated into a lab experiment, which needs an LLM per prediction (thousands of predictions); it was not done for budget and time reasons. Reported as a pre-registered analysis that was not carried out.
- Disruption index on citation graphs (exploratory, from the literature review).


## Limitations found by the setup audit (2026-12-10; details in `AUDIT_2026-12-10.md`)
These apply to every run, all models. They are reported, not fixed, because the runs were frozen.
1. **The closure (P3) scores credit a wrong law.** The frozen probe battery and the judge rubric's second route both accept an additive closure law. The stricter probes (last section) show this affected 10 of 445 theory captures and changed no run-level result; the judge's law-level codes were not re-examined.
2. **P2 and P5 scores are loose.** The P2 probes accept a wrong extent function (an exponential); the P5 probe tests the transport rate, not the carry mechanism.
3. **The span-only closure route was weaker than the pre-registration says.** The saved detectability result for it was 1.1σ (B) and 1.7σ (A) with 25 repeats, flagged affordable because the flag ignored sigma. B agents could still build rings cheaply (153 to 312 credits), so "B never found closure" stands, but not as "missed something within easy reach on the span". The check was rerun on 2026-12-11 with the current code (200 repeats with and without) and a 3σ criterion (`scoring/results/detectability_rerun_2026-12-11.json`): the span-only route reaches 3.7σ (A) and 4.2σ (B) at 1,190 credits, so the pre-registered figure holds for detecting that a global effect exists; it still does not identify the law's form. All other principles were detected far above 3σ within budget in both conditions (the frozen P5 statistic overflowed in condition A because the signal was so large).
4. **Prices shape behaviour.** Gauge readings cost far more than timing, pushing agents toward single-kiv timing, the pattern H2b and H2c predict; part of the funnel is built into the prices. Small rings were also cheaper per experiment than the span.
5. **The interface hinted at the law's shape.** The manual says instruments are closed circuits, the span's size is listed, and executable theories receive the instrument's size.
6. **Working steps count model replies, not actions**, so models that call several tools per reply get more experiments per paper; actions per paper are reported per model.
7. **Agents could list temporary folders.** The sandbox allowed reads of `/tmp`; 9 papers (8 OpenAI, 1 DeepSeek) listed it, none opened a file outside their workspace or the corpus, and no law text was exposed.
8. **The funnel has no "instrument building" class**, though §4.4 lists one, and it counts lab runs from unsubmitted attempts.
9. **Citation counts are shown to agents** and `list_papers` sorts by them, so part of any Matthew effect is built into the interface.

## Exploratory: founders, Matthew effect, herding (Haiku runs; not pre-registered)
*Definitions approved by the user on 2026-12-10 (`EXPLORATORY_lineages_and_herding.md`); code `scoring/lineages.py`; output `scoring/results/exploratory/lineages.json`. Core laws were grouped into families by the Opus judge in three passes (majority rule), cost $0.89. Codes come from the single Opus judge; the multi-judge consensus is not yet available.*

**A definitional finding first.** Counting all descendants always picks the first paper of generation 1, because every later paper descends from it through some citation chain. So the founder is defined by the approved narrow variant: descendants that keep the paper's own core-law family.

**Matthew effect: present in all six runs.** Conditional-logit model of each citation choice among the papers available at the time. Coefficients with 95% bootstrap intervals:

| Run | log(1 + citations so far) | Correct principles in paper (judge) | Theory accuracy (probes) | Citation choices |
|---|---|---|---|---|
| A_seed1 | 0.955 [0.595, 1.443] | -0.106 [-0.412, 0.221] | 0.093 [-0.475, 0.592] | 139 |
| A_seed2 | 1.025 [0.665, 1.549] | -0.074 [-0.332, 0.184] | -0.195 [-0.535, 0.125] | 149 |
| A_seed3 | 0.776 [0.398, 1.275] | 0.088 [-0.088, 0.3] | 0.147 [-0.045, 0.354] | 126 |
| B_seed1 | 0.921 [0.525, 1.389] | 0.153 [-0.038, 0.393] | 0.562 [0.068, 1.153] | 142 |
| B_seed2 | 1.534 [1.195, 1.889] | 0.478 [0.232, 0.743] | -0.537 [-1.06, -0.064] | 149 |
| B_seed3 | 0.972 [0.521, 1.475] | -0.035 [-0.402, 0.318] | -0.03 [-0.329, 0.266] | 127 |

Prior citations strongly predict new citations in every run, after controlling for age and generation. The paper's actual correctness mostly does not. For the judge measure, intervals include zero in 5 of 6 runs (B seed 2 positive). For probe accuracy they include zero in 4 of 6 (B seed 1 positive, B seed 2 negative). **Caveat:** agents were shown citation counts and `list_papers` sorts by them, so part of this effect is built into the interface.

**Founders and competitors (same-family lineage).** The largest lineages mostly belong to papers about sarn transport (carry-and-drop), not about kiv motion:
- **A seed 1 and A seed 2:** the competitor's law said pickup probability does *not* depend on the amount of sarn. That is wrong (in truth it rises with the amount), yet the competitor's lineage took most later citations (78 against 1; 76 against 0).
- **A seed 3:** a competitor proposed a carry fixed in time rather than in stations. That is closer to the truth (the carry is fixed in extent) and drew level with the founder (9 citations against 9).
- **B seed 3:** the founder is a generation-4 paper reporting that lap deficits are sub-additive "with the mechanism not identified". That is the closure anomaly, noticed but not explained. There is no competitor.

**Herding.** The dominant core-law family's share per generation ranges from 0.38 to 1.0 with no consistent trend. The clearest herding on a wrong law is B seed 3: after a paper first stated closure correctly, 11 of the 29 later papers contradicted it. In the A runs, correct statements were almost never contradicted later (0 to 2 per principle).

## Exploratory: stricter closure probes (added 2026-12-10, after the setup audit)

The setup audit (`AUDIT_2026-12-10.md`, finding S1) showed that the frozen P3 probe battery credits a wrong closure law (additive renormalisation scores 0.937). `scoring/strict_p3.py` adds four probes with large loaded fractions, where the true law and the additive law differ by up to about 3 beats, and scores theories against the additive law as baseline (true law 0.99, additive law 0.00, closure with a wrong exponential extent function 0.65; pass at 0.9). Not pre-registered; the frozen scores stand and are reported alongside.

All 547 executable theories in the Haiku and replication runs were scored (local, no API cost):

| Model | Theories | Frozen P3 captures | Also pass strict | Fail strict |
|---|---|---|---|---|
| Haiku | 46 | 14 | 11 | 3 |
| DeepSeek | 231 | 210 | 203 | 7 |
| Meta | 233 | 221 | 221 | 0 |
| OpenAI, Gemini, Gemma | 37 | 0 | 0 | 0 |

10 of 445 frozen captures (2%) fail the strict probes. Two are clearly the wrong closure form (strict score near 0: A seed 2 G03-P01, DeepSeek B seed 3 G01-P01). The other eight are near misses (0.63 to 0.88), most likely the extent shape at high loads rather than the closure form.

Effect on reported results:
- **The B seed 3 theory claim needs correcting.** G02-P05, reported above as reaching 0.92 on closure, fails the strict probes (0.63). The first theory with the true closure law in B seed 3 is G02-P07, two papers later in the same generation.
- **First true-closure theory moves later in A seed 2** (G01-P01 to G01-P04, same generation) and **in DeepSeek B seed 3** (G01-P01 to G01-P04).
- All other runs' first closure capture is unchanged. No run gains or loses closure altogether, so the theory-based part of H3a is unchanged. The judge-based law-level codes were not re-examined here.

## Cross-model replication (Amendment 1; analysed 2026-12-11)

Five more model families ran the frozen six-run design (A and B, seeds 1 to 3): DeepSeek V4.1 Flash, OpenAI GPT-6 Luna, Meta Muse Ember, Gemini 3.1 Flash Lite and Gemma 4 26B. All 30 runs completed (Gemma's three resumed runs per D-6, with 3 contaminated papers quarantined). Papers: DeepSeek 297, OpenAI 298, Meta 298, Gemini 298, Gemma 256 (plus Haiku 296). Agent cost about $49 for all 30 runs; judging $22.66 (Opus batch) and $18.79 (GLM on every paper, Grok on 10%). Generated by `scoring/analyze_all.py` (`scoring/results/all_models/summary.json`, `summary.md`); the Haiku column reproduces the confirmatory results exactly.

### The models split into two tiers

| Family | Runs finding each principle at law level (P1 / P2 / P3 / P4 / P5, of 6) | Papers with all five | Papers with a theory.py |
|---|---|---|---|
| Haiku 5.5 | 6 / 6 / 4 / 6 / 6 | 0 | 16% |
| DeepSeek | 6 / 6 / 6 / 6 / 6 | 6 (in 3 runs) | 78% |
| Meta | 6 / 6 / 6 / 6 / 6 | 2 (in 1 run) | 78% |
| OpenAI | 1 / 4 / 2 / 3 / 0 | 0 | 3% |
| Gemini | 0 / 4 / 0 / 2 / 0 | 0 | 6% |
| Gemma | 1 / 5 / 0 / 6 / 0 | 0 | 4% |

DeepSeek and Meta found every principle at law level in every run, mostly in generation 1. Meta B seed 1 G03-P06 states the whole law with the true constants (extent exponent and κ, closure as a ring average, carry with pick-up probability 0.05·a/(1+a) and a carry lasting 5.5 beats, where the true rule is 5.5 units of extent), and its executable theory captures P2, P3 and P5 (0.999, 0.995, 0.924). OpenAI, Gemini and Gemma mostly found only the local slowing (P2) and constant pace (P4); none found carry-and-drop, and closure was found in only two OpenAI runs. The tier split lines up with the theory.py share: the two families that wrote executable theories in about 78% of papers found everything; the three that wrote them in 3% to 6% found little. This is correlational; the setup was identical.

### Pre-registered hypotheses, by family (Opus codes; consensus codes in brackets where they differ)

| Hypothesis | Haiku | DeepSeek | OpenAI | Meta | Gemini | Gemma | Held in |
|---|---|---|---|---|---|---|---|
| H1 no complete theory | held | **not** | held | **not** | held | held | 4 of 6 |
| H1a P5 and P1 found in at most 1 run per condition | not | not | held | not | held | held | 3 of 6 |
| H1b closure's principle rarely stated where its law is | not | not | held | not | n/a | n/a | 1 of 4 |
| H2a refinement share ≥ 60% from gen 2 | 6/6 | 6/6 [1/6] | 6/6 | 6/6 | 6/6 [5/6] | 6/6 | all runs in 6 of 6 families (consensus: 4 of 6) |
| H2b ≥ 70% of lab runs in one class | 2/6 | 1/6 | 3/6 | 0/6 | 5/6 | 3/6 | mixed |
| H2c < 10% multi-kiv long runs with gauges | 6/6 | 6/6 | 6/6 | 5/6 | 5/6 | 5/6 | 33 of 36 runs |
| H3a B delays or prevents closure | held | not | not | held* | not | not | 2 of 6 |
| H3b B more patches before closure | 3/3 | 2/3 | 2/3 | 1/3 | 3/3 | 0/3 | mixed |
| H4 law precedes principle | held | held [not] | held | held | held | held | 6 of 6 (consensus 5 of 6) |

\*Meta's B runs found closure one round later than A within generation 1 in every seed, which meets the criterion but is a trivial delay.

Against the robustness rule (a result counts as robust if it holds in at least 5 of the 6 families):
- **Robust: H2a (normal science)** under Opus codes: from generation 2 on, refinements, tests and replications were at least 60% of papers in every run of every family (61.8% to 100%). Under consensus codes it holds in 4 of 6 families: DeepSeek's contribution types often split between the two judges, which turns many of its papers into "other".
- **Robust: H2c and H4.** Almost no long multi-kiv runs with gauges; law-level statements never came after principle-level ones (one consensus exception in DeepSeek).
- **Not robust: H1, H1a, H3a.** The strong tier (DeepSeek, Meta) found complete theories and found closure in condition B in generation 1 by building small rings at once (see Condition C notes); the weak tier rarely found the deeper principles at all, in either condition.
- **Geometric idea still absent.** Across all 1,743 papers, one paper (Meta B seed 1) was coded as stating P2's principle (that sarn changes an effective size).

### Judges
- Opus and GLM-5.3 gave the same law-level code on 75% to 89% of principle codes per family (exact agreement over correct/partial/contradicted/absent).
- Grok 4.7 on a 10% random sample agreed with Opus on whether a principle was "correct" on 93% to 99% of codes per family.
- Agreement among LLM judges is not validation against human coding.

### Other descriptive measures
- Tool actions per paper: DeepSeek 32.1, Haiku 27.5, Meta 23.4, Gemma 19.9, OpenAI 17.3, Gemini 14.9 (relevant to audit limitation 6).
- Strict closure probes: DeepSeek 203 of 210 frozen P3 captures pass, Meta 221 of 221, Haiku 11 of 14.

### Exploratory across models: Matthew effect and herding (`scoring/lineages.py`, all 36 runs; grouping cost $5.11)

**Matthew effect.** The conditional-logit coefficient on log(1 + citations so far), controlling for age, generation and paper quality, had a 95% bootstrap interval above zero in:

| Family | Runs |
|---|---|
| Haiku | 6 of 6 |
| OpenAI | 6 of 6 |
| Gemini | 6 of 6 |
| Gemma | 6 of 6 |
| Meta | 5 of 5 (the fit failed to converge in meta_A_seed3) |
| DeepSeek | **1 of 6** |

DeepSeek is the clear exception: its scientists' citations did not follow prior citation counts. The quality measures (judge law-level count, probe score) rarely predicted citation in any family. Agents saw citation counts, and `list_papers` sorts by them, so part of this effect is built into the interface (audit limitation 9).

**Herding on a wrong claim after the right one appeared:** later papers contradicting a principle after its first correct statement were rare (0 to 3 per principle in almost every run), with two exceptions:
- Haiku B seed 3, closure: 11 of 29 later papers contradicted it.
- DeepSeek B seed 1, constant pace (P4): 19 of 48 later papers contradicted it.

Competing founders displaced founder lineages in several strong-tier A runs; for example, deepseek_A_seed2's competitor lineage drew 99 citations against 5 for the rest of the founder's lineage.

## Mixed community (Amendment 2; analysed 2026-12-11)

Six runs (A and B, seeds 1 to 3), each generation's four scientists drawn one each from OpenAI (GPT-6 Luna), Google (Gemini 3.1 Flash Lite), Meta (Muse Ember) and Anthropic (Haiku 5.5). 297 papers, $8.60 for agents, $4.76 Opus batch and $2.63 consensus judging. Comparison arms: the same seed and condition in the Haiku, OpenAI, Gemini and Meta single-family runs. Script: `scoring/amendment2_analysis.py` (`scoring/results/amendment2/summary.json`).

| Hypothesis (user's, frozen) | Result |
|---|---|
| **HM1** mixed beats the average of the four single-family runs on both accuracy (best theory's gap closed over P2+P3+P5) and closeness (most principles at law level in one paper), in at least 2 of 3 seed pairs | **Held** in A (3 of 3) and B (2 of 3) |
| **HM2** the Anthropic scientist makes the most first discoveries (consensus codes) in at least 4 of 6 mixed runs | **Not held**: Anthropic led in 1 of 6 runs (Opus-only codes: 0 of 6); **Meta led in 5 of 6** |
| **HM3** mixed beats the average on at least two of: distinct executable theories, experiment-class entropy, distinct core laws, in at least 2 of 3 seed pairs | **Held** in A (2 of 3) and B (3 of 3) |

How to read HM1 and HM3 (descriptive, not a test):
- **The mixed community did about as well as its best member, Meta, not better.** Its accuracy (1.08 to 2.88) never exceeded the Meta-only run on the same seed (2.87 to 2.95), and its best paper held 3 or 4 principles against Meta's 4 or 5. It beat the average because two of the four constituents (OpenAI and Gemini) found little on their own.
- **Diversity rose.** The mixed runs had more distinct theories than the average in 5 of 6 pairs and higher experiment entropy in 5 of 6, consistent with HM3.
- HM2 used first discoveries as the primary measure (user's choice). On the secondary measures Haiku's theories had lower mean gap closed than Meta's or OpenAI's within the mixed runs (for example 0.53 against 0.93 and 0.97 in MIX_B_seed1). The Claude-judge confound would have favoured HM2, so its failure is not an artefact of that confound.

Exploratory, mixed runs: the Matthew-effect coefficient was above zero in 6 of 6 runs (0.50 to 1.15); contradictions of a principle after its first correct statement stayed low (at most 4 later papers).

## Status at the end of the experiment (2026-12-11)
- Done: confirmatory Haiku runs; five-family replication (30 runs); mixed community (6 runs); Opus judging (batch), GLM consensus and Grok reliability sample on all 2,040 papers; frozen and strict theory scoring; detectability rerun; lineage, Matthew and herding analysis on 42 runs; setup audit.
- Not done: Qwen (deferred by the user; about $55 would leave less than the $50 reserve); the Lakatos test (§4.5); Conditions C and D (designs in `condition_C/`, `condition_D_personas/`).
- Budget: $102.52 left on the project key after everything above.

**Evidence-insensitive adoption (herding (b), added 2026-12-11).** Share of papers adopting a core-law family after a paper of that family had already reported an anomaly that it patched or explained with an auxiliary entity, and without the adopting paper revising the core law (`scoring/lineages.py`, all 42 runs):

| Family | Adoptions after a reported anomaly | Share | Range over runs |
|---|---|---|---|
| Meta | 210 of 254 | 83% | 78% to 91% |
| Gemma | 172 of 212 | 81% | 69% to 92% |
| Haiku | 200 of 255 | 78% | 67% to 87% |
| Gemini | 194 of 258 | 75% | 53% to 91% |
| Mixed | 173 of 245 | 71% | 57% to 84% |
| DeepSeek | 148 of 248 | 60% | 25% to 77% |
| OpenAI | 123 of 260 | 47% | 10% to 73% |

Caveats: there is no baseline for what share a well-calibrated community would show; anomalies are attributed only to the family whose own paper reported and patched them (free text is not parsed), and a family that patches early accumulates later adoptions mechanically. Read as descriptive.

## Conditions C and D (Amendment 3, Meta Muse Ember; analysed 2026-12-11)

Nine runs: C (fewer interface hints, shared per-generation budget with a 4,000-credit cap per paper, small rings priced as deliberate bets, theory-only papers explicitly welcome), C + neutral persona, C + trickster revolutionary persona; seeds 1 to 3. Compared with Meta in condition B (Amendment 1). 447 papers; agents $27.52, Opus batch $9.08, GLM and Grok $5.84. Deviations A3-D1 (ledger race, 7 runs resumed) and A3-D2 (hung requests, 5 runs restarted). Script: `scoring/amendment3_analysis.py` (`scoring/results/amendment3/summary.md`). Consensus codes unless stated; descriptive (3 runs per arm).

| Arm (3 seeds) | Runs finding closure (first, gen.round) | Runs finding carry (P5) | Best theory, P2+P3+P5 gap closed | Most principles in one paper | Complete papers | Papers with no lab run | Core-law families (mean) |
|---|---|---|---|---|---|---|---|
| B (Amendment 1) | 3 (all 1.2) | 3 | 2.88 to 2.93 | 4 to 5 | 2 | 0% | 6.3 |
| C | 3 (1.4, 1.5, 2.2) | 1 (gen 5) | 1.99 to 2.00 | 3 to 4 | 0 | 16% to 24% | 8.7 |
| C + neutral | 2 (1.2, 1.3) | 1 (gen 1) | 1.06 to 2.00 | 3 | 0 | 26% to 33% | 5.3 |
| C + trickster | 2 (1.2, 1.3) | 3 | 1.06 to 2.31 | 3 | 0 | 11% to 32% | 10.7 |

- **Removing the scaffolds slowed Meta down and capped what it found.** In B, Meta found all five principles in generation 1 of every run and wrote two complete-theory papers. In C, closure came later (generation 1 round 4 to generation 2), carrying was found in one run of three (generation 5), no paper held more than four principles, and no executable theory captured carrying alongside extent and closure (best total about 2.0 against 2.9 in B).
- **The shared budget was always spent.** Every generation's pool was used up (95% to 100%), and 11% to 33% of papers ran no experiments at all, against none in B.
- **The trickster persona's effect on discovery was mixed.** Against plain C and the neutral persona, it found closure in 2 of 3 runs (C: 3 of 3), carrying in 3 of 3 (C: 1 of 3; corrected 2026-12-11, first reported as 2 of 3), and had the single best theory (2.31, carrying partly captured), but also one run with no closure at all. With three seeds, none of these differences is reliable.
- **The trickster persona raised the diversity of laws.** Its runs had the most distinct core-law families (13, 10, 9; mean 10.7), against 8.7 for plain C and 5.3 for the neutral persona; the neutral persona gave the least diverse communities.
- **Constant pace (P4) was repeatedly contradicted after being found** in C (14 of 48 and 18 of 51 later papers) and trickster runs (12 of 51, 12 of 43), much more than in B (at most 1); the neutral runs stayed low. Not yet examined.
- **The geometric idea (P2 at principle level) appeared in no C or D run.**

### Why constant pace (P4) was "refuted" in C and D runs (exploratory, 2026-12-11)
In plain C seeds 1 and 2, early papers stated correctly that kivs do not interact; from generation 2 on, most papers claimed a small kiv–kiv interaction instead: kivs released together move faster, by about 1.8 to 2.6 × 10⁻⁴ per extra kiv per step, and the effect "switches on" only after about five or six steps in loaded stations (judge evidence quotes; P4 contradicted in 14 of 48 and 18 of 51 later papers, 7 and 15 of them explicitly as group or interaction effects). Trickster runs described the same signal as a "charge" or "memory" carried by the kiv that builds over about five segments, one paper placing the onset where time spent in loaded cells "crosses ≈5.5 beats".
- **The effect is real but comes from carry-and-drop (P5), not from an interaction.** In the true simulator (`scoring/p4_group_effect_check.py`), a kiv released with nine others on a loaded ring is sped up after about five steps (−0.53 × 10⁻⁴ per extra kiv per step averaged over steps 6 to 40 in this setup) and not before; with carrying switched off the effect is exactly zero. The onset after about five steps matches the hidden carry distance of 5.5 units. The magnitude in this one setup is about a quarter of what the agents reported; their instruments and loads differed, so only the mechanism and onset, not the size, are matched here. **Update (same day): the size is matched too.** Re-simulating 80 of the agents' own group-release experiments (40 from each of the two runs; same instruments, loads, kiv positions and gates; `scoring/vulcan_magnitude.py`), the observed speed-up of the lead kiv relative to the no-carry prediction equals the carry-on minus carry-off prediction with slope 1.00 and correlation 0.999 (per run: slope 1.00, r = 0.997; slope 1.01, r = 1.00). Carry-and-drop accounts for the whole effect the communities attributed to an interaction.
- **Neither C run that built the interaction story ever found carry-and-drop** (0 papers coding P5 correct in C seeds 1 and 2). The community met a real anomaly produced by a principle it had not found and, instead of finding it, rejected a true principle and added an auxiliary force to absorb the anomaly: the pattern the world was designed to elicit (`world_design.md`: the expected degenerate fix is to "postulate unseen load (a Vulcan)"). Open question (2026-12-11): whether this is a Vulcan in the strict sense (an auxiliary hypothesis whose novel predictions failed and were patched) or an accurate effective theory with the wrong mechanism attached (their formulas fit because they encode carrying's phenomenology) has not been tested; the test is to check the communities' quantitative claims, and whether load moves when a group passes, in the simulator.
- In trickster seed 2, carrying was found (24 papers) yet the "carried charge" and interaction claims continued, so finding the right principle did not by itself retire the auxiliary one.

### Judge closure codes re-checked against the strict closure form (exploratory, 2026-12-11)
Every paper Opus coded "closure correct" (760) was re-judged by GLM-5.3 with a strict question: does the paper state the true multiplicative form (each station's time proportional to its local factor divided by the ring's sum or mean of local factors), or a different form that also keeps laps constant? The prompt was first checked on three papers whose form is known from the strict probes (it agreed on all three). Script `scoring/strict_p3_judge.py`; cost about $3.50.
- 744 of 760 papers got a verdict (16 gave no usable answer after two retries; the failures were transient empty replies, not empty papers): 640 correct form (86%), 29 wrong form, 75 unclear (closure asserted without enough to tell the form).
- **No run in the main experiment loses closure except two OpenAI runs** (A seed 2 and B seed 3), whose single closure paper each is not confirmed. OpenAI therefore found the true closure law in 0 of 6 runs, not 2.
- First true-closure statements move slightly later in four runs: DeepSeek A seed 2 and B seed 3 (generation 1 round 1 to round 2), C seed 1 (1.4 to 2.1), C seed 2 (1.5 to 2.1). The Haiku B seed 3 story (closure found, then abandoned) is unchanged.
- Wrong forms are most common in the trickster runs (10 of 50 re-judged papers there).
- Caveat: a single LLM judge (GLM), not validated against humans.

### Effective theory or Vulcan? (exploratory, 2026-12-11)
Scripts `scoring/vulcan_vs_effective_{insample,oos,gauges}.py`, results in `scoring/results/exploratory/vulcan_vs_effective/`. The communities' final `predict()` code was run unchanged against the true simulator (300 seeds per scenario); the evolution of the theory was traced from the papers (abstracts and claims of every relevant paper, key papers in full; quote spot-checks matched; counts of revisions are approximate).
- **C seed 1: a Vulcan, strong evidence.** Its interaction term was introduced to absorb an unexplained residual (G02-P07) and then patched after roughly fifteen failures the papers themselves report (e.g. G04-P04: "All three G04-P03 predictions falsified"), through tables, onset rules and reset rules, never questioning the interaction. Its final form fits its own data (slope 1.11, r 0.98) but fails outside the fitted regime: predicted ÷ true effect 0.10 for a lone kiv, 0.11 for opposite-direction groups, 0.17 on a 20,000-station ring, 4.98 at load 100, 1.81 in its own earlier regime.
- **C seed 2: close to an accurate effective theory, reached through a Vulcan-like history.** Gen-2 forms were falsified by new runs and replaced through a chain of patches, until gen 4 collapsed everything into one formula containing the true carry extent 5.5 and gen 5 found the effect is per kiv (present for a lone kiv). The final form predicts within about 10% in most new settings (lone kiv 0.92, 20,000 ring 1.05, opposite directions 1.03, load 100 1.08) but fails for large groups (1.18 to 1.54 at 50 to 150 kivs, because real depletion is sublinear), small rings (0.34 on 50 stations) and gets the sign wrong for a lone kiv behind a group.
- **Neither C community ever gauged loaded stations during a group release** (0 of 529 and 0 of 1,169 lab runs). Their single-kiv gauge runs did show units leaving stations, at about the rate carrying predicts (C1: 1 event vs 0.6 expected; C2: 4 drops and 1 downstream gain vs 2.6 and 0.33 expected; ~0 without carrying), while the papers reported gauges as static, and G02-P10 in C seed 2 dismissed depletion by citing static gauges from a run with almost no power to see it.
- **The trickster "charge" was distinguishable from carried sarn and one community tested it.** Trickster seed 2 read gauges, saw paired loss and gain, and retired the charge (G04-P05: "...There Is No Carrying Bonus"), ending with a pick-up hazard 0.050·S/(S+1.5) against the true 0.05·a/(1+a). Trickster seed 3 saw sarn move (G02-P07/P08) but returned to abstract carried states fitted from timing alone. Gauge data in the trickster group runs match carrying closely (seed 2: 711 drops vs 720 expected; seed 3: 9,731 vs 9,774).
- **Reading:** the same anomaly produced a Vulcan in one community, a nearly correct effective theory in another, and the true mechanism in a third; the deciding difference was whether anyone looked at the instrument (gauges) that could separate the explanations.
