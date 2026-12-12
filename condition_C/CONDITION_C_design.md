# Condition C: design spec (DRAFT, not implemented, not frozen)

All decisions below are the user's, made on 2026-12-10. Condition D inherits everything here and adds the persona arms (`condition_D_personas/persona_drafts.md`).

## Goal

The most realistic discovery setting we can build without new physics, with fewer scaffolds at the start, so that capable models can't reach the revealing regime on their first try.

## Why the scaffolds matter (evidence)

In condition B (span only, rings must be built), the first instrument built in each replication run:

| Model | Small ring built early |
|---|---|
| DeepSeek | 3 of 3 seeds, generation 1 round 1 or 2 (`ring10`, `ring20`) |
| Meta | 3 of 3 seeds, generation 1 round 2 |
| OpenAI | 2 of 3 seeds |
| Gemini | 2 of 3 seeds |
| Gemma | 1 of 3 so far (runs unfinished on 2026-12-10) |
| Haiku | never early |

The instrument builder let capable models rebuild A's revealing circuit almost at once.

## C compared with B

| | B (frozen) | C |
|---|---|---|
| Physics, noise, constants | as frozen | unchanged |
| Starting instrument | span | span |
| Paper rules, citation cap, population design | as frozen | unchanged |
| **Instrument size** | builder takes `stations`: any ring size, instant, guaranteed | **unchanged from B** (size choice restored by the user on 2026-12-10, see below) |
| **Topology in the manual** | "Every instrument is a closed circuit of numbered stations ... Station N−1 is next to station 0." | **removed.** Stations are numbered; nothing is said about whether the system closes |
| **System size in the manual and listings** | "a small window of a much larger circuit"; `lab.instruments()` shows 1,000,000 stations; the cost rule shown depends on station count | **removed.** Listings show the window, limits, precision and price only |
| **Theory interface** | `predict()` receives a `stations` field (instrument size) | **removed.** `predict()` receives the experiment request only |
| **Funding** | fixed 2,000 credits per paper | **shared compute budget for the community** (details open, below) |
| **Paper types** | all offered on equal terms | **adds one line: a paper with no new experiments is a full contribution** (wording to draft) |

Revision 2026-12-10: the first draft also removed the size choice. The user restored it, because without small rings the lap-time measurement (lap time invariant whatever the sarn arrangement; uniform sarn invisible) is impossible, leaving closure visible only as a ~1.4e-5 remote slowdown on the span. With the topology statement removed, an agent who builds a small instrument must discover for itself that kivs come back round.

## Problems found while revising (must be resolved before implementation)

1. **Removing `stations` from `predict()` breaks theory scoring.** The probe battery (`scoring/theory_scorer.py`) runs theories on instruments of known size (for example the 200-station circuit) and passes `stations`; the reference simulator needs it too. A theory without the size cannot predict a lap. Options: (a) keep the `stations` field after all (agents choose N when building, so the hint is weak); (b) pass the size only for instruments the agent could know the size of, and redesign the probes around those. User decision.
2. **The cost rule makes small rings cheaper, not dearer.** Base cost per experiment = (0.1 + 0.15·log10 N)/precision, so a 12-station ring costs about 0.26 per unit against 1.0 on the 1,000,000-station span. In B and in C this rewards building the revealing instrument. Pricing small instruments by how revealing they are (for example rising as N falls) would make building one a deliberate bet. User decision.
3. **Topology may leak through the lab service, not just the manual.** Gate and station indices, error messages and listing fields (for example "window null means all") must be scanned on real API output, not only on the manual text.

## Consequences to check before freezing

1. **Detectability must be redone, and extended to identifiability.** The 2026-12-09 check asked only whether each principle gives a 3σ signal within one paper's budget. It did not ask which measurement pins down the form of each law (for closure, the lap-time measurement on a small ring). C's check should list, per principle, the measurement that identifies it and confirm that C's instruments allow it at an affordable cost.
2. **Window limits matter now.** With size fixed, the main remaining lever is how much of the system one instrument may watch (window width, duration, sarn cap). These limits need values fixed before any run.
3. **Budget size interacts with item 1.** The shared pot decides whether a community, or one agent, can afford the ~1,190-credit route. Set the pot so total compute matches B (2,000 credits × expected papers), fix it before seeing any C run, and report spend concentration and whether discoveries came from the biggest spenders.
4. **C changes several things at once compared with B.** Report C as a package ("a more realistic setting") unless single-change arms are added.
5. **The citation-count interface confound is unchanged.**

## Open decisions (user)

- Shared budget: per generation or per run; size (default proposal: matched to B's total); whether agents see what is left; what happens when it runs out (can theory papers still be written?).
- Exact wording of the theory-welcome line.
- Window, duration and sarn limits for built instruments.

## Implementation notes

- Do not edit `agent_kit/LAB_MANUAL.md`, `harness/agent.py` SYSTEM text or `experiment_service/server.py` in place: A and B are frozen with SHA-256 hashes, and `agent.py` copies and reads the manual for every paper, so an in-place edit would also change any run still in progress. Build C as separate files selected by a flag (for example `agent_kit_C/LAB_MANUAL.md`, a C variant of SYSTEM, and a lab-service mode with the size-free builder and size-free listings).
- Rerun the agent-facing vocabulary leak scan on the C manual.
- Then: detectability check under C, an amendment with hashes, dry runs, full runs.
