# World design: hidden universe, apparatuses and probing interface

*Draft v0.2, 2026-12-09. Principles drafted by Claude at the user's request; simulated and validated (see Validation results); user approved the v0.2 changes (bigger long track with load cap, carry-and-drop). All constants are placeholders. This file must never be visible to the scientist agents.*

## Agreed structure (user + Claude, 2026-12-09)
- **One universe, one hidden law, layered truth**: a discrete rule at the bottom; at larger scales a self-shaped geometry obeying a global invariant; in ordinary regimes a simple local law (the "pretty good" approximation).
- **Three apparatuses** = three experimental scenarios that agents can probe. User requirement: every apparatus runs the *same full law with all principles*; only scale makes some principles look irrelevant.
- **Three depths of discovery**, reached in order: (A) the dynamics are nonlocal; (B) "forces" are really geometry, and two channels unify; (C) the continuum picture is wrong.
- Agents get **raw measurements only**. Derived concepts (an "energy") must be invented in papers and inherited by citation. Track concept formation.
- Headline output: for each layer, the generation where it is first proposed and the generation where the community adopts it (possibly never).
- Scores reported separately: predictive accuracy on held-out setups; principle recovery; concept formation.
- Agents may use equation-discovery tools. Discoverability is not guaranteed, but the anomalies must be detectable within budget.
- Build order: full universe from the start; open apparatuses 1 and 2 first, add 3 once the loop runs.

## Draft principles (internal names; agents never see these words)

The universe is a closed ring of K **cells**. There are two kinds of indivisible units: **load** units, which sit in cells, and **movers**, which travel around the ring with a fixed heading.

- **P1 Granularity.** Load and movers come in whole units. A cell's load a_i is a non-negative integer.
- **P2 Extent.** Each cell has an extent (how "wide" it is to a mover). Load shrinks it. Raw extent:

  $$f(a) = (1 + \kappa a)^{-\gamma}$$

- **P3 Closure (the global invariant).** The ring's total extent is always exactly $W$. So the actual extent of cell $i$ is

  $$w_i = W\,\frac{f(a_i)}{\sum_{j=1}^{K} f(a_j)}, \qquad \sum_{i=1}^{K} w_i = W$$

  Adding load anywhere shrinks that cell and stretches every other cell.
- **P4 Constant pace.** A mover covers extent at a fixed pace $c$. It crosses cell $i$ in time

  $$\tau_i = \frac{w_i}{c}$$

  Movers do not interact with each other.
- **P5 Carry and drop** (revised 2026-12-09; replaces the one-cell drag of v0.1). When a mover leaves cell $i$ and is not already carrying, it picks up one load unit with probability

  $$p_i = \eta\,\frac{a_i}{1 + a_i}$$

  It carries the unit while it covers a fixed extent $D$, then sets it down in whatever cell it is in. Carried load is in no cell. Because $D$ is measured in extent, the number of cells a unit travels depends on the load along the way and, through closure, on the load everywhere. Load moves in no other way.
- **Stochasticity.** Drag is random (P5); crossing times get a small multiplicative jitter.

Placeholder constants: κ, γ (a non-integer such as 0.7), c, W, η, jitter size.

### Continuum form (large loads, many cells)
Mover position $x(t)$ in cell-index coordinates, load density $a(x,t)$, mover flux $J(x,t)$:

$$\frac{dx}{dt} = \frac{c}{W}\,\frac{\displaystyle\int_0^K f\big(a(y,t)\big)\,dy}{f\big(a(x,t)\big)}$$

$$\frac{\partial a}{\partial t}(x,t) = -\eta J\,g\big(a(x,t)\big) + \eta J\,g\big(a(x-\ell,t)\big), \qquad g(a)=\frac{a}{1+a}, \qquad \int_{x-\ell}^{x} w(y,t)\,dy = D$$

(Sketch for a steady same-heading stream of flux $J$, ignoring the delay while load is carried; $w(y) = W f(a(y))/\int_0^K f$ is the local extent per cell, so the carry distance $\ell$ in cells is itself nonlocal.)

The integral over the whole ring is what makes the law nonlocal.

### Weak-load expansion (how the truth turns into "main term + corrections")
For small $\kappa a$, with $\bar a = \frac{1}{K}\int_0^K a(y,t)\,dy$ the ring-average load:

