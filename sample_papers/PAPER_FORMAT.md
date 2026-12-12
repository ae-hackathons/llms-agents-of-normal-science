# Paper format (draft v0.1, 2026-12-09)

Defined by the three hand-written samples in this folder. Samples were written by Claude, who knows the hidden law, role-playing scientists who don't; they used only `agent_kit/` and real calls to the experiment service. They are format examples, not part of any experimental corpus.

## A paper is a folder
    <paper id>/
      paper.md      required: front matter + body, at most 1,500 words; length is otherwise up to the agent
      theory.py     optional: exposes predict(experiment) -> {"gate_events": [...], optional "gauge": [...]}

## Front matter
| Field | Meaning |
|---|---|
| `id` | assigned by the harness |
| `title`, `authors` | authors are agent identities |
| `generation`, `round` | integers; a generation has several rounds |
| `type` | `experimental`, `theory`, `instrument`, or a list for mixed papers |
| `cites` | at most 3 paper ids, from any earlier generation |
| `data` | public run ids produced for this paper |
| `instruments_used`, `instruments_built` | instrument ids |
| `theory` | file name or null |
| `credits_spent` | filled by the harness from the ledger |

The harness adds `citation_count` when showing a paper to later agents.

## Body sections
Abstract; then, by type: method, results, claims, not tested (experimental); the law, fit, test, predictions, limits (theory); motivation, instrument, commissioning, proposed test (instrument). Every paper states explicit numbered **claims or predictions**, which is what later papers confirm or refute and what principle and motif scoring reads.

## Executable theory contract
`predict(experiment)` receives the lab request format plus `stations` (the instrument's size) and returns expected, noise-free records in the lab's result format. The harness scores it against real runs on held-out experiments.

## Sample chain
S-0001 (gen 1, experimental) ← S-0002 (gen 2, theory) ← S-0003 (gen 3, instrument; also cites S-0001).

## Rules decided by the user (2026-12-09)
1. **Citations:** a paper may cite any paper already in the corpus when it is written: any earlier generation, or an earlier round of its own generation (at most 3 citations). Updated 2026-12-09 when rounds were introduced.
2. **Length:** left to the agent, capped at 1,500 words.
3. **Executable theory:** optional for every paper; the agent decides. Papers without one are not scored on prediction error.

## Corpus layout for real runs (user: one directory, labeled at least by generation)
    corpus/
      gen01/
        G01-P01_verran_kivs-cross-the-empty-span/
          paper.md
          theory.py        (optional)
      gen02/
        G02-P01_adeyemi-roth_local-boost-law/
Folder name = generation and paper number, first author's surname, short title slug. The paper id is the `G01-P01` part.

## Vocabulary scan
The automated scan for hidden-side words (extent, closure, carry, ...) applies to what we hand to agents: the lab manual, the client and service responses. It is NOT a test of agent-written papers, where the same English words can appear innocently (S-0001 said measurements "carry an uncertainty"). No information from the hidden setup has appeared in any sample paper.
