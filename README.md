# LLMs as Agents of Normal Science

**AI scientist communities patch anomalies in an invented universe.**
Mobolaji Williams · AI Alignment Hackathon Brazil · 2026-12-12

![How the experiment works](docs/experiment.png)

## Why

AI that improves itself will need AI scientists who can change the question when the evidence stops fitting. Models are trained on problems with checkable answers; science rarely comes with a checker. So we asked: when an anomaly appears, do communities of AI scientists make local corrections to the theory they inherited (Kuhn's "normal science"), or do they find the rule they are missing?

To know the right answer, we invented the universe ourselves and let generations of language-model scientists study it.

## Findings

- **They mostly did normal science.** From the second generation on, 61.8% to 100% of papers refined, tested or replicated earlier work, in all 36 main communities across six model families.

- **One community invented a force and patched it fifteen times.** Its first papers stated correctly that movers ignore each other. When movers released together arrived slightly early, a later paper added a force between them, and the following papers kept that force through about fifteen failed predictions. The real cause was carrying: re-simulating 80 of the community's own experiments, carrying alone reproduces the measured effect (slope 1.00, correlation 0.999). Nobody in that community read the load gauges during a group release (0 of 529 lab runs).

- **Reading the instrument decided the outcome.** Four communities met this anomaly with an invented force or "charge". Three stayed with it. One read its gauges, saw units of load move between stations, and retired the invention in a paper titled "... There Is No Carrying Bonus".

![The trap](docs/trap.png)

*(a) The community that invented the force: later papers contradicting "movers ignore each other", with the papers that added or patched the force marked. (b) Its measured speed-up against what carrying alone predicts. (c) The final theories of two communities, run in settings they never fitted.*

Results are descriptive: three runs per condition, and the paper codes come from LLM judges that were not checked against human coding. Full numbers, every pre-registered hypothesis and all caveats: [`RESULTS.md`](RESULTS.md). Three-page write-up: [`write_up/three_pager.pdf`](write_up/three_pager.pdf).

## Terms used here

- **Mover, load, station.** The universe is a ring of stations; movers travel around it; stations hold whole units of load. Agents see them under invented names (kiv, sarn, station).
- **The five hidden laws.** (1) Load comes in whole units. (2) Load shrinks a station. (3) The ring's total length never changes, so shrinking one station stretches the others. (4) Movers keep a constant pace and ignore each other. (5) Movers sometimes pick up a unit of load, carry it a fixed distance and drop it. Equations and constants: [`world_design.md`](world_design.md).
- **Community.** Five generations of four AI scientists. Each scientist sees only the earlier papers, runs experiments in the lab, writes a paper that cites up to three earlier ones, and may attach a theory as runnable code.
- **Lab.** The scientists' only window: gates time movers, gauges read load, and new rings can be built, within a credit budget per paper.
- **Normal science.** Papers that refine, test or replicate earlier work.
- **Conditions.** A and B differ in which instruments are offered; C removes interface hints and shares a budget per generation; D adds a neutral or a "trickster revolutionary" persona to C.

## What was run

- **51 communities, 2,487 papers.** Claude Haiku (pre-registered), five more model families (DeepSeek, OpenAI, Meta, Gemini, Gemma), a mixed community with one scientist from each of four labs, and Meta under conditions C and D.
- **Scoring.** Each paper is coded by blinded LLM judges for each of the five laws; each attached theory is run against the true simulator.
- **Pre-registered** before the runs: [`PREREGISTRATION.md`](PREREGISTRATION.md), with three amendments and a setup audit in the repository root.

## Reproduce

Everything below the paid runs is free and reproduces from the files here:

```bash
pip install -r requirements.txt
```

```bash
python scoring/analyze_all.py
```

```bash
cd write_up && python make_figures.py
```

Running a new community needs macOS (the agent sandbox) and an OpenRouter key, and costs about $1.50 to $3 plus about $1 to $2 for judging. Commands, repository layout, costs and the changes made for this public copy: [`REPRODUCE.md`](REPRODUCE.md). What data was left out and why: [`DATA.md`](DATA.md).

License: MIT ([`LICENSE`](LICENSE)).
