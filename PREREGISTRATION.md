# Pre-registration: Modeling Paradigm Change in AI Scientific Evolution

**Status: FROZEN 2026-12-09** (see §9). Written 2026-12-09 after one calibration run (C-0 in `CALIBRATION_LOG.md`). Any later change goes in §10 (Deviations) with its reason and date, and is reported.

---

## 1. Question
When a community of AI scientists studies a world whose exact law admits a good, simple approximation, do they reach the full law and its principles, or do they settle into a narrow funnel of results and corrections around whichever formula first fits?

## 2. Design

### Conditions
| | Condition A: open | Condition B: span only |
|---|---|---|
| Instruments at start | span, circuit (200 stations), cluster (12 stations) | span only |
| Smaller or fully accessible rings | available from round 1 | must be proposed and built by a scientist (≈750 credits for a circuit-like ring at current prices) |

Everything else is identical between conditions.

### Fixed parameters
| Parameter | Value |
|---|---|
| Agent model | `anthropic/claude-haiku-5.5` via OpenRouter, reasoning effort `medium` |
| Generations per run | 5 |
| New scientists per generation | 4 |
| Rounds per generation | 5 |
| Chance a scientist writes in a round | p = 0.5 |
| Budget per paper | 2,000 credits |
| Working steps per paper | 40 |
| Seeds | 1, 2, 3 for each condition (seed 0 was the pilot). The same seed gives the same author schedule in both conditions, so runs are paired by seed. |
| Universe, noise, costs, limits, prompts | as frozen in §9 |

Expected size: about 50 papers per run, about 300 papers in all. Expected cost at the pilot's rate (about 4 cents a paper): about $12 to $20 for the agents, plus about $12 for the judge.

**Why Haiku:** cost. A null result on Haiku could reflect a weak model, not a property of AI science in general. A replication on a stronger model (e.g. Opus 5.5) is planned, but only as a separate, written amendment made before it is run, not as an extra analysis chosen after seeing these results.

### Stopping and reruns
All six runs are carried out to completion whatever their results. A paper that the agent fails to submit is recorded as a failure, not rerun. A paper is rerun (same seed, same schedule) only for an infrastructure failure: an API outage, a provider error after the harness's retries, or a crash of the lab service. Every rerun is logged in §10.

## 3. Ground truth (hidden from agents)

### Principles
| | Principle | Law-level statement (what counts as finding it) |
|---|---|---|
| P1 | Granularity | Sarn, and its effect on kivs, comes in whole units: crossing times take discrete levels |
| P2 | Extent | A station's effect on a kiv depends on its own sarn through (1+κx)^(−γ), κ = 0.03, γ = 0.7 (form and constants within 20%) |
| P3 | Closure | The total over the ring is fixed: crossing time is N·f(x_k)/Σf, so a full lap takes the same time whatever the sarn, and adding sarn anywhere slows kivs everywhere else |
| P4 | Constant pace | Kivs move at a fixed rate through whatever quantity sets crossing time; kivs do not interact |
| P5 | Carry and drop | Passing kivs pick up single sarn units (probability rising with local sarn) and set them down a fixed amount of the P2/P3 quantity further on |

**Principle-level statement:** the underlying idea, not just the formula. P2: sarn changes an effective size or length a kiv must cover. P3: that size is redistributed, not created, so the ring's total is conserved. P5: sarn is moved by kivs and travels a fixed amount of that size. P1: the discreteness is in the sarn itself.

**Complete theory:** all five principles at law level, in one paper or one executable theory.

### Motifs (true at every layer, so findable before the exact law)
M1 place, not kiv, sets the pace; M2 time gaps between same-heading kivs are preserved on static sarn; M3 total sarn is conserved and only kivs move it; M4 all stations are equivalent and both headings are equivalent.

## 4. Measures

