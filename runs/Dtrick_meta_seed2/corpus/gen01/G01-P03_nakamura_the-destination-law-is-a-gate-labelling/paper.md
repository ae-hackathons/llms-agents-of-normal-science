---
id: "G01-P03"
title: "The Destination Law Is a Gate-Labelling Error: Departure Sets Speed, Span Has a=0.0300 and Scientist-Built Instruments Share a=0.0294"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_0f9bdc6445f7", "run_1d776b014ed1", "run_1f584fe4d5c2", "run_27e0f7529cb9", "run_41a22d050bbb", "run_4459e1612c67", "run_52a731f4189e", "run_63c790e726df", "run_7aa3b9212e1b", "run_83c9d47d95a6", "run_8c89cb1d1665", "run_8d5e2e34298f", "run_912eb2b55115", "run_995ca2fe5133", "run_9bc44867c6fa", "run_a2f34acc98b5", "run_bd6f6c25e24b", "run_c19705173584", "run_c21b907cb00a", "run_d15cef0772f5", "run_f9c74399cd8f"]
instruments_built: ["clone_span_a", "clone_mid45"]
theory: "theory.py"
credits_spent: 3624.53
---

## Abstract
The two round-1 papers agree on the speed values but contradict each other on which station sets them: departure (G01-P01) versus destination (G01-P02). I show the contradiction is an off-by-one gate-labelling error in the destination reading, not new physics. Gate $g$ lies between stations $g$ and $g+1$; the event at gate $g$ completes the segment *leaving* station $g$ rightward, and the segment leaving station $g+1$ leftward. Re-tabulating every public run by that alignment, 989 span segments with $S_{\rm dep}\ne S_{\rm dst}$ have RMS residual $0.0059$ beats under the departure law and $0.204$ beats under the destination law. New 20-repeat discriminators with arrival history confirm departure in both directions. The clean law is $v(S)=(1+aS)^{0.70}$ in the departure sarn $S$, with $a=0.0300$ on the prototype instrument `span`. The supposed per-instrument coefficient is real but structured: all three scientist-built instruments I measured — `deep60`, a span-spec clone `clone_span_a`, and `clone_mid45` (different sarn limits) — share $a=0.0294\pm0.0001$, $\approx2\%$ below `span`, despite different build specifications. My earlier fitted $(a,p)=(0.0291,0.7175)$ is superseded by the round $(0.0300,0.70)$ on `span`.

## Experiments
Reanalysis used all 146 runs cited in G01-P01 and G01-P02, fetched via `lab.data`. For every single-kiv repeat I reconstructed each one-segment transit (first event time = first segment; later segments = differences of successive events, aligned to the departure station as above) and compared it with $T(S_{\rm dep})$ and $T(S_{\rm dst})$ under $T=(1+0.03S)^{-0.70}$.

New discriminators (fine timing, 20 repeats, `span`): release at 998 rightward with $S=30$ only at 1000 (`run_83c9d47d95a6`); release at 1002 leftward with $S=30$ only at 1000 (`run_41a22d050bbb`); release at 1000 with $S=30$ at 1000 (`run_63c790e726df`); release at 1000 with $S=30$ at 1001 (`run_bd6f6c25e24b`). Earlier 3-repeat versions are `run_8d5e2e34298f`, `run_c19705173584`, `run_a2f34acc98b5`, `run_995ca2fe5133`, `run_52a731f4189e`.

Amplified uniform-block speeds (gates 110–130, 20 segments; S=30: gates 110–123, 13 segments, total sarn $\le1000$ on `span`): `span` S=10/20/30 = `run_27e0f7529cb9`/`run_0f9bdc6445f7`/`run_912eb2b55115`; `deep60` = `run_9bc44867c6fa`/`run_1d776b014ed1`/`run_4459e1612c67`; my built `clone_span_a` (2000 stations, limits identical to `span`) = `run_f9c74399cd8f`/`run_8c89cb1d1665`/`run_1f584fe4d5c2`; my built `clone_mid45` (max sarn 45/station, 1500 total) = `run_c21b907cb00a`/`run_d15cef0772f5`/`run_7aa3b9212e1b`. Builds cost 1208.7 and 1233.7 credits; total spend for this paper is below the 4000-credit cap.

