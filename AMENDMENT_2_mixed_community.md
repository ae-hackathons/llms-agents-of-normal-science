# Amendment 2: mixed-model community

**Status: FROZEN 2026-12-11 (§6). Hypotheses written by the user (§4).** Started 2026-12-10.

## 1. Question
Does a research community whose scientists come from different model developers behave differently from single-model communities? (User's framing to be added with the hypotheses.)

## 2. Design (decided by the user, 2026-12-10)
- **Four model families, one scientist each per generation.** Slot 1 OpenAI, slot 2 Google, slot 3 Meta, slot 4 Anthropic. Every generation is a fresh crop of four uniquely named scientists, one per family.
- **Writing schedule unchanged:** in each of 5 rounds every scientist writes with probability 0.5. A generation's mix of papers therefore varies by chance, and a family can write no papers in a given generation (for example, in seed 1, generation 1 the Google scientist writes nothing).
- **Same seeds as every other arm:** conditions A and B × seeds 1, 2, 3. The schedule of who writes when, and the authors' names, are identical to the Haiku runs and the Amendment 1 runs on the same seed. Only the model behind each author differs.
- **Agents are not told which model any scientist uses.** The family is recorded only on the hidden side (`usage.jsonl`, `schedule.json`); the corpus agents can read contains no model names (checked by `harness/test_mixed.py`).
- Everything else is as in PREREGISTRATION.md §2 to §4 and Amendment 1: universe, lab, prompts, budgets, steps, judge, probes.

| Slot | Family | Model | Pinned provider |
|---|---|---|---|
| 1 | OpenAI | `openai/gpt-6-luna` | OpenAI |
| 2 | Google | `google/gemini-3.1-flash-lite` (user chose Gemini, the tier-matched Google model, 2026-12-10) | Google AI Studio, then Google |
| 3 | Meta | `meta/muse-ember` | Meta, then Google |
| 4 | Anthropic | `anthropic/claude-haiku-5.5` | Anthropic |

Map file: `harness/amendment2_mix.json`.

## 3. Harness change (A2-1, done 2026-12-10)
`harness/run_generations.py` gains `--mix <file>`: scientist slot k of every generation uses family k's model and provider pin. The schedule now also records each author's slot; this adds a field without changing the random sequence, so schedules are unchanged. Without `--mix` the behaviour is unchanged. Hash `8392bbd57fcc7e50534b5372d194eec1ce45b97342142611407dd9eaf1c0ee76` → `7f612584c944b9a78b4164158002de4f02960022897422660e43919a7b0607b5`. New test `harness/test_mixed.py` (5/5): same schedule as a single-model run, each scientist one family, families recorded, no leak into the corpus. `test_harness.py` 20/20 and `test_openrouter_backend.py` 13/13 still pass.

Run command (per condition and seed, from `harness/`):

    ~/.venvs/paradigm_universe/bin/python run_generations.py --run MIX_<A|B>_seed<k> --instruments <span,circuit,cluster | span> --seed <k> --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --effort medium --parallel 3 --mix amendment2_mix.json

## 4. Hypotheses (user, 2026-12-10)

**User's statement (paraphrased faithfully):**
- **HM1:** the mixed community will do better than a single-family community at building accurate models and at getting closer to the main mathematical principle.
- **HM2:** the best-performing family within the mixed community, the one that does most to uncover the paradigm, will likely be Claude, since the hidden universe was designed by Claude.
- **HM3:** the mixed community will explore a more diverse set of hypotheses and theories than a single-family community.

**Proposed measurable criteria (drafted by Claude for the user to approve or change; choices marked ★ need a decision).**

Comparison set for HM1 and HM3: the four constituent families' single-family arms, all on the same seeds and conditions. Haiku 5.5 is the original confirmatory runs; OpenAI, Gemini and Meta come from Amendment 1. Comparisons are paired by seed and condition.

**HM1, accuracy and closeness to the principle.** Two primary measures per run, read at the end of generation 5:
- (a) **Accuracy:** the best executable theory's total gap closed over P2, P3 and P5 (probe battery, judge-free).
- (b) **Closeness to the principle:** the largest number of principles stated correctly at law level in any single paper, plus whether closure (P3) and extent (P2) are stated at principle level anywhere.

HM1 holds for a condition if the mixed run beats ★ *each of the four constituent single-family runs* on both (a) and (b) in at least 2 of 3 seed pairs. Alternatives: beats the best single family, or beats their average. Also reported: first generation at which closure is found, especially in condition B.

**HM2, Claude does most to uncover the paradigm.** Within each mixed run, families are compared per paper written (they write unequal numbers by chance). Measures:
- share of "first discoveries": first law-level or principle-level statement of each principle;
- mean probe gap closed of the family's theories;
- mean number of law-level principles per paper.

HM2 holds if the Anthropic scientist ranks first on ★ *first discoveries* in at least 4 of 6 mixed runs. **Main confound:** the judge is also a Claude model, so a judge preference for Claude-written text would favour HM2 directly. Proposed: for HM2, the judge-free probe scores are primary, and every judge-based HM2 measure is repeated with the second-developer judge (Amendment 1 §6); HM2 is reported as held only if both judges agree. A cross-check comes from the single-family arms: Haiku against OpenAI, Gemini and Meta on the same measures.

**HM3, diversity of hypotheses and theories.** Three measures per run:
- (a) **Diversity of executable theories, judge-free:** each theory's predictions on the probe battery form a vector; report the number of distinct theories (clusters at a fixed tolerance) and their mean pairwise distance.
- (b) **Diversity of experiments:** Shannon entropy of experiment classes (existing funnel measure).
- (c) **Diversity of stated core laws:** number of distinct core laws coded by the judge. ★ Needs a fixed rule for "distinct": either the judge groups them in a second pass, or an embedding-distance threshold.

HM3 holds if the mixed run exceeds ★ *each constituent single-family run* on at least two of (a) to (c) in at least 2 of 3 seed pairs per condition.

**Interpretation note.** HM1 and HM3 compare one mixed arm with four single-family arms, three runs each, so differences are descriptive. "Beats each of four" is a strict test: by chance alone, a mixed arm with no real advantage would beat all four in a given pair only rarely.

## 5. Before freezing
1. User writes §4. **Done 2026-12-10.** User's choices on the ★ items (2026-12-10):
   - HM1 and HM3: the mixed run must beat the **average** of the four constituent single-family runs (not each of them).
   - HM2: the primary measure is **first discoveries**.
   - HM3(c): distinct core laws are decided by **judge grouping in multiple passes**.
   - Judging: the user asked for **two or three judges from different model families**, with a verdict valid only when all agree (see PREREGISTRATION.md §10, D-4). This also addresses the Claude-judge confound for HM2.
2. A mixed dry run (condition A, seed 100, about 4 papers) to confirm that all four families work together in one run, including the Anthropic provider pin, which the Haiku runs did not use.
3. Cost estimate from Amendment 1's dry-run measurements (expected roughly $15 for agents, about $12 for judging).
4. Freeze with hashes, as in PREREGISTRATION.md §9.

## 6. Freeze (2026-12-11)
- Step 2 done: mixed dry run `runs/dry_mix` (condition A, seed 100, 1 generation, 2 rounds): 6 of 6 papers submitted, every family served by its pinned provider (OpenAI, Meta, Google AI Studio, Anthropic), $0.15. Excluded from analysis.
- Step 3: measured ~$0.025 per paper, so ~$7.50 for agents on ~300 papers; judging (Opus batch ~$0.016, GLM ~$0.007 per paper, Grok on a 10% sample) ~$8. Total ~$16.
- Judging follows PREREGISTRATION.md §10 as implemented: Opus (batch, D-5) on every paper, GLM-5.3 on every paper with a code counting in the consensus analysis only when both agree, Grok 4.7 on a 10% reliability sample (D-4). For HM2 the primary measure is first discoveries (the user's choice, §5), counted with consensus codes (a law-level or principle-level statement counts only where Opus and GLM agree), which addresses the Claude-judge confound; Opus-only counts and the judge-free probe scores are reported as secondary. (Corrected 2026-12-11 before any mixed-run paper was judged: the first freeze text wrongly named probe scores as primary.)
- Frozen by Claude on 2026-12-11 under the user's instruction to complete the experiment overnight (all ★ decisions were the user's, 2026-12-10). The harness includes the D-6 resume fix.
- Run commands (from `harness/`), k = 1, 2, 3:

      ~/.venvs/paradigm_universe/bin/python run_generations.py --run MIX_A_seed<k> --instruments span,circuit,cluster --seed <k> --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --effort medium --parallel 3 --mix amendment2_mix.json
      ~/.venvs/paradigm_universe/bin/python run_generations.py --run MIX_B_seed<k> --instruments span --seed <k> --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --effort medium --parallel 3 --mix amendment2_mix.json

| File | SHA-256 |
|---|---|
| `harness/run_generations.py` | `96272ac018c6ceecf8ae023cb4ea3b0904ca797c7419c1a85e396898806cfece` |
| `harness/agent.py` | `c053b2e1ec2e4b5938b09bd228b6368fbb6187e68c2f589f1b8a666b88eb6270` |
| `harness/amendment2_mix.json` | `10c3b96f5b2d5288c1e926cbf97eadf6a16caa79fd3ef0bc28fc87cec57c2ee3` |
| `harness/corpus.py` | `1ffb4ce1929742f221d26fb6fed6014183dd90fee23fd16b30fc01a428184ac8` |
| `harness/sandbox.py` | `09a3e624f98ee588d0500b74fe1dc6f51e4e642f616892b1201970b823440c8c` |
| `experiment_service/server.py` | `2d6f247ed42a93540a4a21de448b07d2490489eefc693c99cf57da862702cd09` |
| `universe_sim/universe.py` | `0db372a8de97229d3fa8ed679d72296e0e8b242942589e2eb0013994cf58ae7a` |
| `agent_kit/LAB_MANUAL.md` | `43c1812d675c96c113b5206475ff928dd496457a2b494c0cd72c021a3460ab8d` |
| `agent_kit/lab.py` | `204551384446a65462cf6a1cc8581421301a753e1f9dccbc654e56354cdf372f` |
| `scoring/judge.py` | `2906c93b3bb0d8369c5b4763cf600200aee795d986a816535b3dbc6c9f073a54` |
| `scoring/judge_batch.py` | `80389e507bfa355fe3799f565589a887aa7c3159214144cca1200e23da865d58` |
| `scoring/consensus_judges.py` | `2fb884a9cb89621e44c09acd77a2ec19081fdaeee6e6d48905d0a62ac0129365` |
| `scoring/consensus_full.py` | `f128b7a45e78f83216c66a262e6bc4db7ac27609b14a2564de13d7a79ff71140` |
| `scoring/theory_scorer.py` | `1d09e6013b1c40a53ab6da3a0e5beb00d9e97b3847e6059f2cba10d2376ffce6` |
| `scoring/funnel.py` | `7b497fcc07b33454edee8d2228e02793416328c488f95c279b703c93a7c4cd72` |
| `scoring/analyze.py` | `6089ddd9f3589fb4c2d29917b3e0d654534a90ac9aff618d2d05177f683bcf26` |
| `scoring/analyze_all.py` | `a31cd32bbb413a25afd1fc28c4b351d9b4d870eda192dfe03187f3f520ebaf91` |
| `scoring/lineages.py` | `adcef3e042fdbf5b03f9f569afe6b699017824883e2072ddfa26f9b35ab11003` |