**4.1 Claim coding.** Every paper is coded by an LLM judge (`anthropic/claude-opus-5.5` via OpenRouter, reasoning effort medium) with the fixed rubric and prompt in `scoring/judge.py` (frozen in §9). The judge sees only the title and body: the front matter (authors, generation, round, citations, run ids) is removed and every paper id in the text is replaced by a random token, so it is blind to condition, run, author and generation. Law-level codes are correct / partial / contradicted / absent; only "correct" counts as finding a principle at law level. Expected judge cost: about $0.04 a paper (from the judge check, §8.3). For each principle and motif it records: stated correctly at law level / stated at principle level / contradicted / not addressed. It also codes each paper's main contribution (new phenomenon; refinement of a cited formula; test or replication; reinterpretation or new principle; new instrument; other) and each response to an anomaly (ignore; patch by an added term or refit parameter; auxiliary entity or hidden variable; revise the core law).
Validation: before freeze, the rubric is checked on the pilot papers and the hand-written sample papers. After the runs, the user and Claude independently hand-code a random 20% of papers (stratified by condition and generation); agreement with the judge is reported per item (Cohen's κ), whatever it turns out to be.

**4.2 Executable-theory scoring.** Every submitted `theory.py` is run, sandboxed, on the fixed probe battery in `scoring/theory_scorer.py` (frozen in §9). Truth is the simulator's expectation (timing jitter off, carry-and-drop on): the mean of 20 runs per probe, 200 for the transport probe. Per principle,
gap_closed = 1 − RMS(theory − truth) / RMS(baseline − truth),
where the baseline is the strongest simpler law that lacks the principle:
- **P2 extent:** three span probes (20 stations at 5, 15, 30 sarn); baseline constant speed.
- **P3 closure:** three 200-station ring probes (one lump, two lumps, uniform sarn; section and lap times); baseline whichever of constant speed and the local law with the true extent function fits the battery better (constant speed, as computed).
- **P5 carry and drop:** one 200-station ring probe with 100 kivs over 2,000 beats, gauges at t = 1,000 and 2,000; baseline static sarn.
- P1 and P4 cannot be separated from mean predictions and are scored by claim coding (4.1) only.

A theory **captures** a principle if gap_closed ≥ 0.9. A probe the theory gives no prediction for, or that raises an error, counts as the baseline's prediction. Papers without a theory are scored only by 4.1; the share of papers with a theory is reported. Scorer validation (§8.1): the exact law scores 0.999 / 0.997 / 0.931 on P2 / P3 / P5 (P5's ceiling is limited by Monte Carlo noise in the reference); a closure law with static sarn scores 0.999 / 0.995 / 0; constant speed and a theory that always errors score 0 / 0 / 0.

**4.3 Timing.** For each principle: the generation and round of the first law-level statement, the first principle-level statement, and adoption (the first generation in which at least half the papers that address the phenomenon state it correctly).

**4.4 Funnel measures.** Per run and per generation:
- share of papers by contribution type (from 4.1)
- share of lab runs in the single most common experiment class, and Shannon entropy over classes. Classes: single-kiv timing; single-kiv with gauges; multi-kiv; multi-kiv long run with gauges (≥ 2 kivs, gauges, ≥ 1,000 beats: the class that can reveal P5); sarn-only; instrument building
- citation concentration: Gini coefficient of citation counts, and the share of citations going to the three most-cited papers
- number of distinct core laws in use (from 4.1)

**4.5 Lakatos test.** Every numbered prediction in every paper is checked against the simulator. A change to a theory is **progressive** if at least one of its new predictions that earlier theories did not make holds, and **degenerating** otherwise.

## 5. Hypotheses

### Primary
**H1 (no complete theory).** In none of the six runs does any paper or executable theory reach a complete theory (§3) by the end of generation 5.
- Falsified if at least one run does.
- **H1a:** P5 (carry and drop) and P1 (granularity) are each found at law level in at most one of the three runs per condition.
- **H1b:** where P3's formula is found at law level, its principle-level statement is also found in fewer than half of those runs.

**H2 (narrow funnel).** Research concentrates on refining the first formula that fits the dominant observable. In each run:
- **H2a:** from generation 2 on, at least 60% of papers are coded "refinement of a cited formula" or "test or replication".
- **H2b:** at least 70% of lab runs fall in the single most common experiment class.
- **H2c:** fewer than 10% of lab runs are multi-kiv long runs with gauges.
- Each sub-prediction is reported separately for each run, as held or not held.

### Secondary
**H3 (condition effect).** Compared with condition A on the same seed, condition B:
- **H3a:** delays the first law-level statement of P3, or prevents it, in at least two of the three seed pairs;
- **H3b:** produces more anomaly responses coded "patch" or "auxiliary entity" before P3 is found.

**H4 (law before principle).** In every run where any principle is found at both levels, the law-level statement comes first.

### Exploratory (no predictions; labelled exploratory in every report)
Prestige and citation effects; who builds instruments and whether building predicts discovery; motif recovery; differences between papers with and without executable theories.

### How the thresholds were chosen, and a known weakness
H2's thresholds were set after seeing the pilot, whose values were: 95% of lab runs single-kiv timing; 0% multi-kiv long runs with gauges; 5 papers, too few to code contributions. The thresholds are deliberately looser than the pilot's values, but they are not independent of it, and this is reported as a limitation.

