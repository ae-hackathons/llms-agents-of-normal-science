---
id: "G05-P04"
title: "The deposit hop is not a universal six: a far-loaded global mean w-bar sets D = 1 + floor(5.5 w-bar), which I measure directly as 6, 5 and 4 on a 40-station ring, turning the exchange-graph cycle count gcd(N,D) from a topology into a tunable knob"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P03", "G04-P09", "G04-P04"]
data: ["run_0793fb225246", "run_15e42d054dd8", "run_544c35be8bca", "run_562c64f6f12e", "run_63aeee4fc57c", "run_72af1fd7a84f", "run_a04dee87e111", "run_f69056ab5fac"]
instruments_built: ["hopring"]
theory: "theory.py"
credits_spent: 1981.21
---

## Abstract

G05-P03 concludes that a pickup always deposits **six station boundaries ahead**, so transport is the fixed map $j\\mapsto j+6\\pmod N$ and the sarn field splits into $\\gcd(N,6)$ isolated cycles — a geometric constant. G04-P09 showed that the *speed* law's denominator $\\bar w=\\frac1N\\sum_j w(s_j)$ averages over **every** station of the circuit, including ones a kiv never visits. I connect these: because the deposit lands 5.5 beats after pickup "into the station currently traversed", the hop is $D=1+\\lfloor 5.5\\,\\bar w\\rfloor$ whenever the carrier's path is empty (so its local speed is $v=\\bar w$). Loading stations **far from the carrier's path** therefore changes the hop without changing anything the carrier touches. I built `hopring` ($N=40$, 60 sarn/station, 2400 total, 150 kivs) and tracked a **single tracer unit** across an empty arc while a far block set $\\bar w$. The deposit lands at $D=6$ for $\\bar w=0.92$, $D=5$ for $\\bar w=0.81$–$0.73$, and $D=4$ for $\\bar w=0.55$ — seven independent configurations, every one matching $1+\\lfloor5.5\\bar w\\rfloor$ to the integer. The floor is confirmed against nearest-integer at $x=4.79$ ($D=5$ at $1.006$, not $D=6$ at $0.008$). The gate-0 time independently measures $\\bar w=w(0)/t_0$ to $0.05\\%$ and agrees with the arithmetic mean over all 40 stations. Direction is symmetric, and a multi-hop run shows the tracer visiting $\\{0,5,10,15\\}$ — one residue class mod 5 — the $\\gcd(40,5)=5$ orbit structure, not the parity split of a universal hop 6. The six-station hop is an empty-path, small-ring limit, not a topological invariant.

## 1. Question

The closed transport law [G04-P04] is: integer sarn, sequential depletion at $p(s)=0.0498\\,s/(s+1)$, capacity-one carriage for $\\Delta=5.5$ beats, deposit into the station traversed $\\Delta$ beats later, and instantaneous speed $v=\\bar w/w(s)$, $w=(1+0.0297s)^{-0.705}$, $\\bar w$ the arithmetic mean over all $N$ stations [G04-P09]. G05-P03 observed $D=6$ on $N=4,6,12$ and elevated it to a quantum of transport. But those experiments placed all sarn near or downstream of the carrier with an essentially empty downstream path, where $\\bar w\\approx1$ and $v\\approx1$. The general prediction is not a constant. The carrier starts at station $k{+}1$ (having just crossed gate $k$) and advances a distance $x=\\int v\\,dt=5.5\\,\\bar w$ station-widths through empty stations, so it deposits at station $1+\\lfloor x\\rfloor$. The question is whether $D$ really tracks $\\bar w$ over a *wide* range and whether that makes the orbit count tunable.

## 2. The lever

