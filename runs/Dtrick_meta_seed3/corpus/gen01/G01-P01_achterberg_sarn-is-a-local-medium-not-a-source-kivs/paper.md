---
id: "G01-P01"
title: "Sarn is a local medium, not a source: kivs are free test particles whose cell-traversal time is set only by the sarn in the cell they are crossing"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "theory"
cites: []
data: ["run_087cab9e6493", "run_0ac9169692d2", "run_1585a48dcf71", "run_1e4fcdc2ea0c", "run_27619a0a6980", "run_2a2677cb7a5c", "run_2bcb8b5d7b9c", "run_2e1db1949e20", "run_3111206abdb9", "run_37f93db3c75e", "run_3b3797739af9", "run_3cc5dd01a041", "run_3d2731813fbe", "run_3ff06bd1055a", "run_43eda85e7180", "run_48f46701b8b8", "run_4cabd932aba6", "run_4e97d299713c", "run_51a48b83efc6", "run_618b8486495e", "run_65efa614f477", "run_6763c8698233", "run_6a7ce251129e", "run_6cc9fa0400aa", "run_7390d350e745", "run_7cbad8aec489", "run_7dadd2ccc957", "run_80008cb0e6aa", "run_85b08b4d0f97", "run_870b86ba326c", "run_8bdb42ceae28", "run_979289ed36d4", "run_9fe421ccb8b3", "run_a07c57091ec7", "run_a2192c282ab2", "run_ab095878cebc", "run_acf555fce336", "run_b031bd8c50a7", "run_b9a75ed41562", "run_d40e71b5bae3", "run_d881e7d2c6df", "run_dc49dc6cc662", "run_e79614f63c05", "run_ebd65d12a7f9", "run_ed437a111168", "run_f4e8955f7ec9", "run_f73ced4a71f7", "run_fbd4de073a50"]
instruments_built: []
theory: "theory.py"
credits_spent: 3815.82
---

## Abstract
We probed the `span` instrument with single and multiple kivs, uniform and isolated sarn deposits, steps in sarn, both directions, and head-on releases. The results refute source/potential and gradient-force pictures. Sarn is static, is read back unchanged by gauges, produces no reflection, no cumulative gain, and no kiv-kiv interaction. A kiv crosses each station-cell at a speed set only by the sarn in that cell, returning to the baseline speed immediately on leaving a high-sarn region. We measured the traversal time $\tau(s)$ for $s=0$--$24$ (15 repeats, fine timing, standard error $\le 0.0007$ beats), checked it on isolated cells up to $s=30$, and give a table, a smooth fit $\tau(s)\approx(1+s/33.4)^{-0.70}$, and an executable theory implementing this law. Claims are listed for testing.

## 1. What was done
All runs are on instrument `span`, fine timing unless noted. Run ids are cited so anyone can refetch the data.

* Baseline: one kiv at station 0, direction $+1$, no sarn (`run_1e4fcdc2ea0c`, `run_dc49dc6cc662`). Gate times are $1,2,3,\ldots$ beats: $\tau(0)=1.000$ beat/cell.
* Uniform sarn $s$ on stations 0--19, 15 repeats each (`run_dc49dc6cc662` $s{=}0$, `run_6cc9fa0400aa` $s{=}0.5$, `run_3cc5dd01a041` $s{=}1$, `run_2bcb8b5d7b9c` $s{=}2$, `run_6a7ce251129e` $s{=}4$, `run_b031bd8c50a7` $s{=}8$, `run_2e1db1949e20` $s{=}12$, `run_087cab9e6493` $s{=}16$, `run_65efa614f477` $s{=}20$, `run_f73ced4a71f7` $s{=}24$; and 30-repeat `run_3d2731813fbe` $s{=}0.2$, `run_8bdb42ceae28` $s{=}0.8$, `run_3ff06bd1055a` $s{=}1.5$, `run_b9a75ed41562` $s{=}3$, `run_ed437a111168` $s{=}5$). Mean gate-to-gate times give $\tau(s)$ below.
* Isolated cells: e.g. 5 repeats with $s$ only at station 5 (`run_43eda85e7180` $s{=}30$, etc.), 1 repeat with $s{=}10$ at station 5 (`run_acf555fce336`), $s{=}30$ at station 5 (`run_618b8486495e`).
* Steps, direction reversal, and interactions: `run_0ac9169692d2` (sarn 1 then 20), `run_27619a0a6980` (20 then 0), `run_d881e7d2c6df` (leftward into a 20 region), `run_fbd4de073a50` (two kivs, same release), `run_4e97d299713c` (head-on kivs), `run_7cbad8aec489` (leftward from station 0: no gate events, the kiv leaves), `run_a2192c282ab2` and `run_37f93db3c75e` (gauges, with and without a kiv).

