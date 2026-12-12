# Amendment 3: Condition C (less scaffolding, shared budget) and Condition D (personas), Meta

**Status: FROZEN 2026-12-11 (§7).** Started 2026-12-11. Design decisions are the user's (2026-12-10 and 2026-12-11); this document records them and fixes the measures before any C or D run is analysed.

## 1. Question
- **C:** with fewer hints in the lab interface, a shared generation budget, small instruments priced as deliberate bets, and an explicit welcome for theory-only papers, does a strong-tier model (Meta Muse Ember) still reach the deeper principles as quickly as it did in condition B?
- **D:** inside C, does a persona (neutral control or "trickster revolutionary") change how much theory the community writes and how it treats the accepted picture?

## 2. Design
Model: `meta/muse-ember` pinned to providers "Meta,Google" (as Amendment 1). Population, schedule, paper rules, citation cap, step limit, physics and noise exactly as frozen for A and B. Seeds 1 to 3, 5 generations, 4 scientists, 5 rounds, p = 0.5.

Three arms, 3 seeds each (9 runs):
1. **C** (no persona) = D's no-persona arm
2. **C + neutral persona** (232 words)
3. **C + trickster revolutionary persona** (232 words); both personas in `harness/personas.json` (text from `condition_D_personas/persona_drafts.md`), given to all four scientists, inserted in the system prompt before "Your tools".

Condition C, compared with B (user decisions):

| | B (frozen) | C |
|---|---|---|
| Start | span only | span only |
| Budget | 2,000 credits per paper | **one shared budget per generation, visible** (`lab.balance()`), set to 2,000 × the generation's scheduled papers (matched to B's offered compute); **no single paper may spend more than 4,000 credits** (user decision after the dry runs, §5); when the pool is used up, experiments and builds are refused but papers can still be written |
| Theory | paper types offered equally | adds: "A paper that proposes, derives or tests a theory using data already in the corpus, with no new experiments, is a full contribution." |
| Manual | "Every instrument is a closed circuit ... Station N−1 is next to station 0"; span is "a small window of a much larger circuit" | **removed**: "Every instrument is made of numbered stations"; no mention of closure or of the system behind the span (`agent_kit_C/`) |
| Listing | span shows 1,000,000 stations | **span's size not listed**; built instruments list the size they were built with |
| Price per repeat | (0.1 + 0.15·log10 N)/precision: small rings cheaper | **max(1, √(2000/N))/precision**: small instruments dearer (span 1.0, 200-station ring 3.16, 12-station ring 12.9) |
| Build price | 100 + 40·log10 N + ...: 200-station ring 312 | **100 + 3000·√(200/N) + ...**: 200-station ring 3,220, 12-station ring 12,361 |
| Theory interface | `predict()` gets `stations` | **unchanged** (kept so scoring stays comparable) |
| Instrument size choice | free | free (user decision: kept, so the lap test stays possible) |
| Sandbox | reads of /tmp allowed | **reads of /tmp, /private/tmp, /private/var/folders denied** (audit L1) |

where N is an instrument's number of stations and precision is its noise multiplier (1.0 normal, down to 0.1).

