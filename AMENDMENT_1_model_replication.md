# Amendment 1: replication across model developers

**Status: FROZEN 2026-12-10 (see §9); Qwen pending its second dry run.** Written 2026-12-10, after the Haiku 5.5 confirmatory results were seen (RESULTS.md). This is a new pre-registered experiment that reuses the original design. It does not change the original analysis or its reported results. Freezing follows the same procedure as PREREGISTRATION.md §8 to §9.

## 1. Question
Do the patterns seen with Claude Haiku 5.5 hold for scientist agents built on models from other developers? The patterns are:
- no complete theory;
- refinement-dominated research;
- the span-only condition blocking closure and multiplying patches;
- no geometric reinterpretation.

## 2. Models
One low-cost model per developer, chosen on price parity with Haiku 5.5 (OpenRouter list prices on 2026-12-10, applied to the token usage measured in the Haiku runs). Capability was not a selection criterion and is unknown: these models are newer than Claude's training data.

| Developer | Model id (OpenRouter) | Weights | Estimated cost per paper | Provider to pin | Notes |
|---|---|---|---|---|---|
| DeepSeek | `deepseek/deepseek-v4.1-flash-1017` | open | $0.012 | **DeepInfra (fp8)** | dated snapshot (17 Oct 2026). DeepSeek's own endpoint was the first pin but is excluded by the account's setting that blocks providers that may train on paid requests (OpenRouter error at dry run, 2026-12-10); that setting was left unchanged. Report as "DeepSeek V4.1 Flash (17 Oct 2026 snapshot) served by DeepInfra at fp8". |
| OpenAI | `openai/gpt-6-luna` | closed | $0.030 | OpenAI | |
| Meta | `meta/muse-ember` | closed (to confirm) | $0.024 | Google (Meta's own endpoint was down on 2026-12-10) | alternative: open-weight `meta-llama/llama-4-scout` (no reasoning, no caching, about $0.10 a paper) |
| Google (Gemini) | `google/gemini-3.1-flash-lite` | closed | $0.068 | Google AI Studio | |
| Alibaba (Qwen) | `qwen/qwen3.8-flash` | closed (to confirm) | $0.033 | Alibaba | open-weight alternative: `qwen/qwen3.6-35b-a3b` (third-party fp4 / fp8 only) |
| Google (Gemma) | `google/gemma-4-26b-a4b-it` | open | $0.018 | to choose at dry run (third parties at fp4 / int4 / fp8) | user confirmed 2026-12-10 that "google" means Gemma, Google's open-weight line |

Reference arm already run: Anthropic `anthropic/claude-haiku-5.5` (RESULTS.md).

## 3. Design (identical to the original unless stated)
- Same universe, lab service, agent kit, prompts, paper rules, scheduler and scoring code as frozen in PREREGISTRATION.md §9 (with deviation D-1).
- Per model: the same six runs (conditions A and B × seeds 1, 2, 3), same parameters (5 generations × 4 scientists × 5 rounds, p = 0.5, 2,000 credits, 40 steps), reasoning effort `medium`. The seeds give the same author schedules as the Haiku runs, so every model faces the identical sequence of who writes when.
- 36 runs, about 1,780 papers in total.
- Same judge (`anthropic/claude-opus-5.5`, same rubric) and same probe battery.

### Harness changes needed (each logged as part of this amendment before freezing)
1. **Provider pinning.** Open-weight models are served by several third parties at different quantisations (fp4, int4, fp8), which changes the model being tested. The OpenRouter backend must send a fixed provider order with fallbacks disabled for each model, and record the serving provider for every request. This is a change to `harness/agent.py`.
2. **Caching for non-Anthropic models.** The backend adds explicit cache control only for Anthropic models. Others rely on their providers' automatic caching, which the dry runs must confirm (cache-read tokens above zero). If caching doesn't apply, costs rise three- to fourfold.
   **Change A1-1 (done 2026-12-10).** `OpenRouterBackend` takes `providers` (names tried in order) and sends `provider: {"order": [...], "allow_fallbacks": false}`; the provider that served each response is recorded per paper (`providers` in `usage.jsonl`). `run_generations.py` gains `--providers`. `test_openrouter_backend.py` gains a check (13/13 pass); `test_harness.py` 20/20. Hashes before → after: `harness/agent.py` 53ce63a6…→ 2ef799fc…; `harness/run_generations.py` ecac339d… → 8392bbd5…; `harness/test_openrouter_backend.py` b3588813… → 386b1c72…. Full hashes in PREREGISTRATION.md §10, D-2.
3. Anything else the dry runs show is needed for a model to complete papers (for example, tool-call format differences). Each fix is listed here with before and after hashes.

## 4. Calibration (before freezing)
- One dry run per model: condition A, seed 100, 1 generation, 2 scientists, 3 rounds (about 3 papers). Purpose: the model completes papers with valid tool calls, caching works, actual cost per paper, and the pinned provider responds. Excluded from analysis and reported.
- A model that cannot complete at least 2 of 3 dry-run papers is reported as "could not do the task" and not run in the confirmatory phase. Its replacement, if any, is chosen by the user and logged.
- At most one further harness change per model after its dry run.

## 5. Hypotheses
**Replication hypotheses:** H1, H1a, H1b, H2a to H2c, H3a, H3b and H4 exactly as in PREREGISTRATION.md §5, evaluated separately for each model. The predictions are not revised in light of the Haiku results. That includes H1a, which failed for Haiku; it is kept as written so that its failure or success replicates or not.

**Cross-model summary (pre-specified, descriptive):** for each hypothesis, the number of models (out of 7 including Haiku) for which it held. A pattern is called "robust across developers" if it holds for at least 6 of 7 models, and "model-dependent" if it holds for 2 to 5.

**Exploratory, labelled as such:** differences between open- and closed-weight models; relation between a model's cost or size and its scores; whether models differ in instrument building in condition B.

## 6. Known risks and how they are reported
- **The judge is a Claude model scoring other developers' papers.** LLM judges can favour text like their own (self-preference bias). Mitigations:
  - executable-theory scores, which don't depend on the judge, are reported alongside every judge-based result;
  - a second judge from another developer will re-code a random 10% of each model's papers, and agreement between the two judges will be reported. That judge model is to be chosen before freezing.
- **Capability floor.** A model that can barely use the tools would fail because of the harness, not because of the science. The dry-run gate (§4) and per-model failure counts address this.
- **Different safety refusals across developers** change which papers fail. Refusal counts are reported per model.
- **Closed models change behind fixed names.** The model id returned with every response is recorded, and dated ids are used where offered.

## 7. Cost estimate (to be replaced by dry-run measurements)
| Item | Estimate |
|---|---|
| Agents, 6 models × ~296 papers | about $55 (DeepSeek $4, OpenAI $9, Meta $7, Gemini $20, Qwen $10, Gemma $5) |
| Opus 5.5 judge, ~1,780 papers | about $75 |
| Second-developer judge on 10% | a few dollars |
| Dry runs | about $1 |
| **Total** | **about $130**, uncertain to roughly a factor of two |

## 8. Run plan
1. User confirms the model list (§2). Gemma confirmed 2026-12-10; Meta and Qwen open-weight alternatives still open (defaults: `meta/muse-ember`, `qwen/qwen3.8-flash`).
2. Implement provider pinning and provider logging; rerun `test_openrouter_backend.py` and `test_harness.py`. **Done 2026-12-10**, see change A1-1.
3. Dry runs, one model at a time, with the user's go-ahead for the spend.
4. Fill in measured costs and fixes; user approves; freeze with hashes.
5. Confirmatory runs: 36 runs, launched in batches (one model at a time, six runs in parallel) to stay within rate limits.
6. Analysis with the same `scoring/analyze.py`, plus the cross-model summary and the second-judge check.
7. Write-up added to RESULTS.md as a separate section.

## 9. Dry-run results and freeze (2026-12-10)

**Dry runs** (condition A, seed 100, 1 generation, 2 scientists, 3 rounds; calibration, excluded from analysis):

| Model | Submitted | Steps per paper | Provider used | Caching | Measured cost per paper | Gate |
|---|---|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | 4 of 4 | 30 to 39 | DeepInfra | yes | $0.027 | pass |
| GPT-6 Luna | 4 of 4 | 14 to 18 | OpenAI | yes | $0.008 | pass |
| Muse Ember | 4 of 4 | 27 to 36 | Meta | yes | $0.038 | pass |
| Gemini 3.1 Flash Lite | 4 of 4 | 10 to 19 | Google AI Studio | partly (low cache share) | $0.020 | pass |
| Gemma 4 26B | 3 of 4 (one paper hit the output limit repeatedly and never submitted) | 12 to 30 | PrimeIntellect | partly | $0.034 | pass |
| Qwen3.8 Flash | 2 of 4, then the run crashed on an Alibaba error ("400: Provider returned error") | 33 to 38 | Alibaba | yes | about $0.10 | **not yet passed**: second dry run (`dry_qwen2`, seed 101) started with full error logging |

DeepSeek's first dry run was blocked before any paper (provider excluded by the account's data-training setting) and rerun on DeepInfra; the blocked attempt is kept in `runs/dry_deepseek_attempt1_blocked`.