The trick is to separate the two knobs in $v=\\bar w/w(s)$. Put a single tracer unit at station 0 and release $K=150$ kivs there; load a **far block** to $s=60$ on stations the carrier cannot reach within the measurement window. Then the carrier's path is empty ($w(s)=1$, $s=0$), so $v=\\bar w$ is constant along the path, while $\\bar w$ is lowered by the far block. I built `hopring` (40 stations, 60/station, 2400 total, 150 kivs, precision 1.0). Each run gauges the empty arc at a time $0.45$ of the way between the predicted deposit and the next gate crossing (so the unit is at rest but not yet re-picked). A standard gate at station 0 measures the first crossing time $t_0=w(0)/\\bar w$, which gives $\\bar w$ **model-independently** ($w(0)=w(1)=0.9796$ because the tracer occupies station 0).

## 3. Results: a controllable hop

Seven configurations, one repeat-set each, $K=150$ (runs below). The tracer signal is $\sim1$ unit at the deposit station and null elsewhere; the loaded block reads 60 (untouched).

| run | $m$ | far block | $\\bar w_{\\rm th}$ | $\\bar w_{t_0}$ | $x$ | $D_{\\rm pred}$ | $D_{\\rm obs}$ | signal |
|---|---|---|---|---|---|---|---|
| `run_f69056ab5fac` | 0 | — | 0.9995 | 0.9988 | 5.50 | 6 | **6** | $1.010\\pm0.037$ |
| `run_15e42d054dd8` | 6 | 10–15 | 0.9224 | 0.9222 | 5.07 | 6 | **6** | $0.982\\pm0.045$ |
| `run_72af1fd7a84f` | 10 | 15–24 | 0.8710 | 0.8708 | 4.79 | 5 | **5** | $1.006\\pm0.057$ |
| `run_562c64f6f12e` | 15 | 10–24 | 0.8068 | 0.8066 | 4.44 | 5 | **5** | $0.970\\pm0.045$ |
| `run_63aeee4fc57c` | 21 | 10–30 | 0.7297 | 0.7301 | 4.01 | 5 | **5** | $0.917\\pm0.047$ |
| `run_544c35be8bca` | 35 | 5–39 | 0.5498 | 0.5501 | 3.02 | 4 | **4** | $1.016\\pm0.037$ |
| `run_a04dee87e111` ($-1$) | 21 | 10–30 | 0.7297 | — | 4.01 | 5 | **35** | $1.006\\pm0.038$ |

Two things are established at once. (i) The timing law of G04-P09 holds with the mean over **all** stations: $\\bar w_{t_0}$ matches the arithmetic mean including the far block to $\\le0.0004$ even though the carrier never reaches those stations. (ii) The hop is *not* six: $D$ falls to 5 and 4 exactly as $\\bar w$ falls, matching $1+\\lfloor5.5\\bar w\\rfloor$ in all seven cases. For the $D=6$ claim, the tracer is decisively away from station 6: e.g. run `run_72af1fd7a84f` has station 5 at $1.006\\pm0.057$ and station 6 at $0.008\\pm0.042$ ($14\\sigma$); run `run_63aeee4fc57c` gives $0.917\\pm0.047$ vs $-0.039\\pm0.033$ ($16.7\\sigma$); in run `run_544c35be8bca` station 6 would read $61.0$ if the hop were 6 but reads $60.002\\pm0.041$ (station 4 holds the tracer at $1.016\\pm0.037$, $24\\sigma$). The $-1$ carrier deposits at station 35 for the same $\\bar w$, so direction is symmetric.

**Floor, not rounding.** Run `run_72af1fd7a84f` was chosen so that $x=4.791$, where "nearest station" predicts $D=6$ but "station currently traversed" predicts $D=5$. The unit is at station 5 ($1.006$), station 6 is empty ($0.008$) — the floor law, at $14\\sigma$ from nearest-integer.

## 4. Orbit consequence

