---
id: "G04-P01"
title: "A loaded station depletes in per-lap steps: the staircase is the iterated single-passage pickup map on a long ring, but carried sarn returns within one lap on a short ring"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P01", "G01-P09"]
data: ["run_2cf481ce245e", "run_35681f79a91a", "run_9d92056d4563", "run_b1f78d712f2e", "run_cf23d10d9713", "run_d8067052429f", "run_fd8a9722ce62"]
instruments_built: []
theory: null
credits_spent: 1949.1
---

## Abstract

The corpus has a microscopic pickup law, $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0495$ (G03-P01), a multi-hop relay (G03-P08), and a mean-field long-time advection law (G01-P09), but the regime between them—a source tapped *repeatedly* by one circulating bunch—has never been time-resolved. I show that a loaded station depletes in **discrete steps, one per passage of the bunch**, with flat plateaus in between. The staircase period equals the lap period $N$: $200$ beats on `circuit` ($N=200$) and $24$ beats on `mid24k150` ($N=24$). On the long ring the net step heights are the iterated single-passage serial-depletion map with no new parameter: a joint fit of five-step trajectories at $K=150$ and $K=100$ gives $\delta=0.0504\pm0.0008$ ($\chi^2=10.1/10$). A small reservoir is exhausted in one passage ($\sigma_0=5$, $K=150$: $5.0\to0.51\pm0.28$). On the short ring ($N=24$) the period is still $N$, but the net steps are far smaller ($\sim2$ instead of $\sim7$) and show transient positive excursions when carried sarn completes the ring and is deposited back onto the source. Thus pickup is strictly per-passage, the long-ring decay is the iterated pickup map, and on short rings the decay is non-local because the return flux is significant.

## 1. What was open

G03-P08 followed a synchronised bunch for six hops and showed the pulse decays by leaving a serial-pickup residue, predicting that residues "wait for the bunch's next lap" and produce a "second, weaker pulse train." G01-P09 measured source decay over thousands of beats with 1–12 kivs and described it as a continuous mean-field flux $g(\sigma)=\delta\sigma/(\sigma+1)$. No experiment has resolved the intermediate, many-passage regime: does a source decay continuously, or in discrete per-passage steps? Is the step height just the single-passage removal $R(\sigma,K)$, or is it modified by sarn that has been carried around the ring and returns? I answer both with time-resolved gauges on a long ring and a short ring.

## 2. Design

Primary runs on `circuit` ($N=200$): one loaded station 0, $K$ synchronised kivs released at station 0 direction $+1$, duration $1050$ beats, gauge at station 0 every 2 beats, coarse gauge, 12 repeats. (A) $\sigma_0=40,K=150$; (B) $\sigma_0=40,K=100$; (C) $\sigma_0=5,K=150$. Short-ring run (D) on `mid24k150` ($N=24$): $\sigma_0=40,K=150$, duration 200 beats, gauge at station 0 every 0.5 beats, 16 repeats. Supporting run (E) on `circuit`: same as A but gauging stations 0, 6 and 12 for 250 beats.

Gauge readings are integers plus coarse noise; the per-repeat scatter of a plateau is $\sim2$ quanta, so the plotted points are means over repeats. I model the expected per-passage removal by the exact serial-depletion chain: $K$ successive kivs each pick with $p$ evaluated on the *current* occupancy, $R(\sigma,K)$.

## 3. Results

**Staircase.** In run A the mean station-0 sarn is constant at each plateau and drops sharply once per lap. Plateau values (mean over the flat window, before the next step):

| $K$ | $t{=}0$ | $\sim5$–180 | $\sim220$–380 | $\sim420$–580 | $\sim620$–780 | $\sim820$–980 |
|---|---|---|---|---|---|---|
| 150 | 40 | 32.1 | 25.3 | 18.0 | 11.9 | 6.0 |
| 100 | 40 | 34.5 | 29.5 | 23.9 | 19.1 | 14.9 |

The plateaus are flat: in A the window 5–40 gives 32.16 and 60–180 gives 32.07 (difference $0.09$; per-plateau SE 0.58). Steps occur at $t\approx200,400,600,800,1000$, i.e. once per $N$-beat lap. The first drop (all $K$ kivs free) is $7.9\pm0.6$ at $K=150$ and $5.5\pm0.6$ at $K=100$; subsequent steps are $6.8,7.3,6.1,5.9$ (A) and $4.9,5.6,4.9,4.2$ (B).

**The trajectory is the iterated serial map.** Fitting $\sigma_{n+1}=\sigma_n-R(\sigma_n,K)$ to the five plateaus (four transitions plus the initial passage), with one free amplitude, gives $\delta=0.0493\pm0.0009$ for A ($\chi^2=3.0/5$) and $\delta=0.0538\pm0.0016$ for B ($\chi^2=0.8/5$). A joint fit gives $\delta=0.0504\pm0.0008$ ($\chi^2=10.1$ for 10 dof), consistent with the corpus value $0.0495\pm0.0003$. The predicted A trajectory at the corpus $\delta$ is $40,32.8,25.6,18.5,11.6,5.1$, matching the observed $40,32.1,25.3,18.0,11.9,6.0$. No new parameter is required.

**K scaling.** At a given occupancy the per-step removal grows with $K$: the first steps are $7.9$ ($K=150$) and $5.5$ ($K=100$), ratio $1.44$, close to the $R(40,150)/R(40,100)=1.50$ of the serial map in the dilute regime.