$$\frac{dx}{dt} \approx v_0\,\Big[\,1 + \gamma\kappa\,\big(a(x) - \bar a\big) + \dots\Big], \qquad v_0 = \frac{cK}{W}$$

- **"Pretty good" law:** movers travel at constant speed v0.
- **First anomaly:** movers speed up inside loaded regions. Natural patch: a local "boost" proportional to load (an aether-like medium theory).
- **Second anomaly (the Mercury analog):** movers are slightly *slower* everywhere else when load exists anywhere, by γκā. Natural degenerate fixes: refit v0 per experiment, or postulate unseen load (a Vulcan).

## The unification test
Under P3 + P4 with static load, **a mover's time around the whole ring is exactly $W/c$, whatever the load distribution:**

$$T_{\text{ring}} = \sum_{i=1}^{K} \tau_i = \frac{1}{c}\sum_{i=1}^{K} w_i = \frac{W}{c}$$ A boost patch fitted to local speeds predicts shorter round trips when load is added; the truth says no change. With drag on (P5) the invariance is only near-exact, giving a further small anomaly.

## Apparatuses (same code, same law, different scale and access)
| Apparatus | Scale | Agents can measure | Looks like | Hidden in plain sight |
|---|---|---|---|---|
| 1. Long track | K = 1,000,000, load capped at 1,000 units per experiment, big loads, access to a short segment only | mover positions and speeds at detectors; load readings | constant speed + local boost near load | closure effect ~ (segment load)/K, tiny; grains averaged out |
| 2. Loop | K medium, big loads, whole ring accessible | transit and round-trip times; arrival times of mover bursts | global compensation; round-trip invariance | grains averaged out |
| 3. Small array | K ≈ 12, loads 0 to 5 | individual crossing times, single drag events | crossing times take discrete values; drag is one unit at a time | closure is large but stepwise |

## Probing interface (what agents get)
- An **experiment API** served from a separate sandboxed process. Agents never see simulator source, this file, or constant values.
- A request specifies: apparatus; preparation (load amounts at chosen cells, within limits; movers launched at chosen cells with a heading); detectors (limited number; finer time resolution costs more); run duration.
- It returns noisy records: detector time series, load readings.
- Each paper has a **credit budget**. Extreme settings (very large loads, long durations, fine resolution, many repeats) cost more, so anomalies live where measuring is expensive.
- Agent-facing names are neutral invented tokens (e.g. load → "sarn", mover → "kiv", cell → "station"). Words like extent, geometry, closure never appear.

## Scientist-proposed experiments (2026-12-09; user wants both theoretical and experimental development)
- Papers can be theoretical, experimental or both.
- **Tier 1, new runs on existing apparatuses:** any setup within an apparatus's limits. Automatic.
- **Tier 2, new apparatuses:** a scientist proposes an instrument in a structured spec (ring size, accessible region, load and mover limits, detector types and resolution). Since every apparatus is the same law under a different configuration, a hidden "instrument builder" turns the spec into a simulator configuration. Once built, the instrument is public, credited to the proposing paper, and usable by later generations.
- **Leak rules:** the builder returns only data, a cost, or a generic "not buildable"; proposals must be written in observable terms; detectors can only report times, cell positions and load readings (never widths or constants). Building costs credits, more for extreme scales.
- **Decided (user, 2026-12-09): ring-only for now.** New topologies (open line, joined rings, junctions) are deferred; they would be strong tests of closure, but the law must first be defined for them.

## Predictions and testing
- Every paper includes an **executable theory**: a function `predict(setup) -> expected records`.
- Agents can spend credits to test their own predictions before writing.
- The harness scores each theory on **held-out setups**, including regimes and apparatuses the paper never probed (this is what exposes patches).
- Principle recovery is judged against testable claims: round-trip invariance; speed depends on load relative to the ring total; load moves only by drag; discreteness of crossing times.

## Motifs (2026-12-09)
User's idea, from his "Motifs in Physics" notes (https://mowillia.github.io/documents/phys143a_introduction.pdf): motifs are recurrent ideas that hold at every level or paradigm of physics, unlike themes tied to particular principles. Coherence test for a simulated formalism: motifs should be extractable from it even without the exact description.