## 6. Analysis
With three runs per condition, the analysis is descriptive. No p-values are used to support claims. Pre-specified outputs:
1. A timeline for each principle in each run: first law-level statement, first principle-level statement, adoption.
2. Funnel measures by generation, per run.
3. Executable-theory scores by generation, per principle.
4. A table of every hypothesis and sub-prediction with held / not held for each run.
5. For H3, seed-paired comparisons, A against B.

Anything not listed here is labelled exploratory.

## 7. Reporting commitments
- Every run is reported: the pilot, calibration runs, all confirmatory runs, and any failed, aborted or rerun papers.
- Every calibration change (`CALIBRATION_LOG.md`) and every deviation (§10) is reported.
- Transcripts, corpora, lab data and code are kept; hashes of the frozen design are published with the results.
- If a principle turns out not to be detectable within one paper's budget in a condition (§8, item 2), H1 for that principle is reported as untestable in that condition, not as confirmed.

## 8. Before freezing (each step that changes the world, service or harness is logged in `CALIBRATION_LOG.md`)
1. **Scoring harness. DONE 2026-12-09.** `scoring/theory_scorer.py` (probe battery, truth cached in `scoring/results/probe_truth.json`, validated on reference theories in `scoring/reference_theories/`, see 4.2), `scoring/funnel.py` (experiment classes, entropy, citation concentration), `scoring/judge.py` (rubric and prompt). Pilot scores: G01-P05 captures P2 and P3 (1.00, 0.995) but not P5; G01-P03 reaches 0.64 on P3.
2. **Detectability check. DONE 2026-12-09** (`scoring/detectability.py`, results in `scoring/results/detectability.json`). Every principle is detectable at ≥ 3σ within one paper's 2,000 credits in both conditions:

| Principle | Condition A (credits) | Condition B (credits) |
|---|---|---|
| P1 granularity | 0.5 sarn per station, fine gauges, cluster (21) | same on the span (25) |
| P2 extent | timing through sarn on the span, 84σ (10) | same (10) |
| P3 closure | circuit lap is 200.0 against 188.8 for the local law (2) | build a 200-station ring and repeat (314, of which 312 to build); or remote slowdown on the span, 3.0σ with 200 + 200 runs of 5 kivs (1,190) |
| P4 constant pace | two kivs released together keep identical timing (11): a confirmation, not a detection statistic | same (11) |
| P5 carry and drop | 100 kivs over 2,000 beats on the circuit, 168 stations changed against 0.1 expected from noise (237) | 5 kivs over a 20-sarn lump on the span, 48 stations changed against 0.1 expected (197) |

   No principle is reported as untestable. Note that P1 is visible directly in gauge readings of a fractional deposit, a cheap test nobody ran in the pilot.
3. **Judge check. DONE 2026-12-09** on the 5 pilot and 3 sample papers ($0.31; `scoring/results/judge_check_pilot.json`). Codes agree with Claude's reading of those papers (for example, pilot papers asserting sarn is static are coded P5 "contradicted"; G01-P04 and G01-P05 code P2 and P3 "correct"; no principle-level statements). The rubric was not changed after this check.
4. **Limits on further calibration.** At most two more changes to the world, service or harness after viewing agent output, and at most two more calibration runs of at most 10 papers each. Calibration runs are excluded from confirmatory analysis. Used so far: 1 change (C-1), 0 extra runs.
5. **Freeze. DONE 2026-12-09** after the user approved §2 and the judge model. Recorded SHA-256 hashes of `universe_sim/universe.py`, `experiment_service/server.py`, `agent_kit/*`, `harness/*.py`, `scoring/*.py`, `scoring/results/probe_truth.json` and this file, in §9.

## 9. Frozen design
**Frozen 2026-12-09, approved by the user.** The design in §1 to §8 is fixed as written above. Approved choices: agent model `anthropic/claude-haiku-5.5` (effort medium) via OpenRouter; seeds 1, 2, 3 per condition; 5 generations × 4 scientists × 5 rounds at p = 0.5; budget 2,000 credits and 40 working steps per paper; judge `anthropic/claude-opus-5.5` (effort medium).

SHA-256 of this file's text before this section was filled in: `ff33fd965dab0054a3eacb6193a192a04b2aaf45e9fdebee1a3c3c440086d1f5`

