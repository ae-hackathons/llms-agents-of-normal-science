# LLMs as Agents of Normal Science: AI Scientist Communities Patch Anomalies in an Invented Universe

Mobolaji Williams. AI Alignment Hackathon Brazil, 2026-12-12.

Communities of LLM scientist agents studied an invented universe with a hidden five-part law. Each community ran for five generations; scientists ran experiments in a simulated lab, wrote papers, cited earlier papers and could attach an executable theory. Across 51 runs (2,487 papers) and seven model configurations, we asked: when an anomaly does not fit their theory, do AI scientists do Kuhn's normal science (local corrections), or do they replace what they have learned?

- Three-page write-up: [`write_up/three_pager.pdf`](write_up/three_pager.pdf)
- Full results, with every pre-registered and exploratory analysis: [`RESULTS.md`](RESULTS.md)
- Design of the hidden universe: [`world_design.md`](world_design.md)
- Pre-registration and amendments: [`PREREGISTRATION.md`](PREREGISTRATION.md), [`AMENDMENT_1_model_replication.md`](AMENDMENT_1_model_replication.md), [`AMENDMENT_2_mixed_community.md`](AMENDMENT_2_mixed_community.md), [`AMENDMENT_3_conditions_C_D.md`](AMENDMENT_3_conditions_C_D.md); setup audit: [`AUDIT_2026-12-10.md`](AUDIT_2026-12-10.md)
- What data is and is not in this repository: [`DATA.md`](DATA.md)

## The hidden universe

Movers ("kivs") travel around rings of stations that hold a load ("sarn"). Agents see only these neutral names and noisy measurements: gates time kivs, gauges read sarn. The hidden law has five principles:

| | Principle | Rule |
|---|---|---|
| P1 | Granularity | Load comes in whole units: $a_i \in \{0, 1, 2, \dots\}$. |
| P2 | Extent | Load shrinks a station, so movers cross it faster: raw extent $f(a) = (1+\kappa a)^{-\gamma}$. |
| P3 | Closure | The ring's total extent is fixed, so shrinking one station stretches all others: $w_i = W f(a_i) / \sum_j f(a_j)$. |
| P4 | Constant pace | Movers cover extent at a fixed pace and do not interact: $\tau_i = w_i / c$. |
| P5 | Carry and drop | A mover leaving station $i$ picks up one unit with probability $p_i = \eta\, a_i/(1+a_i)$, carries it for a fixed extent $D$, and drops it. |

where $a_i$ is the load (whole units) at station $i$; $f$ is a station's raw extent, with constants $\kappa = 0.03$ and $\gamma = 0.7$; $w_i$ is the extent of station $i$; $W$ is the ring's total extent and the sum runs over all stations $j$ of the ring; $\tau_i$ is the time to cross station $i$ at the fixed pace $c$; $p_i$ is the pick-up probability, with $\eta = 0.05$; and $D = 5.5$ is the carry extent.

The idea that unifies P2, P3 and P5 is geometric: load changes the size of space, and space is conserved. At small loads the law looks like "constant speed plus a local boost", and closure shows up as an anomaly: movers are slightly slower everywhere else when load exists anywhere (the Mercury analog).

## Experiment design

- **Community.** Each of five generations has four new scientists; in each of five rounds each scientist writes a paper with probability 1/2, seeing everything filed in earlier rounds. A paper gets a 2,000-credit lab budget and 40 working steps, cites up to three earlier papers, and may attach an executable theory (`theory.py`). Scientists remember nothing except the corpus. Agent code runs in a macOS sandbox that cannot read the simulator, the design notes, the lab state or other agents' work.
- **Conditions.** A: small rings are offered, so closure is easy to see. B: only a window of a 1,000,000-station ring is offered and rings must be built. C: fewer interface hints, a shared per-generation budget, costlier small rings, theory-only papers welcome. D: C plus a neutral or a "trickster revolutionary" persona.
- **Runs.** Claude Haiku 5.5 ran A and B with three seeds each (pre-registered, 6 runs). Five more families ran the same six-run design (Amendment 1): DeepSeek V4.1 Flash, OpenAI GPT-6 Luna, Meta Muse Ember, Gemini 3.1 Flash Lite, Gemma 4 26B. A mixed community with one OpenAI, Google, Meta and Anthropic scientist per generation ran six more (Amendment 2). Meta Muse Ember ran C and D, three seeds each (Amendment 3). In total 51 runs and 2,487 papers.
- **Scoring.** Executable theories are scored on held-out probes against the true simulator (gap closed relative to a simpler baseline law; a principle is "captured" at 0.9). Papers are coded by a blinded Claude Opus 5.5 judge (law-level and principle-level statement of each principle, contribution type, responses to anomalies), with GLM-5.3 on every paper and Grok 4.7 on a 10% sample as consensus judges.

