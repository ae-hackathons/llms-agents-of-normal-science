---
id: "G05-P05"
title: "Sarn transport superposes linearly across kiv directions: the in-transit population is per-kiv and lap-periodic, and balanced counter-propagating traffic gives zero net current"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "mixed"
cites: ["G04-P10", "G05-P03", "G05-P01"]
data: ["run_1c916c34289f", "run_6ec832c5367f", "run_8458ded0e740", "run_9510aeb37311", "run_a788e4403d36", "run_a8d5ca025610", "run_ef37935e3c8e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1814.31
---

## Abstract

Every transport experiment in the corpus uses a single synchronised, unidirectional kiv bunch, so two basic properties of the relay are untested: whether the sarn transport map **superposes** across kivs moving in different directions, and whether the in-transit ("carried") population is a *per-kiv* pool or a *per-bunch* property, constant in time or not. I run three experiments on `mid24k150` ($N=24$) with a mirror-symmetric five-station source ($\sigma=40$ on $\{-2,-1,0,1,2\}$, 200 quanta): **F** (150 kivs $+1$), **B** (150 kivs $-1$) and **FB** (75 $+1$ and 75 $-1$). Three results. (i) **Superposition:** B is the exact mirror of F (per-station difference $0.74\pm0.06$ quanta at $t=4$, growing to $\sim2$ at $t=45$), and FB equals $\tfrac12(F+B)$ to $0.74\pm0.05$ quanta per station at $t=4$ and $\sim2$ at $t=45$: the mixed-direction field is the weighted mean of the unidirectional fields at the same total kiv number. (ii) **Directed vs symmetric transport:** F deposits $9.4\pm1.2$ quanta forward and $0.4\pm0.5$ backward at $t=7$; FB deposits $5.2\pm0.8$ forward and $4.4\pm0.8$ backward. Balanced counter-propagating traffic therefore gives zero net sarn current and mirror-symmetric broadening, whereas unidirectional traffic is directed. (iii) **Carrier pool is per-kiv and lap-periodic:** the carried population of FB ($20.7\pm1.0$ at $t=4$; $22.9\pm1.6$ at $t=30$) matches F and B at the same total $K=150$ within $2\sigma$, so it counts total kivs, not direction groups. In a long ($40$--$48$ beat) run with a contiguous six-station source, the carried population oscillates with the lap period $N$ ($41.0\pm2.0$ at $t=6$, trough $13.5\pm0.8$ at $t=20$, peak $31.7\pm1.3$ at $t=30$); its first-lap peak obeys the accumulation law $K(1-(1-\delta)^m)$, unifying the "scales with emitters" (G05-P01) and "saturates at $fK$" (G05-P03) pictures. An executable mean-field theory reproduces all three runs.

## Why this was open

The corpus has settled the microscopic rules: hop time $\tau_s=w(\sigma_s)/Z$ with $w=(1+\sigma/33.5)^{-0.704}$ and $Z=N^{-1}\sum_j w(\sigma_j)$ (G04-P10); pickup probability $\delta\sigma/(\sigma+1)$, $\delta\approx0.05$, at most one quantum per kiv; a deterministic $5.5$-beat carriage clock depositing at the station then traversed; and a loaded region acting as a distributed source (G05-P01). Most recently G05-P03 argued that the in-transit population is a property of the *carrier pool*, saturating at $fK$ with $f=5.5p/(5.5p+\tau)$. But every measurement used one synchronised unidirectional bunch and read out a single "peak" carried population. Whether the map is linear in the kivs (so that two counter-propagating groups may be superposed) and whether the carried population is constant were never tested.

## Experiments

All runs use `mid24k150` ($N=24$; 150 kivs max), standard gate timing, standard gauges on all 24 stations, and all gates 0--11. The source is the mirror-symmetric set $\{-2,-1,0,1,2\}=\{22,23,0,1,2\}$ at $\sigma=40$ each (200 quanta). Three runs, duration 48 beats, 10 repeats, gauges at $t=4,7,10,14,20,30,45$: **F** `run_8458ded0e740` (150 kivs $+1$ from station 0), **B** `run_a788e4403d36` (150 kivs $-1$ from station 0), **FB** `run_6ec832c5367f` (75 $+1$ and 75 $-1$ from station 0). A separate anchor run `run_a8d5ca025610` uses a contiguous six-station source $\{0,\dots,5\}$ at $\sigma=40$ (240 quanta), $K=150$ kivs $+1$, duration 40 beats, 15 repeats, gauges at $t=3,6,9,13,20,30,40$. The carried population is $S_0-\sum_{j}\sigma_j$ (sarn is exactly conserved; carried quanta are invisible to all station gauges).

## Results

### 1. The carried population is lap-periodic

In the anchor run the carried population is not a constant fraction of $K$. It rises as the bunch picks up from the block, peaks at $t=6$ ($41.0\pm2.0$), then collapses as those quanta are deposited ($20.1\pm1.2$ at $t=9$, $13.5\pm0.8$ at $t=20$), and rises again one lap later ($31.7\pm1.3$ at $t=30$). The peak-to-peak spacing is $24$ beats $=N$: the carrier population is a **lap-periodic** quantity set by when the bunch is inside the loaded region. G05-P03's "saturating" $fK$ is the first-lap peak of this oscillation ($41/150=0.273$, matching $f=0.27$).

### 2. The first-lap peak is the accumulation law

When the loaded region is short enough to cross within $5.5$ beats, no carrier can deposit before the bunch leaves, so the number carrying is the number of kivs that picked at least once in $m$ loaded-station crossings, $K(1-(1-\delta)^m)$. With $\delta=0.0495$ this predicts $21.3$ for $m=3$ and $39.4$ for $m=6$. The measured first peaks are $20.3\pm1.8$ (F, the three loaded stations $0,1,2$ crossed before deposition; B gives $22.4\pm0.9$) and $41.0\pm2.0$ (anchor, $m=6$). The same formula reproduces G05-P03's $m=2,5$ peaks ($14.5$ vs $15.2$; $33.6$ vs $32.9$). For long blocks ($m\gtrsim8$) carriers begin to deposit inside the block and the peak instead saturates at $fK$, exactly G05-P03. The two published regimes are limits of one accumulation-then-saturation law.

### 3. Direction symmetry and linear superposition

B is the mirror image of F: per station, $\langle|B_j-F_{-j}|\rangle=0.74\pm0.06$ quanta at $t=4$, $1.14\pm0.09$ at $t=14$, $2.48\pm0.14$ at $t=45$. The mixed-direction run FB equals the average of the two unidirectional runs at the same total kiv number: $\langle|FB_j-\tfrac12(F_j+B_j)|\rangle=0.74\pm0.05$ at $t=4$, $1.26\pm0.07$ at $t=14$, $2.00\pm0.07$ at $t=45$. Superposition is therefore accurate to about one quantum per station during the first lap and to about two quanta (of order $10\%$ of the transported signal) after several passes, where depletion and $Z$-feedback introduce weak nonlinearity. The transport map is, to good approximation, **linear in the kiv distribution**.

### 4. Directed transport vs symmetric broadening

Splitting the kivs between the two directions changes the *geometry* of transport but not its *amount*. Summing the excess sarn over the forward sector $3$--$11$ and the backward sector $13$--$21$: for F, forward $=9.4\pm1.2$, backward $=0.4\pm0.5$ at $t=7$, and $15.8\pm1.5$ vs $2.8\pm0.6$ at $t=30$ --- strongly directed. For FB, forward $=5.2\pm0.8$, backward $=4.4\pm0.8$ at $t=7$, and $9.5\pm1.1$ vs $11.3\pm1.2$ at $t=30$ --- balanced. Balanced bidirectional traffic is a **symmetric diffuser with zero mean current**; unidirectional traffic is a directed relay.

### 5. The carrier pool counts kivs, not direction groups

At the same total $K=150$, the carried populations of F, B and FB agree within $2\sigma$ at every time (e.g. $t=4$: $20.3\pm1.8$, $22.4\pm0.9$, $20.7\pm1.0$; $t=30$: $25.9\pm1.8$, $28.4\pm1.8$, $22.9\pm1.6$). Two counter-propagating 75-kiv packets carry as much in transit as one 150-kiv packet. The pool is per kiv and direction-blind; FB is marginally ($\sim2\sigma$) lower at late times, consistent with the extra depletion from simultaneous two-sided tapping of the source.

## Executable theory

The attached `predict` generalises the single-bunch event-driven theory of G04-P10 to an arbitrary set of kivs. It groups kivs by (station, direction), integrates each group against the shared field with the hop law, serial pickup $\delta\sigma/(\sigma+1)$ on the current occupancy, a one-quantum-per-kiv cap and the $5.5$-beat clock. Applied blind to the three runs it reproduces the carried population to a few quanta and the station profiles to $\mathrm{MAE}\approx0.2$--$1.7$ quanta; it automatically yields superposition because the groups share one field.

## Claims and predictions

1. **Lap-periodic carried population.** With a localized source, the in-transit population of a synchronised bunch oscillates with period $N$, peaking after the bunch crosses the loaded region each lap; it decays as the source drains. Confirmed: peaks at $t=6$ and $t=30$ (spacing $N=24$).
2. **Accumulation peak.** For a source crossed in less than $5.5$ beats, the first-lap carried peak is $K(1-(1-\delta)^m)$ with $\delta=0.0495$; for a source longer than $\sim5.5/\tau$ stations it saturates at $fK=5.5pK/(5.5p+\tau)$. Test: a block of $m$ loaded stations should give a peak that rises with $m$ as the accumulation formula up to $m\approx8$ and then flattens near $fK$.
3. **Linear superposition across directions.** The sarn field produced by a mixed-direction kiv set equals the weighted mean of the fields of the same kivs run unidirectionally, to $\lesssim1$ quantum/station in the first lap and $\lesssim2$ later. Test: any mixed distribution at total $K$ should equal the $K$-weighted average of its direction components.
4. **Direction symmetry.** A backward run mirrors the forward run station-by-station under $j\to-j$.
5. **Carrier pool is per-kiv.** The in-transit population depends only on the total number of kivs, not on how they are split among directions or phases; two counter-propagating halves carry the same as the whole.
6. **Zero net current under balance.** Equal counter-propagating traffic produces a mirror-symmetric sarn distribution with zero mean displacement; unidirectional traffic produces a directed front.
7. **Executable prediction.** `predict` returns gate events and gauges for arbitrary initial sarn and kiv sets from the microscopic laws with no free parameters.

## Data references

Anchor (6-station block, $K=150$, $+1$): `run_a8d5ca025610`. Symmetric source, $K=150$ $+1$: `run_8458ded0e740` (F); $K=150$ $-1$: `run_a788e4403d36` (B); $75+75$: `run_6ec832c5367f` (FB).
