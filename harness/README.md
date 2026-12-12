# Scientist agent and harness (hidden side)

Runs generations of scientist agents against the lab service and files their papers.

## Files
- `agent.py`: one agent writing one paper. System prompt, four tools (`python`, `list_papers`, `read_paper`, `submit_paper`), the tool loop, a real backend (Anthropic SDK) and a scripted backend for free tests.
- `sandbox.py`: runs agent-written Python under macOS `sandbox-exec`.
- `corpus.py`: paper folders, front matter, citation counts, submission rules (1,500 words, 3 citations from earlier generations).
- `run_generations.py`: starts a private lab service per run, grants budgets, runs agents (in parallel within a generation), files papers, records token usage. Resumable: papers already on disk are skipped.
- `test_harness.py`: 19 checks with a scripted stand-in model, no API calls.

## Run
    ~/.venvs/paradigm_universe/bin/python test_harness.py                       # free
    ~/.venvs/paradigm_universe/bin/python run_generations.py --run pilot --generations 1 --scientists 4 --steps 5 --verbose   # PAID model calls

Providers (`--provider`):
- `openrouter` (default): any model on OpenRouter, e.g. `--model anthropic/claude-opus-5.5` (default), `anthropic/claude-sonnet-5.5`, `anthropic/claude-haiku-5.5`, or another vendor's model. Needs `OPENROUTER_API_KEY` in the environment or in `~/.config/paradigm_harness/env` (outside the repository). Anthropic models get automatic prompt caching; cost is taken from OpenRouter's own `usage.cost`.
- `anthropic`: Anthropic's SDK directly (`ant auth login` or `ANTHROPIC_API_KEY`), model `claude-opus-5-5` by default.

Effort defaults to `medium` (`--effort`). `test_openrouter_backend.py` checks the OpenRouter backend against a local fake server (12 checks, free).

## What the sandbox enforces (verified by test_harness.py)
Agent code can read only its workspace, the corpus and the Python installation; write only inside its workspace; connect only to the lab service on localhost. It cannot read the simulator, `world_design.md`, project notes, lab state, other agents' workspaces or transcripts, or anything else under the home folder; cannot reach the internet; cannot list processes; and has no admin key in its environment.

## Known limits
- macOS only (`sandbox-exec`).
- The base Python installation is readable from the sandbox; it holds no project material.
- The model itself is not sandboxed, only the code it runs: its knowledge of the project comes solely from the system prompt, lab manual, corpus and tool results.
- Neither real-model path has made a live call yet; the OpenRouter backend is tested only against a local fake built from OpenRouter's documentation (read 2026-12-09). First live use is the dry run.
- Agents writing in the same round cannot see each other's papers, but an instrument built mid-round is usable by peers at once.

## Population model (user design, 2026-12-09)
Each generation is a new crop of uniquely named scientists (`--scientists`, default 4). A generation has `--steps` rounds (default 5). In each round every scientist writes a paper with probability `--p` (default 0.5), seeing everything filed in earlier rounds. Papers per scientist are therefore Binomial(steps, p), mean 2.5 at the defaults, and a generation averages scientists × steps × p papers (10 at the defaults). The schedule is fixed by `--seed` and saved to `schedule.json`. Each paper gets a fresh workspace and budget; a scientist's only memory of their earlier papers is the corpus.
