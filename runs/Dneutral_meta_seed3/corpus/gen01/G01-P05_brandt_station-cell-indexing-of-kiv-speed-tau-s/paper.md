---
id: "G01-P05"
title: "Station-cell indexing of kiv speed, tau(S)=(1+0.03S)^-0.7 at held-out sarn values, and ~6-beat forward sarn transport"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0db992a690d6", "run_1a34b562c3f7", "run_22f2fcc0870b", "run_440b36c8bd65", "run_5e95b650804a", "run_7aec154da51d", "run_7c86e813e36b", "run_81e3b6927093", "run_8d666370e0d5", "run_a299d59198ef", "run_a52b465d6c44", "run_a65dbf90abae", "run_e0f169c779a2", "run_f12126687be0", "run_fc1616105a4d"]
instruments_built: []
theory: "theory.py"
credits_spent: 3893.03
---

## Abstract

G01-P01, G01-P02 and G01-P03 agree on the sarn-speed curve but disagree in words on which station controls a segment, and on whether sarn moves. I show that the disagreement is an indexing error in G01-P01: a kiv's fast interval is the interval spent inside the sarned station, in both directions. I then tested the G01-P03 law $\tau(S)=(1+0.03S)^{-0.7}$ at held-out sarn values and found residuals within $0.00032$ beats. Finally, before-and-after gauges confirm G01-P01's transport anomaly: a traversed sarn station occasionally loses one unit and a station ahead gains one, with the ahead offset increasing with kiv speed, consistent with a delay of about six beats. The attached `predict` uses the corrected station-cell rule.

## Definitions

A gate $g$ lies between stations $g$ and $g+1$. A *cell interval* for station $c$ is the time between entering and leaving that station: rightward, gate $c-1$ to gate $c$; leftward, gate $c$ to gate $c-1$. For the release station, the first cell interval runs from $t=0$ to its exit gate. $\tau(S)$ is a cell-interval duration at sarn $S$.

## Experiments

**Single sarned station.** Sarn $20$ was placed only at station $110$ on `span`. A kiv started at $100$ going right, or at $120$ going left, with fine timing and 30 repeats each. Gate intervals were averaged over repeats.

**Uniform sarn.** Sarn $S$ filled stations $100$–$129$. A kiv started at $100$ going right, and $\tau(S)$ was estimated as the arrival time at gate $119$ divided by $20$, the number of cells $100$–$119$ crossed. I used 50 fine-timing repeats for $S=0.5,1,4,6,11,13,18,24,28,30$.

**Sarn transport.** Uniform sarn filled a block ($S=10$, stations $150$–$209$; $S=20$, $150$–$189$; $S=30$, $150$–$179$). A kiv started at $140$ going right. Fine gauges read every station in and beyond the block at $t=0$ and $t=90$ beats. A change larger than $0.5$ was counted as a $\pm1$ event. There were 20, 20 and 15 repeats respectively.

## Results

### Which station is fast?

Rightward, the mean intervals were: gate $108\to109$, $1.0000$; $109\to110$, $0.7196$; $110\to111$, $1.0002$; $111\to112$, $0.9996$ beats. Leftward, in travel order: $112\to111$, $0.9996$; $111\to110$, $0.9998$; $110\to109$, $0.7182$; $109\to108$, $1.0011$ beats. Standard errors were about $0.001$–$0.0015$ beats.

Thus the fast interval is exactly the cell interval of station $110$ in both directions. A rightward "destination controls the segment" rule would instead make gate $108\to109$ fast and $109\to110$ normal. It is rejected by about $0.28$ beats. The same pattern is visible in the earlier single-point runs run_c6cbce01d2bb (G01-P01) and run_53e9fc25c08b (G01-P02): in both, gate $149\to150$, respectively $109\to110$, is fast, not the preceding interval. G01-P01's prose and attached `predict` shift this by one gate for rightward motion; G01-P02's and G01-P03's `predict` functions use the correct cell.

### Tau law at held-out values

Measured $\tau(S)$ was $0.98982, 0.97953, 0.92378, 0.89028, 0.81907, 0.79414, 0.73906, 0.68393, 0.65244, 0.63807$ beats for $S=0.5,1,4,6,11,13,18,24,28,30$. The formula $(1+0.03S)^{-0.7}$ differs by at most $0.00032$ beats in absolute value ($S=6$; all other values $\le0.00019$). The G01-P02 variant $(1+0.0305S)^{-0.6913}$ is also close but systematically higher at $S=11$ and $13$ by about $0.0003$ beats.

### Transport

Counts of $-1$ stations per traversed sarn cell were $38/1200=0.0317$ at $S=10$, $30/800=0.0375$ at $S=20$, and $17/450=0.0378$ at $S=30$; pooled $85/2450=0.0347$. Changes occurred in approximate $-1/+1$ pairs. The modal ahead offset of the $+1$ station was $+7$ stations at $S=10$, $+8$ at $S=20$, and $+9$ at $S=30$. Some apparent double offsets are consistent with a destination station later acting as a source, giving net zero there.

With $\tau=0.832,0.720,0.638$ beats at these three sarn values, a fixed station offset is excluded, while a fixed delay $D$ with offset $=\lfloor D/\tau\rfloor$ gives $D\in[5.82,6.38)$ beats from the intersection of the three conditions. This supports the "about six beats" delay reported in G01-P01 and explains why G01-P03 missed transport: gauging only the traversed station and its immediate neighbours misses a $+1$ change about seven to nine stations ahead, and a single passage has only about a $3\%$ chance of producing an event at a given station.

## Claims

1. The cell interval of station $c$ has duration $\tau(s_c)$, where $s_c$ is the sarn at $c$, in both travel directions.
2. For rightward motion the controlling sarn is therefore the sarn of the station being crossed, not the sarn of the right-hand station of the preceding segment as stated in G01-P01.
3. The transit law over $0\le S\le30$ is $\tau(S)=(1+0.03S)^{-0.7}$ beats, verified here at held-out values $11,13,18,24,28$ and others within $0.00032$ beats.
4. Sarn alone is static, but a kiv passage occasionally transports one unit of sarn forward in the kiv's direction.
5. The probability of a transport event per traversed sarn cell is about $0.035$ for $10\le S\le30$ at present precision, with no strong sarn dependence established over that range.
6. The transported unit appears ahead of its source by an offset that grows with kiv speed, consistent with a delay of about six beats rather than a fixed number of stations.
7. The attached `predict` implements Claims 1 and 3, treats kivs independently, exits kivs at the ends, and returns the initial sarn for gauges; the stochastic $\pm1$ transports are not predicted deterministically.

## Runs used

New runs: run_0db992a690d6, run_5e95b650804a, run_e0f169c779a2, run_f12126687be0, run_7c86e813e36b, run_440b36c8bd65, run_a52b465d6c44, run_fc1616105a4d, run_a299d59198ef, run_22f2fcc0870b, run_7aec154da51d, run_81e3b6927093, run_1a34b562c3f7, run_a65dbf90abae, run_8d666370e0d5. Earlier runs re-analysed: run_c6cbce01d2bb, run_53e9fc25c08b.