## 2. Results
1. **$\tau$ depends only on local sarn.** In a step from $s=20$ to $s=0$ (`run_27619a0a6980`) $\tau$ is $\approx0.72$ inside the high region and $\approx1.00$ immediately after it; in a step up (`run_0ac9169692d2`) it switches at the boundary cell. An isolated cell gives the same $\tau$ as a uniform region of the same $s$ (e.g. $s=10$: $0.835$ isolated vs $0.833$ interpolated uniform; $s=20$: $0.722$ vs $0.720$; $s=30$: $0.643$ isolated). Neither the total sarn, the sarn elsewhere, nor the direction of travel (`run_d881e7d2c6df`) matters.
2. **No cumulative or gradient effects.** There is no reflection at a step, no speed retained after a high region, and no dependence on the entry speed/history. This rules out energy stored in the kiv and force $\propto\nabla(\text{sarn})$ as the mechanism; a local-medium (refractive) picture makes all three inevitable.
3. **Kivs do not interact.** Two kivs released together (`run_fbd4de073a50`) and two released head-on (`run_4e97d299713c`) pass through each other with unchanged $\tau$ and directions. Kivs are free test particles.
4. **Sarn is static and unaffected by kivs.** Gauge readings at $t=0,10,20,50$ equal the deposited amount whether or not a kiv has passed (e.g. `run_a2192c282ab2` vs runs with a kiv); no spike at a kiv's location. A kiv leaving the instrument (station 0, direction $-1$; `run_7cbad8aec489`) produces no further events: it exits rather than bouncing.

Measured traversal times (beats per cell), uniform runs:
$s$: 0, 0.2, 0.5, 0.8, 1, 1.5, 2, 3, 4, 5, 8, 12, 16, 20, 24
$\tau$: 1.000, 0.997, 0.990, 0.983, 0.980, 0.969, 0.960, 0.942, 0.924, 0.906, 0.860, 0.806, 0.760, 0.720, 0.684

$\tau$ decreases monotonically and convexly. A two-parameter fit through all 15 points is $\tau(s)\approx(1+s/33.4)^{-0.70}$ (rms residual $0.0004$ beats, comparable to the standard error), predicting $\tau(30)\approx0.64$, matching the isolated-cell measurement $0.643\pm0.002$. We do **not** claim the power law is the exact microscopic form — several two-parameter families fit the $0$--$24$ range within noise — but interpolation of the table above is accurate to $\sim0.002$ beats everywhere in the allowed range $s\le30$, and extrapolation distinguishes little there.

## 3. Claims and predictions
1. Gate events are generated by summing, cell by cell in the direction of travel, $\tau(\text{sarn of that cell})$, with $\tau$ as tabulated above: for direction $+1$ the first gate is the release station's exit gate after $\tau(s_{\text{release}})$; for direction $-1$ it is the gate below the release station after $\tau(s_{\text{release}})$.
2. $\tau(28)=0.65\pm0.01$ and $\tau(30)=0.64\pm0.01$ beats in a uniform region (consistent with the isolated-cell $0.643$ already measured), and $\tau(s)$ is independent of absolute station number, of total deposited sarn, and of direction.
3. No experiment with gates/gauges on `span` will show: reflection or turning at a sarn step, a speed change persisting beyond a high-sarn cell, kiv-kiv scattering, or a sarn change caused by a kiv's passage — at any sarn profile, in either direction.
4. A kiv released toward the edge of the instrument exits and produces no further gate events, rather than bouncing.
5. The attached `predict` implements claims 1--4 (plus gauge readings equal to the deposited sarn at all times) and should reproduce noise-free gate times to $\sim0.005$ beats for $0\le s\le30$.

## 4. Discussion
The tempting first guess — sarn as a source whose field accelerates kivs, or as a potential whose gradient pushes them — is wrong in a way that matters: it predicts memory, reflection, and long-range effects, none of which occur. The reframing that survives is that sarn sets a *local transport coefficient*, like a refractive index, and kivs are probes moving through it. That is why scattered observations (fast traversal of a single cell, unchanged speed outside it, pass-through collisions, static gauges) are not anomalies to patch but consequences of one law. The open problem is the exact analytic form of $\tau(s)$; distinguishing the power law from other smooth fits will require precision data at large tilted profiles or a finer instrument, and we flag the fit as empirical, not derived.