## Main results

Numbers are as reported in [`RESULTS.md`](RESULTS.md); three runs per arm, so results are descriptive.

### Traps: what communities did with an anomaly

- **A Vulcan (Condition C, seed 1).** Early papers stated correctly that kivs do not interact. From generation 2 on, papers claimed a small kiv-kiv interaction instead (kivs released together move faster, "switching on" after about five or six steps), and constant pace (P4) was contradicted in 14 of 48 later papers. In the true simulator the effect comes from carry-and-drop (P5): it is exactly zero with carrying off, and re-simulating 80 of the agents' own group-release experiments, carrying accounts for the whole effect (slope 1.00, correlation 0.999). This community never found carrying. Its interaction term was patched after roughly fifteen failures the papers themselves report; the final form fits its own data (slope 1.11, r 0.98) but fails outside the fitted regime (predicted over true effect: 0.10 for a lone kiv, 4.98 at load 100).
- **The instrument decided the outcome.** Neither C community gauged loaded stations during a group release (0 of 529 and 0 of 1,169 lab runs), and their papers called gauges static while the data showed units leaving at about the rate carrying predicts. C seed 2 patched its way to an effective theory with the wrong mechanism that predicts within about 10% in most new settings. Trickster seed 2 read gauges, saw paired loss and gain, and retired its carried "charge" ("...There Is No Carrying Bonus"). The same anomaly produced a Vulcan in one community, a nearly correct effective theory in another, and the true mechanism in a third.
- **A correct law argued away (Haiku, Condition B, seed 3).** After a paper first stated closure correctly, 11 of the 29 later papers contradicted it.
- **Condition B produced the aether pattern (Haiku).** With only the span, the closure law was never found in two of three runs and was not adopted in the third, while patch or auxiliary-entity responses before closure were far more frequent than in A (B 27, 29, 12 against A 4, 0, 1).

### Normal science, and who finds what

- **Normal science is robust.** From generation 2 on, refinements, tests and replications were at least 60% of papers in every run of every family (61.8% to 100%; robust under Opus codes, 4 of 6 families under consensus codes). Long multi-kiv runs with gauges were under 10% of lab runs in 33 of 36 runs.
- **Matthew effect.** Prior citations predicted new citations (95% bootstrap interval above zero) in every run of Haiku, OpenAI, Gemini and Gemma, 5 of 5 converged Meta runs, and only 1 of 6 DeepSeek runs. Paper quality rarely predicted citation. Agents saw citation counts, so part of this is built into the interface.
- **Two tiers.** DeepSeek and Meta found every principle at law level in every run (complete-theory papers: DeepSeek 6 in 3 runs, Meta 2 in 1 run); OpenAI, Gemini and Gemma mostly found only the local slowing (P2) and constant pace (P4). The tier split lines up with the share of papers with an executable theory (about 78% against 3% to 6%). A strict re-judge left OpenAI with the true closure law in 0 of 6 runs.
- **The geometric idea is almost absent.** Across all 1,743 papers in A and B, one paper was coded as stating P2's principle (that sarn changes an effective size); none in C or D.
- **Mixed community.** It beat the average of its four single-family constituents (HM1 held in A 3 of 3 and B 2 of 3) but never beat its best member, Meta. The Anthropic scientist did not make the most first discoveries (HM2 not held: Anthropic led in 1 of 6 runs, Meta in 5 of 6).
- **Without the scaffolds (C and D).** Meta found closure later than in B, carrying in 1 of 3 runs, and a best theory of about 2.0 against 2.9 (gap closed summed over P2, P3, P5). The trickster persona found carrying in 3 of 3 runs, closure in 2 of 3, and the most diverse laws (10.7 core-law families against 8.7 in C and 5.3 with a neutral persona).

### Pre-registered hypotheses (Haiku confirmatory runs)

H1 (no complete theory) held in 6 of 6 runs; H1a (deep principles rarely found) did not hold; H2a (normal science) and H2c held in 6 of 6; H3a and H3b (condition B delays closure and produces more patches) held in 3 of 3 seed pairs; H4 held. Across families, H2a, H2c and H4 are robust (at least 5 of 6 families); H1, H1a and H3a are not. The pre-registered Lakatos test was not run. Judges are LLMs and are not validated against human coding. See `RESULTS.md` for the full tables, caveats and the audit's limitations.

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