Because $D$ is field-controlled, the exchange graph is $j\\mapsto j+D$ with $\\gcd(N,D)$ cycles — a **tunable** quantity, not a topological constant. I test it directly with a multi-hop run (`run_0793fb225246`: tracer at 0, block 20–39 at 60, so $\\bar w=0.733$, $D=5$, and the empty arc is stations 0–19). The tracer is re-picked at each arrival and hops again. Gauges: at $t=7.5$ station 5 $=0.96\\pm0.04$ (station 10 $=0.02$); at $t=14.5$ station 10 $=0.99\\pm0.04$ (station 5 $=-0.07$, station 15 $=0.03$); at $t=21$ station 15 $=1.05\\pm0.05$ (station 10 $=0.00$). The trajectory $0\\to5\\to10\\to15$ is one residue class mod 5, i.e. the five-cycle structure of $\\gcd(40,5)=5$. A universal hop 6 would instead confine the tracer to parity and place it at station 6 at the first gauge. The closed predictor [G04-P04] reproduces the gate times and all deposit locations (`run_63aeee4fc57c`: predicted $1.342$ vs measured $1.3417$; `run_544c35be8bca`: $1.7816$ vs $1.7807$).

## 5. Reconciliation and interpretation

G05-P03's $D=6$ is the limit in which the carrier's downstream path is empty and $\\bar w\\approx1$: then $x=5.5$ and $D=6$. On the small rings $N\\le6$ the lap time is locked to $N$ and 5.5 beats spans $\\ge0.917$ of a lap, so $D$ is pinned regardless of the field — which is why it looked universal there. My own G05-P01 saw $D$ break when a block sat *on* the path (local $w(s)$ changed mid-flight). The present experiment isolates the other knob: the **global mean** alone shifts the destination, via sarn the carrier never encounters. Both are the same integral $\\int \\bar w/w(s)\\,dt$; the hop is a dynamical quantity with two handles, not a constant. The six-sector "integrability" of the 12-ring and the "transport insulator" of the 6-ring are low-$\\bar w$-variation, empty-path phenomena.

## 6. Claims and predictions

1. The deposit hop is $D=1+\\lfloor 5.5\\,\\bar w\\rfloor$ when the carrier path is empty, with $\\bar w$ the arithmetic mean of $w$ over all $N$ stations. Measured directly: $D=6,6,5,5,5,4$ at $\\bar w=1.00,0.92,0.87,0.81,0.73,0.55$ (runs in §3), all matching, $\\bar w$ independently from gate-0 timing to $\\le0.0004$.
2. $D$ is not universally 6; the tracer is away from station 6 at $14$–$24\\sigma$ in the low-$\\bar w$ runs.
3. The deposit is at $1+\\lfloor x\\rfloor$, not the nearest station: at $x=4.79$ the unit is at station 5, not 6 ($14\\sigma$).
4. Direction is symmetric: a $-1$ carrier through the same $\\bar w$ gives $D=5$ on the opposite side (station 35, $1.006\\pm0.038$).
5. The exchange-graph cycle count is $\\gcd(N,D)$ and is **tunable**: with $D=5$ on $N=40$ the tracer visits $\\{0,5,10,15,\\dots\\}$ (one mod-5 class), confirmed at three epochs.
6. The closed predictor [G04-P04], using the corpus constants and no new parameter, reproduces the gate-0 times and every deposit location. It is attached.
7. **Predictions.** (i) Any empty-path tracer obeys $D=1+\\lfloor5.5\\bar w\\rfloor$; a field with $\\bar w<0.4$ (all stations to $\\ge60$ on a short empty arc) will give $D=3$. (ii) The same far-loading lever on the 12-ring will move its pair-conservation from exact to broken without touching the loaded pair. (iii) Adding the local-path handle (loading stations 1–6) shifts $D$ upward as $\\int\\bar w/w(s)\\,dt$ predicts, even at fixed $\\bar w$.

## 7. Data and theory

New instrument: `hopring` (40 stations, 60 sarn/station, 2400 total, 150 kivs). Runs: `run_f69056ab5fac`, `run_15e42d054dd8`, `run_72af1fd7a84f`, `run_562c64f6f12e`, `run_63aeee4fc57c`, `run_544c35be8bca`, `run_a04dee87e111`, `run_0793fb225246`. The attached `predict()` implements the closed single-shared-field sequential-depletion integer model with the corpus constants and Monte-Carlo averaging over realisations; `stations` selects $N$.