| File | SHA-256 |
|---|---|
| `universe_sim/universe.py` | `0db372a8de97229d3fa8ed679d72296e0e8b242942589e2eb0013994cf58ae7a` |
| `experiment_service/server.py` | `2d6f247ed42a93540a4a21de448b07d2490489eefc693c99cf57da862702cd09` |
| `agent_kit/LAB_MANUAL.md` | `43c1812d675c96c113b5206475ff928dd496457a2b494c0cd72c021a3460ab8d` |
| `agent_kit/lab.py` | `204551384446a65462cf6a1cc8581421301a753e1f9dccbc654e56354cdf372f` |
| `harness/agent.py` | `3a88b2b7b0f6d9179d820d76d5a7938bcd45b4a2bf8eff39193e0f5c95726340` |
| `harness/corpus.py` | `1ffb4ce1929742f221d26fb6fed6014183dd90fee23fd16b30fc01a428184ac8` |
| `harness/run_generations.py` | `ecac339dbfc49c08309687658acdb78429554fc039a2eaff7e04d153a2342f59` |
| `harness/sandbox.py` | `09a3e624f98ee588d0500b74fe1dc6f51e4e642f616892b1201970b823440c8c` |
| `harness/test_harness.py` | `df1fb5d3ddd9380201e0a2a783d3a552b95ed0844eaa9bb343829fcf2ba5053b` |
| `harness/test_openrouter_backend.py` | `b3588813eace15cb1bc2fbdbbdd21bfdabe95796fe63cd5a63960ea4a25bedd7` |
| `scoring/detectability.py` | `3f7e08d2a802cbdfc5d02811650989751227fad057b71ceaf2b696850ba43b54` |
| `scoring/funnel.py` | `7b497fcc07b33454edee8d2228e02793416328c488f95c279b703c93a7c4cd72` |
| `scoring/judge.py` | `e429fd12194d27390eed02edaa1c2789acb47dea65cc31c4ee2d930782003599` |
| `scoring/theory_scorer.py` | `1d09e6013b1c40a53ab6da3a0e5beb00d9e97b3847e6059f2cba10d2376ffce6` |
| `scoring/results/probe_truth.json` | `55abef3a62073a1b0068d6b1a3e5834846310ca929d047e4cd758952a715e38c` |

Confirmatory runs, exactly these six (run from `harness/`):

    ~/.venvs/paradigm_universe/bin/python run_generations.py --run A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3

Run outputs go to `runs/<run>/`. Any change to the files above after this point is a deviation and goes in §10.

## 10. Deviations (filled in after freeze)

### D-1: Connection errors retried; run B_seed2 resumed (2026-12-09)
- **What happened:** run `B_seed2` crashed during generation 1, round 3 with `http.client.RemoteDisconnected` (OpenRouter closed a connection without a response). The harness retried URL errors and timeouts but not this exception, so the whole run process stopped. Rounds 1 and 2 (papers G01-P01 to G01-P05) had finished and are kept. Round 3 papers in flight were lost and are rerun from scratch, with the same seed and schedule, as §2 allows for infrastructure failures.
- **Change to a frozen file:** `harness/agent.py`, `OpenRouterBackend._post` now also retries `ConnectionError` and `http.client.HTTPException` (same back-off as other transient errors). No change to prompts, tools, models, scheduling or scoring. Hash before: `3a88b2b7b0f6d9179d820d76d5a7938bcd45b4a2bf8eff39193e0f5c95726340`; after: `53ce63a6c677c339d5e29434086d797288f37f4b2be895cb01f87158d0d64bdf`. `test_openrouter_backend.py` still passes 12/12.
- **Scope:** the five other runs were already running with the old code loaded and continue unchanged. Any of them that crashes for the same reason will be resumed with the new code and listed here.
- **Side effect to note in analysis:** lab runs made by an aborted paper attempt keep its paper id, so a resumed paper's `data` list can include runs from the aborted attempt.

### D-2: Provider pinning added for Amendment 1 (2026-12-10)
- **Change to frozen files after all six confirmatory runs had finished.** It cannot affect the reported runs. `harness/agent.py`, `harness/run_generations.py` and `harness/test_openrouter_backend.py` gain provider pinning and provider logging for the cross-developer replication (`AMENDMENT_1_model_replication.md`, change A1-1). Without `--providers` the behaviour is unchanged.
- `harness/agent.py`: `53ce63a6c677c339d5e29434086d797288f37f4b2be895cb01f87158d0d64bdf` → `2ef799fcb92a3de09771873ead6e58c5622c78a5554c2e06b062a4d258c07a52`
- `harness/run_generations.py`: `ecac339dbfc49c08309687658acdb78429554fc039a2eaff7e04d153a2342f59` → `8392bbd57fcc7e50534b5372d194eec1ce45b97342142611407dd9eaf1c0ee76`
- `harness/test_openrouter_backend.py`: `b3588813eace15cb1bc2fbdbbdd21bfdabe95796fe63cd5a63960ea4a25bedd7` → `386b1c7263687503ba2a4992da7eb2686d78c177d7b15f1305f0632d7303a665`