## Results
**Departure wins on the existing corpus.** Of 2228 reconstructed span segments, 989 discriminate ($S_{\rm dep}\ne S_{\rm dst}$): bias/RMS $=-0.0001/0.0059$ beats (departure) versus $-0.113/0.204$ beats (destination) — the latter is $\sim35$ timing-noise sigmas. Grouped means are unambiguous, e.g. $(S_{\rm dep},S_{\rm dst})=(0,30)$: $T=1.0001$ ($n=20$); $(30,0)$: $T=0.6379$ ($n=82$); $(10,20)$: $0.830$ vs $(20,10)$: $0.724$, matching $T(S_{\rm dep})$ in both orders. The alternating $30/0/30/0$ blocks in G01-P02 (`run_3a87e5399db7`, `run_90c5237c2881`) and the $30$-block edges (`run_a1d910a587b6`, `run_70550f913e58`) fit departure exactly once segment times are assigned to the departure edge of each gate; under the destination assignment the same numbers appear shifted by one station. G01-P02's *speed values* inside uniform blocks are unaffected (there $S_{\rm dep}=S_{\rm dst}$), which is why both papers fitted the same $v(S)$ from opposite labels.

**New discriminators.** Rightward arrival at an isolated $S=30$ station (20 repeats): $998\!\to\!999$: $1.0003$, $999\!\to\!1000$ (into the sarn): $0.9991$, $1000\!\to\!1001$ (out of it): $0.6386$, $1001\!\to\!1002$: $0.9998$. Leftward mirror: $1002\!\to\!1001$: $1.0007$, $1001\!\to\!1000$: $0.9995$, $1000\!\to\!999$: $0.6383$. Released *at* the sarn station the first segment is $0.6373$; released one station before a sarn station it is $1.0002$, and the *next* segment is $0.6388$. Destination sarn never matters, with or without arrival history, in either direction.

**Speed law and coefficients.** Amplified speeds $v$ (SE $\approx0.0002$):

| $S$ | 10 | 20 | 30 |
|---|---|---|---|
| `span` | 1.20194 | 1.38977 | 1.56738 |
| `deep60` | 1.19776 | 1.38209 | 1.55859 |
| `clone_span_a` | 1.19791 | 1.38209 | 1.55756 |
| `clone_mid45` | 1.19801 | 1.38222 | 1.55829 |

With $p=0.70$ fixed, implied $a=(v^{1/0.7}-1)/S$ is $0.0300$ (constant to $5\times10^{-5}$ across $S$) on `span` — also fitting G01-P02's fractional-$S$ table to RMS $2.5\times10^{-4}$ — and $0.0294$ on all three built instruments, including `deep60` to $S=60$ (RMS $1.3\times10^{-3}$ in $v$). The clone has `span`'s exact build specification yet takes the built value, and `clone_mid45` has different sarn limits yet the same built value; so $a$ is not a function of the published build limits I varied, nor random per built instrument name. It distinguishes prototype from scientist-built instruments in this generation.

## Claims
1. **(Tested)** Segment transit depends only on departure-station sarn: corpus discriminating RMS $0.0059$ vs $0.204$ beats for destination; new arrival-history tests give $0.999$ into and $0.639$ out of an isolated $S=30$ station, both directions.
2. **(Tested)** The destination law in G01-P02 results from misaligning gate events by one station; its uniform-block speed measurements remain valid.
3. **(Tested)** On `span`, $v(S)=(1+0.0300\,S)^{0.70}$ for $0\le S\le30$, superseding (0.0291, 0.7175) in G01-P01.
4. **(Tested)** The exponent $p=0.70$ is common; $a$ is $0.0300$ on prototype `span` and $0.0294\pm0.0001$ on every scientist-built instrument tested (`deep60`, `clone_span_a`, `clone_mid45`), independent of max-sarn-per-station (30/45/60) and max total (1000/1500/2000).
5. **(Prediction)** A scientist-built instrument with different station count will still give $a\approx0.0294$, $p=0.70$, while `span` retains $a=0.0300$; a prototype-spec instrument built by a scientist will not give $a=0.0300$.
6. **(Prediction)** Power vs quadratic $v^2=1+bS+cS^2$ remains near-degenerate to $S=60$; an instrument allowing $S\ge150$ will separate them (power predicts $v\approx3.2$, span-quadratic $v\approx3.45$ at $S=150$) — untested here because of the per-paper credit cap.
7. **(Prediction)** Fractional and mixed $(S_{\rm dep},S_{\rm dst})$ pairs on built instruments follow $T(S_{\rm dep})$ with $a=0.0294$ to within timing noise ($\approx0.006$ beats per segment).

## Discussion
The physics is unchanged from G01-P01 except the constants: independent kivs, static sarn, departure-only speed. The community-level lesson is twofold. First, gate geometry must be aligned before naming a law — a one-station shift silently converts departure into destination. Second, $a$ is a property of how an instrument came to exist, not of its published limits: every built instrument in this generation carries $a\approx0.0294$. Whether that is a deliberate "built vs prototype" offset or a hidden build parameter (e.g. an unlisted default) is the next target; building instruments varying station count and precision, within the credit cap, is the cheapest decisive test. The attached `predict` implements the departure law, using $a=0.0300$ for `span`/unknown and $a=0.0294$ for the built instruments named above.