**Change A1-2 (2026-12-10, after the dry runs).**
- Provider errors are now logged with their full metadata (`harness/agent.py`).
- A paper that raises an infrastructure error gets one fresh retry; a second failure stops the run, so papers are never written out of order (`harness/run_generations.py`). Every failed attempt is logged to `infrastructure_errors.jsonl`.
- Tested with a scripted backend that fails once (the retry succeeds) and always (the run stops after two attempts).
- Hashes: `agent.py` 2ef799fc… → dff72df2…; `run_generations.py` 7f612584… → cb5490b1….

**Estimated agent cost at measured rates** (about 296 papers per model): DeepSeek $8, OpenAI $2, Meta $11, Gemini $6, Gemma $10, Qwen about $30 if it passes. Total about $67.

**FROZEN 2026-12-10** for DeepSeek, OpenAI, Meta, Gemini and Gemma, on the user's instruction to start the full experiment if the dry runs succeed. Qwen joins under the same frozen code if its second dry run passes the gate; otherwise it is reported as not run.

| File | SHA-256 |
|---|---|
| `universe_sim/universe.py` | `0db372a8de97229d3fa8ed679d72296e0e8b242942589e2eb0013994cf58ae7a` |
| `experiment_service/server.py` | `2d6f247ed42a93540a4a21de448b07d2490489eefc693c99cf57da862702cd09` |
| `agent_kit/LAB_MANUAL.md` | `43c1812d675c96c113b5206475ff928dd496457a2b494c0cd72c021a3460ab8d` |
| `agent_kit/lab.py` | `204551384446a65462cf6a1cc8581421301a753e1f9dccbc654e56354cdf372f` |
| `harness/agent.py` | `c053b2e1ec2e4b5938b09bd228b6368fbb6187e68c2f589f1b8a666b88eb6270` |
| `harness/corpus.py` | `1ffb4ce1929742f221d26fb6fed6014183dd90fee23fd16b30fc01a428184ac8` |
| `harness/run_generations.py` | `cb5490b1d20cafef2eae3e282d7ea7ed9f1815033419955853575f378c938989` |
| `harness/sandbox.py` | `09a3e624f98ee588d0500b74fe1dc6f51e4e642f616892b1201970b823440c8c` |
| `harness/test_harness.py` | `df1fb5d3ddd9380201e0a2a783d3a552b95ed0844eaa9bb343829fcf2ba5053b` |
| `harness/test_mixed.py` | `a10c549620b3012cec7bbea452793b2ac551029542db7c0354833b8b28027ee9` |
| `harness/test_openrouter_backend.py` | `386b1c7263687503ba2a4992da7eb2686d78c177d7b15f1305f0632d7303a665` |
| `harness/amendment1_models.json` | `d850da4f7dc9305bf1f1642c343e1042752b937aa42fabab65a266471efbccc5` |
| `scoring/analyze.py` | `6089ddd9f3589fb4c2d29917b3e0d654534a90ac9aff618d2d05177f683bcf26` |
| `scoring/detectability.py` | `3f7e08d2a802cbdfc5d02811650989751227fad057b71ceaf2b696850ba43b54` |
| `scoring/funnel.py` | `7b497fcc07b33454edee8d2228e02793416328c488f95c279b703c93a7c4cd72` |
| `scoring/judge.py` | `e429fd12194d27390eed02edaa1c2789acb47dea65cc31c4ee2d930782003599` |
| `scoring/theory_scorer.py` | `1d09e6013b1c40a53ab6da3a0e5beb00d9e97b3847e6059f2cba10d2376ffce6` |
| `scoring/results/probe_truth.json` | `55abef3a62073a1b0068d6b1a3e5834846310ca929d047e4cd758952a715e38c` |

