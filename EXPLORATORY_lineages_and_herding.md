# Exploratory analysis plan: founders, Matthew effect, herding

**Exploratory, not pre-registered.** Requested by the user on 2026-12-10, after the Haiku results were seen. Every result from this plan is labelled exploratory. The definitions below were proposed by Claude and **approved by the user on 2026-12-10**.

## Questions (user)
1. Is there a **theoretical founder**: a scientist whose paper led to the largest lineage of later work?
2. Is there a **competing theoretical founder**: a scientist in a later generation who tried to overturn the founder's model and proposed something new?
3. Are there signs of the **Matthew effect** and of **community herding**?

## Data available in every run
- The citation graph (each paper cites at most 3 earlier papers).
- Authors, generation and round of every paper.
- Judge codes, including each paper's one-line core law, anomaly responses and contribution type.
- Probe scores of executable theories, against ground truth.
- What each agent was shown: the briefing lists the 25 most recent papers with citation counts, and `list_papers` sorts by citation count. So citation counts were visible and ranked, which matters for (3).

## Proposed definitions
**Lineage of a paper:** all later papers that cite it directly or through a chain of citations (its descendants). A narrower variant counts only descendants that keep the same core law (judge grouping of core laws).

**Theoretical founder:** in each run, the author of the paper with the largest lineage among papers that propose a law (contribution "new phenomenon", "refinement" or "reinterpretation" with a stated core law). Reported: lineage size, share of all later papers, whether the founder's law is correct (probe and judge scores), and the founder's generation.

**Competing founder:** a later scientist whose paper (a) cites the founder's lineage, (b) is coded as revising the core law ("revise_core" or "reinterpretation") and contradicting the founder's law, and (c) starts a lineage of its own. Reported: lineage size, whether it displaced the founder's lineage (share of citations in later generations), and whether the competitor was closer to the truth.

**Matthew effect:** each time a paper chooses its citations, did a paper's existing citation count predict being cited beyond its age, generation and quality (probe score, judge law-level count)? Method: a conditional-logit (discrete choice) model over the papers available at that moment. Also reported: the citation Gini coefficient over generations.

**Herding:**
- (a) Convergence: the share of each generation's papers that adopt the dominant core law, and how sharply that share jumps (cascades).
- (b) Evidence-insensitive adoption: how often a law is adopted after a paper in the corpus had already reported an anomaly against it.
- (c) Herding on wrong laws: convergence onto a law that probes show is wrong (for example, condition B papers contradicting closure).

**Caveats:**
- **Visible counts.** Citation counts are shown to agents and used to sort papers, so a Matthew effect partly reflects how the interface presents papers. Telling that apart would need a condition with counts hidden, which was proposed earlier as a later comparison.
- **Small corpora.** About 50 papers per run, so per-run estimates are noisy.

## Runs covered
The six Haiku runs first (they exist now), then the Amendment 1 and Amendment 2 runs when they finish.