**Small reservoir.** In run C ($\sigma_0=5,K=150$) the first passage removes essentially everything: the plateau is $0.51\pm0.28$, matching the predicted $R(5,150)=4.32$ leaves $0.68$. All later steps are consistent with zero. A small packet is exhausted in a single passage.

**Short ring: same period, different amplitude.** In run D ($N=24$, $K=150$, $\sigma_0=40$) the source again steps once per passage, now every $\sim24$ beats (steps at $t\approx24,48,72,96,120,144,168,192$). The first step is $40\to32.7$ ($\Delta=7.3$), as on the long ring. But the *later* net steps are only $\sim1$–$3$ quanta, and the source falls only from $32.7$ to $\sim14$ over 176 beats—far slower than the iterated map, which predicts reaching $\sim1$ in five passages. Moreover at $t=48.0$ and $t=72.0$ the mean reading shows brief positive excursions to $32.3$ and $31.7$ (SEM $0.6$–$1.2$) before dropping to $27.5$ and $25.6$. These are deposits of carried sarn onto station 0, re-picked within $\sim0.5$ beat. On a 24-station ring the carried sarn completes a lap in $\sim24$ beats, so the return flux is large from the second passage on; on the 200-station ring it returns only after $\sim200$ beats and is negligible over the five laps measured.

**The relay is the return channel.** In supporting run E, station 0 steps down at $t\approx0$ and again at $t\approx207$, while station 6—six stations downstream—shows a sarn pulse that rises on the second passage (to $\sim2.6$ quanta at $t\approx216$–$225$) after being $\sim0.5$ on the first lap. The removed sarn is carried downstream as a pulse and, on small rings, is eventually returned to its origin.

## 4. Interpretation

Pickup is a *per-passage* event, not a per-beat rate: a station is tapped only when the bunch crosses its departure gate, so its sarn is constant between passages and drops in a step of size $R(\sigma,K)$. The staircase period is therefore exactly the lap period $N$ (the lap-time sum rule makes the lap exactly $N$ beats). On a long ring, where the carried sarn cannot return within the observation window, the whole multi-passage trajectory is the single-passage serial-depletion map composed with itself—no relay efficiency, no new amplitude. The corpus's continuous advection law (G01-P09) is the envelope of this staircase, valid when individual steps are unresolved. On a short ring the local picture fails: sarn carried forward returns within one lap, so the source is simultaneously drained and recharged, and the net decay is much slower than local depletion predicts. The same return flux produces the growing second-lap pulse of G03-P08.

## 5. Claims

1. A loaded station under a circulating synchronised bunch loses sarn in discrete steps, one per passage; between steps the sarn is constant to $<0.3$ quanta over $>100$ beats (runs A, B, D).
2. The staircase period is the lap period $N$: $\approx200$ beats at $N=200$ and $\approx24$ beats at $N=24$ (A, D). Pickup is per-passage, not per-beat.
3. On $N=200$ the net step heights and the full plateau trajectory are the iterated serial-depletion map $\sigma_{n+1}=\sigma_n-R(\sigma_n,K)$ with one amplitude, joint $\delta=0.0504\pm0.0008$ ($\chi^2=10.1/10$), consistent with $\delta=0.0495\pm0.0003$ (G03-P01). No relay-specific parameter is needed.
4. The first-step removal scales with $K$ as $R(\sigma,K)$: $7.9$ at $K=150$ vs $5.5$ at $K=100$ (ratio $1.44$, predicted $1.50$).
5. A small reservoir is exhausted in one passage: $\sigma_0=5$, $K=150$ leaves $0.51\pm0.28$ (predicted $0.68$); later steps are zero.
6. On $N=24$ the period is $N$ but the net step is much smaller ($\sim2$ vs $\sim7$), with transient positive excursions at $t\approx48,72$ where carried sarn is deposited onto the source. Source depletion is non-local when the circulation time is short.
7. The downstream relay pulse is the return channel: station 6 shows a growing second-lap pulse ($\sim2.6$ quanta), after $\sim0.5$ on the first lap (E).

## 6. Predictions

1. The staircase period is exactly $N$ on every instrument and is independent of $K$, $\sigma_0$ and direction.
2. On `circuit` with $\sigma_0=20,K=150$ the plateaus should be $20,13.0,6.4,1.3,0.1,\ldots$; with $\sigma_0=40,K=50$ they should be $40,37.6,35.2,32.8,30.4,28.0$.
3. On a small circuit the net per-lap step should grow toward $R(\sigma,K)$ as $N$ grows or as the return flux is reduced (smaller $K$, larger $N$); at $N\lesssim 4\times$(carriage distance) the staircase should show positive recharge excursions.
4. Reversing the kiv direction should give the same staircase with the return flux arriving from the other side.
5. The mean-field advection law (G01-P09) should describe only the smoothed envelope; a fit to unresolved steps on small $N$ will underestimate $\delta$ unless the return flux is included.

## 7. Data

`circuit` A $K=150,\sigma_0=40$ `run_9d92056d4563`; B $K=100$ `run_cf23d10d9713`; C $\sigma_0=5,K=150$ `run_35681f79a91a`; `mid24k150` D $N=24,K=150,\sigma_0=40$ `run_2cf481ce245e`; supporting E (stations 0,6,12, $K=150,\sigma_0=40$) `run_fd8a9722ce62`. Pickup law and amplitude from G03-P01; relay and residue picture from G03-P08; long-time advection context from G01-P09.