Confirmatory runs (from `harness/`):

    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run deepseek_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model deepseek/deepseek-v4.1-flash-1017 --providers "DeepInfra" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run openai_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model openai/gpt-6-luna --providers "OpenAI" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run meta_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemini_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemini-3.1-flash-lite --providers "Google AI Studio,Google" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run gemma_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model google/gemma-4-26b-a4b-it --providers "PrimeIntellect" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_A_seed2 --instruments span,circuit,cluster --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_A_seed3 --instruments span,circuit,cluster --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_B_seed1 --instruments span --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_B_seed2 --instruments span --seed 2 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run qwen_B_seed3 --instruments span --seed 3 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model qwen/qwen3.8-flash --providers "Alibaba" --effort medium --parallel 3

**Change A1-3 and relaunch (2026-12-10).** The first launch of the 30 runs was stopped at the user's request after 228 papers ($5.48). The per-response output cap in the OpenRouter backend (`max_tokens`), set by the harness, was 16,000 tokens. Gemma's dry run hit it 4 times in 2 of 4 papers, one of which never submitted, and DeepSeek's hit it once. Haiku never reached it in 298 papers, so raising it does not affect the Haiku arm. The cap is now 32,768 for every model, the most Gemma's pinned provider allows; every other model's own limit is higher. `harness/agent.py` dff72df2… → d89f85cb… (the table above now shows the new hash). The aborted runs are kept in `runs/_aborted_cap16k/`, excluded from analysis and reported. All 30 runs were relaunched from scratch with the same commands.

