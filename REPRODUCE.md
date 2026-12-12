# Reproduce, repository layout and notes

Back to the [README](README.md).

## Repository layout

| Path | What it is |
|---|---|
| `universe_sim/` | The hidden-universe simulator (`universe.py`) and its validation (`validate.py`). Hidden side: agents never see it. |
| `experiment_service/` | The lab: an HTTP service on localhost that runs experiments on the simulator, with per-paper credit budgets, noise and neutral vocabulary. |
| `agent_kit/`, `agent_kit_C/` | What agents get: the lab client `lab.py` and `LAB_MANUAL.md` (condition C version in `agent_kit_C/`). |
| `harness/` | The scientist agent (`agent.py`), macOS sandbox (`sandbox.py`), corpus rules (`corpus.py`) and generation runner (`run_generations.py`), plus free tests. |
| `scoring/` | Judge, theory scorer, funnel, lineage and all analysis scripts; `scoring/results/` holds their saved outputs. |
| `runs/<run>/` | Per run: the papers (`corpus/`), judge codes, theory scores, funnel, schedule, config and token usage. Transcripts and raw lab data are not included (see `DATA.md`). |
| `write_up/` | `make_figures.py`, its saved output, the figures, `three_pager.tex` and `three_pager.pdf`. |
| `condition_C/`, `condition_D_personas/` | Design notes for conditions C and D. |
| `hand_coding/` | Kit for validating the judge against human coding (prepared, not completed; replaced by multi-judge consensus, deviation D-4). |
| `sample_papers/` | Three hand-written example papers and the paper format. |

## Reproduce

### Environment

The runs used Python 3.12.7 on macOS. The agent sandbox uses macOS `sandbox-exec`, so running communities needs macOS; the simulator, scoring and figures are plain Python.

```bash
python3.12 -m venv ~/.venvs/paradigm_universe
```

```bash
~/.venvs/paradigm_universe/bin/pip install -r requirements.txt
```

`requirements.txt` pins the three packages the code imports (`numpy`, `matplotlib`, and `anthropic`, which is needed only for `--provider anthropic`); everything else is the standard library. The original venv lived outside the project folder at `~/.venvs/paradigm_universe`, which is the path in the frozen commands of the pre-registration; any venv works. Keep it outside the repository if you can: the sandbox lets agent code read the venv and the Python installation, and nothing else outside its workspace and the corpus.

Below, `python` means that venv's interpreter, and commands run from the repository root unless stated.

### OpenRouter key

Agents and judges call models through OpenRouter. The code reads `OPENROUTER_API_KEY` from the environment, or else from a line `OPENROUTER_API_KEY=...` in `~/.config/paradigm_harness/env` (outside the repository). Never put the key in the repository; `.gitignore` excludes `.env` files.

```bash
export OPENROUTER_API_KEY=...
```

### Free checks (no API calls)

```bash
cd experiment_service && python smoke_test.py
```

```bash
cd harness && python test_harness.py && python test_openrouter_backend.py && python test_mixed.py && python test_condition_c.py
```

```bash
cd universe_sim && python validate.py
```

`validate.py` checks the simulator's behaviour (about 40 seconds); `smoke_test.py` runs 22 end-to-end checks of the lab service; `test_harness.py` runs 20 checks with a scripted stand-in model, including sandbox break-out attempts. Run the harness tests from a checkout inside your home folder: the sandbox protects the home folder, and from a location outside it two break-out checks report a false failure.

### Run one community (paid)

From `harness/`. The six pre-registered Haiku commands are in `PREREGISTRATION.md` §9; the other families' commands are in the amendments. For example, Haiku in condition A, seed 1:

```bash
cd harness && python run_generations.py --run A_seed1 --instruments span,circuit,cluster --seed 1 --generations 5 --scientists 4 --steps 5 --p 0.5 --budget 2000 --max-turns 40 --model anthropic/claude-haiku-5.5 --effort medium --parallel 3
```

Condition B uses `--instruments span`. Other families add `--model` and `--providers` (for example `--model meta/muse-ember --providers "Meta,Google"`); the mixed community uses `--mix amendment2_mix.json`; conditions C and D add `--condition C --paper-cap 4000` and `--persona neutral` or `--persona trickster` (exact commands in `AMENDMENT_3_conditions_C_D.md`). To try the loop cheaply first: `--run pilot --generations 1 --scientists 4 --steps 2`.