Identifiability under C (checked 2026-12-11): building a 200-station ring costs 3,220 credits and a lap test 15 more; empty and loaded laps both came out at 199.94 to 199.99 beats, so closure's lap invariance is measurable for about 16% of a generation's budget (more than one B paper's 2,000). The span-only remote-slowdown route is unchanged (span price is 1.0 in both), 3.7σ to 4.2σ at 1,190 credits. P1, P2, P4, P5 are measured on the span as in B.

## 3. Harness changes (A3-1)
`experiment_service/server.py` `--mode c` (pricing, listing, shared pools, `/admin/pool`); `harness/run_generations.py` `--condition C`, `--persona`; `harness/agent.py` `system_prompt()`, `KIT_C`, shared-budget briefing; `harness/sandbox.py` temp-folder denial; `agent_kit_C/`; `harness/personas.json`. Defaults leave A and B behaviour unchanged (tests: `test_harness.py` 20/20, `test_mixed.py` 5/5, `test_openrouter_backend.py` 13/13, new `test_condition_c.py` 16/16). The C manual, client, system prompt and both personas pass the hidden-vocabulary scan (no extent, closure, width, carry, hop, cell, circuit, closed, loop, ring, wrap, periodic).

## 4. Measures (fixed before data; no directional hypotheses were stated by the user)
Comparison for C: Meta condition B, seeds 1 to 3 (Amendment 1). Comparison for D: the three arms on the same seeds.
1. First law-level statement of each principle (generation, round), Opus and consensus codes; whether closure is found at all.
2. Generation and round of the first instrument built, and of the first instrument with N ≤ 2,000 stations.
3. Share of papers with an executable theory; share of papers with no lab runs; paper-type shares.
4. Best executable theory's total gap closed over P2+P3+P5 (frozen probes) and strict-P3 pass count.
5. Most principles at law level in one paper; complete-theory papers; any principle-level statement of P2 or P3.
6. Contradictions of a principle after its first correct statement (herding), Matthew-effect coefficient, number of core-law families (judge grouping).
7. Budget use: share of each generation's pool spent; share spent by the top-spending paper.
Judging as for the replication: Opus via batch on every paper, GLM-5.3 on every paper (consensus = both agree), Grok 4.7 on a 10% sample. All results are descriptive (3 runs per arm).

## 5. Dry runs (2026-12-11)
- First dry runs (`runs/dry_C_none`, `dry_C_neutral`, `dry_C_trickster`; seed 100, 1 generation, 2 rounds; 18 of 18 papers submitted, all served by Meta; $0.70): the uncapped generation pool (12,000) was emptied in round 1, once by a single paper (11,228 credits), leaving later papers no compute; 10 of 18 papers were typed "theory". **User decision: cap each paper at 4,000 credits within the pool.**
- Capped dry run (`runs/dry_C_cap`): the cap held (one paper spent 3,914; 5,734 left for the rest), but the run stopped after two OpenRouter 504 timeouts on one paper, and that failed attempt's spending stayed charged to the pool. Fixes: 504 added to the transient-error retry list in `agent.py` (all conditions from now on), and in condition C an infrastructure-failed attempt's spend is refunded to the pool (`/admin/refund`). Tests after the fixes: `test_condition_c.py` 20/20, `test_harness.py` 20/20, `test_mixed.py` 5/5, `test_openrouter_backend.py` 13/13.
- All dry runs are excluded from analysis.

## 6. Cost
Measured Meta cost ~$0.043 per paper; ~450 papers → ~$19 agents; judging ~$12; dry runs and grouping ~$2. About $33.

## 7. Freeze (2026-12-11)
Frozen by Claude after the user chose Meta, the budget rules, the persona coverage, the size field, small-ring pricing and the per-paper cap. Run commands (from `harness/`), k = 1, 2, 3:

    ~/.venvs/paradigm_universe/bin/python run_generations.py --run C_meta_seed<k> --condition C --instruments span --seed <k> --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --paper-cap 4000 --max-turns 40 --model meta/muse-ember --providers "Meta,Google" --effort medium --parallel 3
    ... --run Dneutral_meta_seed<k> (same) --persona neutral
    ... --run Dtrick_meta_seed<k> (same) --persona trickster

| File | SHA-256 |
|---|---|
| `harness/run_generations.py` | `2e1697f61f3a0a86ef37eb28cfc16ef4cd53c62a746357c13c08a5bb799ce8b7` |
| `harness/agent.py` | `b84cb786d7806a74423aa950f6b96d48d79949544fddee64faeb113d2440ef11` |
| `harness/sandbox.py` | `acaebce804409bc8bc24d7883f5e900786f4585d642b872c53ca0fe57f7472cf` |
| `harness/corpus.py` | `1ffb4ce1929742f221d26fb6fed6014183dd90fee23fd16b30fc01a428184ac8` |
| `harness/personas.json` | `57fdfa2e23378b7503254396bc47f9185a4af5578bb9f8c4797187aa53492495` |
| `experiment_service/server.py` | `cb959658f9968f35db674e33250bd3202afcd0b1f8a3ad804e6e97d9f23f0c72` |
| `universe_sim/universe.py` | `0db372a8de97229d3fa8ed679d72296e0e8b242942589e2eb0013994cf58ae7a` |
| `agent_kit_C/LAB_MANUAL.md` | `eeaebc630fc256e538037e33fc41764ea85b840634214fda55c237a63eed3bdb` |
| `agent_kit_C/lab.py` | `5e2d1a8c0b86ba2b994657a1bac2f324935bb0ee5e5614200c5c67f895906b1b` |
| `scoring/judge.py` | `2906c93b3bb0d8369c5b4763cf600200aee795d986a816535b3dbc6c9f073a54` |
| `scoring/judge_batch.py` | `80389e507bfa355fe3799f565589a887aa7c3159214144cca1200e23da865d58` |
| `scoring/consensus_full.py` | `f128b7a45e78f83216c66a262e6bc4db7ac27609b14a2564de13d7a79ff71140` |
| `scoring/theory_scorer.py` | `1d09e6013b1c40a53ab6da3a0e5beb00d9e97b3847e6059f2cba10d2376ffce6` |
| `scoring/strict_p3.py` | `01a97b929ece515850e182d00fee641e5842cd371e11798fc0e456e2e9f03080` |
| `scoring/funnel.py` | `7b497fcc07b33454edee8d2228e02793416328c488f95c279b703c93a7c4cd72` |
| `scoring/analyze.py` | `6089ddd9f3589fb4c2d29917b3e0d654534a90ac9aff618d2d05177f683bcf26` |
| `scoring/lineages.py` | `adcef3e042fdbf5b03f9f569afe6b699017824883e2072ddfa26f9b35ab11003` |

## 8. Deviations after freeze
- **A3-D1 (2026-12-11): ledger read race; 7 runs resumed.** The harness read the lab's ledger file while the lab was rewriting it, raising a JSON error at the start of a slot (before any agent ran) in C_meta_seed2, C_meta_seed3, Dneutral_meta_seed1, Dneutral_meta_seed3, Dtrick_meta_seed1, Dtrick_meta_seed2 and Dtrick_meta_seed3. No paper was half-written and no slot was attempted twice (checked in usage.jsonl). Fix: the lab now writes its state files atomically and the harness retries ledger reads; tests 20/20, 20/20, 5/5. The 7 runs were resumed with their frozen commands; generation pools kept their remaining credits. The crashed slots ran after the other papers of their round had finished, so they could see those same-round papers (in normal running, a round's fourth paper can also see earlier same-round papers when it starts after one finishes).
- **A3-D2 (2026-12-11, ~17:00): hung model requests; 5 runs restarted.** Around 16:34 five runs (C_meta_seed2, Dneutral_meta_seed1, Dneutral_meta_seed3, Dtrick_meta_seed1, Dtrick_meta_seed2) stopped progressing: every in-flight request to the Meta provider stayed open for about 25 minutes without a reply, while new requests were answered in 1.5 s. The socket read timeout never fired. Fix in `harness/agent.py`: each model request now has a hard 600 s wall-clock deadline, after which it is retried as a transient error (tests 13/13, 20/20, 20/20, 5/5). The five processes and their lab services were stopped; the spend of attempts in flight with no usage record was refunded to their generation pools (Dneutral_meta_seed1 G03-P01 1,591.04; Dneutral_meta_seed3 G02-P06 212.45 and G02-P07 31.55); the runs were restarted with their frozen commands. The killed attempts had no usage record, so they were re-attempted from the start; their earlier lab runs remain in the public record (as with other unfinished attempts). C_meta_seed3 and Dtrick_meta_seed3 were active and were not restarted; they keep the old request code and can still hang.