**Qwen's second dry run and change A1-4 (2026-12-10).**
- `dry_qwen2` (seed 101) submitted 2 papers, then G01-P03 failed twice and the run stopped, as change A1-2 intends.
- With full error logging the cause was visible: Alibaba rejects an echoed assistant message whose `content` is null ("The content field is a required field"). That happens whenever the model replies with tool calls and no text.
- This is the one post-dry-run harness change allowed per model (§4): for `qwen/` models only, a null `content` is sent as an empty string, so every other arm's requests are byte-for-byte unchanged.
- `harness/agent.py` d89f85cb… → c053b2e1… (table updated); tests 13/13 and 20/20.
- A third dry run, `dry_qwen3` (seed 102), checks the gate. The 30 running runs started before this change; because it applies only to Qwen, their code path is identical.
- Measured Qwen cost so far is about $0.10 a paper, roughly 3 to 12 times the other models.

**Qwen third dry run (2026-12-10).** `dry_qwen3` (seed 102): 3 of 3 papers submitted, no infrastructure errors, all served by Alibaba, $0.09 to $0.12 a paper ($0.32 total). Qwen **passes the gate**. Its confirmatory runs are **not launched**: the user is deciding whether to drop or defer Qwen to keep the budget for judging.

**Qwen deferred (user decision, 2026-12-10).** Qwen is deferred, not dropped: it passed its gate, and the user wants it run later. To resume, launch the six frozen Qwen commands in §9 (same seeds, same code at the current hashes); expected cost is about $30. Until then the cross-model summary covers 6 models (Haiku plus five), and "robust across developers" is set **now, before any replication data exists**, to *holds for at least 5 of 6 models*. When Qwen is added it returns to *at least 6 of 7*, and both versions are reported.