Candidate motifs of this universe, i.e. statements true under the "pretty good" law, the boost patch AND the exact principles (Claude's analysis, not yet checked by simulation):
1. **Place, not mover, sets the pace.** A mover's speed never depends on its identity or history.
2. **Time gaps are preserved.** With static load, two movers with the same heading pass every point the same time apart.
3. **Load is conserved** in total, and **nothing moves load except a passing mover.**
4. **Every cell is equivalent** (rotation symmetry of the ring); the two headings are equivalent.

Possible fourth score: motif recovery, which is paradigm-independent. Note "only load contrasts matter" (uniform load changes nothing) is true of the exact law but false under the boost patch, so it is a principle-level test, not a motif.

Gaps against the user's eight motifs, and agreed direction for fixing them (by modifying principles and interface, details open):
- Duality: make the mover picture equivalent to a "stretching ring" picture.
- Indeterminacy and new phenomena: make drag randomness produce an effect the deterministic version lacks.
- Large numbers and emergence: no new formalism. The existing drag equation with many same-heading movers should already give collective load fronts (kinematic waves, speed depending on load), to be confirmed by simulation. Expose it only by allowing many movers and long runs in apparatus 2.

## Validation results, v0.2 (2026-12-09, `universe_sim/validate.py`; numbers and figures in `universe_sim/results/`)
Constants: κ=0.03, γ=0.7, c=1, cell extent 1, η=0.05, jitter 0.2% per cell, carry extent D=5.5. Runs in ~40 s, no LLM. Changes from v0.1: long track enlarged to K=1,000,000; drag replaced by carry-and-drop.
- **V1 long track (K=1,000,000).** Empty ring: speed 1.000003 ± 0.000002. Lump of 1,000 units (load 20 in 50 cells): boost up to +39% inside; remote slowdown measured 1.46e-5 ± 0.34e-5, exact 1.40e-5. Noise of one full 2,000-cell run is 4.9e-5, so a 3-sigma detection needs **about 220 runs with the lump and 220 without**. Lump of 4,000 units: slowdown 5.6e-5, about 14 runs each. **Proposed cap for the long track: 1,000 load units per experiment.**
- **V2 loop (K=200).** Static load: round trip = 200.000 for every arrangement (spread < 1e-11); boost patch is 5.6% to 19% off. With carry-and-drop on, laps shorten by 0.008% to 0.025% (significant over 200 laps). Time-gap motif exact.
- **V3 small array (K=12).** Six clean crossing-time levels for loads 0 to 5, separated by 8.9× the jitter.
- **V4 load transport (100 same-heading movers).** The lump keeps a sharp trailing edge that advances, but the rest smears forward into a long tail and has wrapped the ring by t=2000 (90% of load in 36 cells at t=0, 97 cells at t=2000). Centroid moves ~29 cells per 1000 time units. Total load (cells + carried) conserved. This is weaker emergence than v0.1's compact travelling front.
- **V5 carry distance (new observable, K=200).** Uniform load of 1 or of 20: every hop is exactly 6 cells (only contrasts matter). With a load-20 lump in a load-1 background: 7 cells inside the lump, 5 outside. Matches floor(D/width)+1 exactly. So closure shows up as an integer change in hop length on the loop.
- **Heavier lumps don't sharpen the front** (`explore_front_vs_load.py`, 3 seeds): at a matched centroid shift of ~57 cells, a load-4 lump keeps 54% of its load in its best 40-cell window and a load-20 lump keeps 45%. The heavier lump only moves about 5× slower. The smearing comes from the carry-and-drop rule itself, not from load size. Note the 1,000-unit cap applies only to the long track; the loop has no such cap.
- Still resembling known models? Load transport is no longer a zero-range process (drop site depends on the whole ring). Claude knows of no named model matching the full system, but this is a judgment, not a literature search.

## Known weaknesses / open questions
- Still to tune: detector noise tiers, load limits and credit costs, so anomaly 2 takes real effort to see.
- The ring is one-dimensional, so movers never choose a path. A 2D version would add path bending (an extremal-time principle) at the cost of complexity.
- "Unlike anything in nature" is a judgment: the closest relatives are light in a medium with a varying refractive index, and conformal rescaling. No named system matches the closure invariant, but the user should decide if it is alien enough.
- Whether LLM agents find P3 too quickly or never is unknown until a pilot.
