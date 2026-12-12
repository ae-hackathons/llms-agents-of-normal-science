# Experiment service (hidden side)

The only door between scientist agents and the hidden universe. **Agents must never be able to read this folder or `../universe_sim/`.** They get only `../agent_kit/` (`lab.py` and `LAB_MANUAL.md`), a `LAB_URL` and a per-paper `LAB_TOKEN`.

## Run
    EXPERIMENT_ADMIN_KEY=<secret> ~/.venvs/paradigm_universe/bin/python server.py --port 8765
    ~/.venvs/paradigm_universe/bin/python smoke_test.py     # 22 end-to-end checks, throwaway state

The harness creates each paper's budget with `POST /admin/grant` (header `X-Admin-Key`), body `{"token", "credits", "paper_id"}`.

## What agents see
Neutral names only: station (cell), sarn (load), kiv (mover), gate (boundary detector), gauge (load reading), beats (time). Noisy gate times and gauge readings. Fractional sarn deposits are realised as whole units at random, so granularity is not given away by the interface. Refusals are generic. Hidden internals (extents, constants, carried units, seeds) are never returned.

## State (`state/`, not for agents except through the API)
- `instruments.json`: registry, including scientist-built instruments
- `public_runs/<run_id>.json`: every run's request and data, public through `GET /data/<run_id>`
- `private/ledger.json`, `private/runs.jsonl`: budgets, tokens and seeds

## Tunable placeholders
Noise tiers, the cost rule, instrument limits and build-cost formula are at the top of `server.py`. Paper budget (2,000 credits in the smoke test) is set by the harness.

## Known limit
The server process is the sandbox boundary for the simulator, but keeping agents out of these files is the agent harness's job (roadmap step 4). It is not enforced here.
