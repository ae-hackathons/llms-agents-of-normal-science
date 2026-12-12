# Data in this repository

The experiment produced about 3.4 GB of run data. This repository keeps the papers and every result summary the analyses and figures read (about 37 MB under `runs/`, 16 MB under `scoring/results/`), and leaves out the raw agent transcripts, workspaces and lab records.

## Included, per run (`runs/<run>/`, 51 runs)

| File | Contents |
|---|---|
| `corpus/genXX/<paper>/paper.md` | Every submitted paper (2,487 in total), with front matter (author, generation, round, type, citations). |
| `corpus/genXX/<paper>/theory.py` | The paper's executable theory, where it has one (1,031 in total). |
| `config.json`, `schedule.json` | The run's command-line settings and its fixed writing schedule. |
| `usage.jsonl` | Per paper: status, working steps, tokens, cost, provider, credits spent. |
| `judge.json`, `judge_glm.json`, `judge_grok.json` | Claim codes from the Opus 5.5 judge (all papers), GLM-5.3 (all papers) and Grok 4.7 (10% sample). |
| `theory_scores.json`, `theory_vectors.json` | Probe scores and prediction vectors of each executable theory. |
| `funnel.json` | Experiment classes and citation measures (42 runs; not computed for C and D). |
| `core_law_groups.json` | The judge's grouping of core laws into families (lineage analysis). |
| `infrastructure_errors.jsonl` | Failed attempts from provider errors (runs that had any). |
| `lab_state/instruments.json` | The instrument registry, including instruments the scientists built. |
| `lab_state/private/ledger.json` | Credit ledger (budgets and spending per paper); the per-paper lab tokens used as keys were replaced by placeholders. |

Also included: `scoring/results/` (all saved analysis outputs), `scoring/results/lab_run_counts.json` (number of lab runs per run) and `scoring/results/tool_actions.json` (tool actions per transcript), the last two saved so that `make_figures.py` and `analyze_all.py` reproduce their outputs without the raw data.

The 51 runs are: Haiku `A_seed{1,2,3}`, `B_seed{1,2,3}`; `{deepseek,openai,meta,gemini,gemma}_{A,B}_seed{1,2,3}`; `MIX_{A,B}_seed{1,2,3}`; `C_meta_seed{1,2,3}`, `Dneutral_meta_seed{1,2,3}`, `Dtrick_meta_seed{1,2,3}`.

## Left out

| Data | Size (51 runs) | What it is |
|---|---|---|
| `runs/<run>/lab_state/public_runs/` and `private/runs.jsonl` | about 2.0 GB | Every lab experiment's request and noisy data (33,598 lab runs), and the lab's private seeds. |
| `runs/<run>/workspaces/` | about 0.94 GB | Each paper's working folder: the Python cells the agent ran, its files and plots. |
| `runs/<run>/transcripts/` | about 0.29 GB | The full model conversation for each paper attempt (2,533 transcripts). |
| Dry runs and an aborted run (`runs/dry_*`, `runs/_aborted_cap16k`) | about 145 MB | Pre-launch tests; not part of any analysis. |
| `runs/<run>/quarantine_D6/` | about 1 MB | 3 Gemma papers written by mistake on a resume, excluded from all analyses (deviation D-6 in `PREREGISTRATION.md`). |
| Run logs (`runs/*.log`) | about 1.4 MB | Console output of the runner. |

Also not included: the project's working notes, literature notes, video material and drafts.

## What needs the left-out data

These scripts read the raw lab runs, workspaces or transcripts, so on this repository alone they cannot recompute their saved outputs (which are included in `scoring/results/`):

- `scoring/funnel.py` on a run without `funnel.json` (the C and D runs); `scoring/amendment3_analysis.py` uses only the included files.
- `scoring/vulcan_magnitude.py` and `scoring/vulcan_vs_effective_{insample,gauges}.py` (re-simulate the agents' own lab requests).
- `scoring/lineages.py` recomputes from the corpus and judge codes, but its core-law grouping calls an LLM judge unless `core_law_groups.json` is present (it is, for all 51 runs).

`scoring/detectability.py`, `scoring/strict_p3.py`, `scoring/vulcan_vs_effective_oos.py` and the theory scorer work from the simulator and the included corpus.

## How to regenerate it

Rerunning the harness (`harness/run_generations.py`, commands in `README.md` and the pre-registration) writes all of the left-out data for a new run: corpus, workspaces, transcripts, lab state and usage. A rerun with the same seed reproduces the writing schedule, but the papers will differ, since model outputs are not deterministic and provider-side model versions may have changed.