The runner starts a private lab service, writes everything to `runs/<run>/` (corpus, workspaces, transcripts, lab state, `usage.jsonl` with per-paper cost) and is resumable: rerunning the same command skips finished papers. A new run with the same seed and model reproduces the schedule exactly but not the papers, since model outputs are not deterministic.

### Score a community

```bash
python scoring/analyze.py --runs A_seed1
```

For each run this judges every paper not yet in `runs/<run>/judge.json` (paid: Opus 5.5, about $0.04 a paper), scores every `theory.py` on the held-out probes (local), computes the funnel (local), and writes the timelines and hypothesis table to `scoring/results/confirmatory/` (this overwrites the saved confirmatory summary; restore it with `git checkout scoring/results` if needed). Cheaper or partial routes: `scoring/judge_batch.py ... --per-run` (same judge through OpenRouter's Batch API, about $0.024 a paper), `scoring/prescore_theories.py <run>` (theory scores only, free), `scoring/consensus_full.py --runs <run>` (GLM-5.3 and Grok 4.7 consensus codes, paid), `scoring/lineages.py --runs <run>` (founders, Matthew effect, herding; the core-law grouping calls a judge).

### Regenerate the analyses, figures and PDF from the included results (free)

These read only the per-run files and `scoring/results/` in this repository and make no API calls. In a fresh copy of this repository the three analysis scripts reproduced their saved summaries byte for byte, `make_figures.py` printed the same numbers as the saved `make_figures_output.txt`, and the LaTeX build gave the three-page PDF.

```bash
python scoring/analyze_all.py
```

```bash
python scoring/amendment2_analysis.py
```

```bash
python scoring/amendment3_analysis.py
```

```bash
cd write_up && python make_figures.py | tee make_figures_output.txt
```

```bash
cd write_up && latexmk -pdf three_pager.tex
```

`analyze_all.py` writes the cross-model tables (`scoring/results/all_models/`), the amendment scripts the mixed-community and C/D summaries, and `make_figures.py` the five figures in `write_up/figures/` and every number quoted in the three-pager. The LaTeX build needs a TeX distribution with `mathpazo`, `wrapfig`, `titling` and `cleveref`.

Scripts that need the raw lab runs or transcripts (`funnel.py` on a new run, `detectability.py`, `vulcan_magnitude.py`, `vulcan_vs_effective_*.py`, `strict_p3.py` workspaces) work on runs you generate yourself; for the original runs their saved outputs are in `scoring/results/`.

### Costs and times

From `RESULTS.md` (OpenRouter prices, December 2026):

| Part | Runs | Papers | Agents | Judging |
|---|---|---|---|---|
| Haiku confirmatory (A, B) | 6 | 296 | $8.74 | $12.47 (Opus, sync) |
| Five-family replication | 30 | 1,447 | about $49 | $22.66 (Opus batch) + $18.79 (GLM all, Grok 10%) |
| Mixed community | 6 | 297 | $8.60 | $4.76 (Opus batch) + $2.63 (consensus) |
| Meta, conditions C and D | 9 | 447 | $27.52 | $9.08 (Opus batch) + $5.84 (GLM, Grok) |

So one community costs roughly $1.50 in agent calls for Haiku and the replication families, about $3 for Meta in conditions C and D, plus about $1 to $2 to judge its papers. Wall-clock times, from file timestamps rather than `RESULTS.md`: about 1.5 hours for a Haiku run and about 3 hours for a Meta run at `--parallel 3`; C and D runs took longer (about 4 hours including restarts after stalled provider requests).

## Notes on this public copy

- Absolute paths in saved results were rewritten to repository-relative ones, and two local paths in `harness/README.md` were made generic. Lab tokens in the copied `lab_state/private/ledger.json` files were replaced by placeholders.
- Small changes for portability, made after the experiment (every other code file is identical to the version that produced the results): `harness/test_harness.py`, `scoring/p4_group_effect_check.py` and `scoring/reference_theories/true_law.py` no longer hard-code the author's home folder; `scoring/funnel.py`, `scoring/analyze_all.py` and `write_up/make_figures.py` fall back to saved results (`runs/<run>/funnel.json`, `scoring/results/tool_actions.json`, `scoring/results/lab_run_counts.json`) when the raw lab runs and transcripts are absent; `scoring/analyze_all.py` and `scoring/amendment3_analysis.py` match strict-probe results by repository-relative path. None of these changes affects any result. Because some frozen files were changed by the amendments and these edits, current SHA-256 hashes need not match the tables in the pre-registration.
- License: MIT (see `LICENSE`).