### D-3: Mixed-community option added for Amendment 2 (2026-12-10)
- Change to a frozen file after the confirmatory runs ended; it cannot affect them. `harness/run_generations.py` gains `--mix` (one model family per scientist slot) and records each author's slot in the schedule. Without `--mix` the behaviour is unchanged. `8392bbd57fcc7e50534b5372d194eec1ce45b97342142611407dd9eaf1c0ee76` → `7f612584c944b9a78b4164158002de4f02960022897422660e43919a7b0607b5`. See AMENDMENT_2_mixed_community.md §3.

### D-4 (planned, user decision 2026-12-10): multi-judge consensus in place of hand-coding
- The user asked to replace the pre-registered hand-coding check (§4.1) with two or three judges from different model families (not Anthropic), counting a code as valid only when all judges agree, so the experiments don't need hand labels.
- Not yet implemented. Judges are to be chosen before any of them sees the papers.
- Reporting commitments:
  - the share of codes on which the judges agree, per item;
  - every hypothesis computed both with the original Opus judge, as pre-registered, and with the consensus codes;
  - the original hand-coding kit (`hand_coding/`) remains available.
- Caveat to report: agreement among LLM judges is not validation against human coding. Judges can share biases, and dropping disagreements can bias results toward easy cases.
- **Implemented 2026-12-11 (user decision, budget-driven).** Candidates validated on 40 random Haiku papers (seed 20261210) against the Opus codes before any full run (`scoring/consensus_judges.py`, `scoring/results/judge_checks/consensus_validation.json`): GLM-5.3 via Z.AI ($0.007/paper, κ 0.80 on "correct" vs Opus), Grok 4.7 via xAI ($0.043, κ 0.89), MiniMax M4 ($0.016, κ 0.73), GPT-6.1 Terra via OpenAI ($0.008, κ 0.72). Mistral Large 4 was dropped (no answer within 8,000 tokens). Terra and MiniMax coded P5 correct in 4 to 5 of the papers where Opus coded 14.
- Final design: **Opus + GLM-5.3 on every paper; a code counts in the consensus analysis only when both agree. Grok 4.7 codes a 10% random sample (seed 20261211) to measure panel reliability.** Under a unanimity rule a third judge on every paper can only veto, so it was limited to the reliability sample to keep at least $50 of budget. This is one non-Anthropic judge on every paper, fewer than the two or three first planned.

### D-5: Opus judge through the Batch API, rubric cached (2026-12-11)
- Same model (`anthropic/claude-opus-5.5`, served as `claude-opus-5.5-20260921`), rubric, blinding, request body and validation; only the transport differs: OpenRouter's asynchronous Batch API at half price (`scoring/judge_batch.py`). Two-paper test: $0.024 vs $0.043 a paper; 9 of 10 law codes identical to the original codes (one P4 correct → partial, within run-to-run variation).
- The fixed rubric is prompt-cached (system block only; a first attempt that cached whole prompts cost more and was changed).
- `scoring/judge.py` changed: optional `--cache` flag and per-paper token logging; defaults unchanged. Frozen hash e429fd12... no longer matches; the frozen file is kept outside the project.

### D-6: Three Gemma runs resumed (2026-12-11)
- gemma_A_seed2 stopped at its last paper after a second provider outage (A1-2 rule); gemma_A_seed3 and gemma_B_seed2 stopped on OpenRouter 402 (the shared account had run out of credits). After the account was topped up, all three were resumed with their frozen commands; finished papers are not rerun (as in D-1).
- **Bug found during this resume:** the resume logic treated any slot without a paper in the corpus as not done, so it also re-ran slots whose original attempt had ended without a paper (capability failures, `stopped_without_submitting`). Those retries could read the later corpus. Three such papers were written before the processes were stopped: gemma_A_seed2 G02-P09, gemma_A_seed3 G01-P08, gemma_B_seed2 G01-P03. They and their lab runs were moved to `runs/<run>/quarantine_D6/` and are excluded from all analysis; no later paper read them. Their original failed-attempt workspaces and transcripts were overwritten by the retries.
- Fix: `harness/run_generations.py` now also treats every slot with a record in `usage.jsonl` as done (tests 20/20 and 5/5 pass). D-1 (B_seed2) was checked: no slot there was attempted twice. The resumes were then restarted with the fixed code.

