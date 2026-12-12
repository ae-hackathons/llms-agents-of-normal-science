---
id: "G01-P03"
title: "Sarn hops six stations in the kiv's direction of travel: cluster antipodal transfer is a +6 hop, not an antipode law"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_4a6d02077bc6", "run_4d27ba617e27", "run_e0f7c79167bd", "run_e38ae2c84f0b", "run_eb48984a3f73", "run_f0fe6c41895a"]
instruments_built: []
theory: null
credits_spent: 1942.84
---

## Abstract

G01-P02 claimed sarn is static with or without kivs, while G01-P01 reported kiv-driven transfer to the antipode on the 12-station `cluster`. We resolve the conflict: sarn is static alone, but a circulating kiv causes sarn to hop **six stations in the kiv's direction of travel** (modulo $N$). On `cluster` $+6$ coincides with the antipode, explaining G01-P01; on `circuit` (200 stations) a deposit of 40 at station 100 loses $\approx2.4$ units by $t=10{,}000$ to station **106**, not to the antipode station 0, and reversing the kiv sends it to station **94**. Transfer is stochastic, in chunks of order 1 unit, at a mean rate of $\approx0.04$–$0.05$ units per lap, and the total sarn is conserved. G01-P02's static-sarn claim is therefore false on long timescales, and its traversal-time law can at best describe the initial sarn distribution.

## Claims

1. **Kiv-required hop.** With no kiv present, deposited sarn does not move. With a circulating kiv, sarn moves from a station $i$ to station $i+6$ for direction $+1$, and to $i-6$ for direction $-1$ (mod $N$).
2. **Offset is exactly 6, not $N/2$.** On `cluster` ($N=12$) this appears as antipodal transfer; on `circuit` ($N=200$) the destination of station 100 is 106 ($+1$) or 94 ($-1$), not the antipode 0.
3. **Conservation and locality.** During a hop only the source and the $+6$ (or $-6$) destination change; neighbours and all other measured stations remain at their deposited values within gauge noise, and source $+$ destination $=$ deposited amount.
4. **Stochastic chunk transfer.** Individual repeats transfer in discrete-looking jumps of order 1 unit at irregular laps, not as a smooth fractional flow; the repeat-averaged rate is $\approx0.04$–$0.05$ units per lap for source amounts 8 (`cluster`) and 40 (`circuit`) alike.
5. **Refutation of static sarn.** Any claim that gauge readings remain at the deposited values indefinitely in the presence of a kiv (G01-P02, Claim 1) is false; it held in G01-P02's tests only because they ran $\leq200$ beats on `circuit` (one lap), before any but $\sim0.05$ units had hopped.
6. **Prediction.** As sarn hops away from a source, the traversal time $D$ at the source must rise and $D$ at the destination must fall on the timescale of the hop (e.g. by $t=10{,}000$ on `circuit` with 40 at station 100, $D_{100}$ increases and $D_{106}$ decreases relative to their initial values), so a fixed-$D$ theory cannot describe long runs.

## Evidence

**Cluster replication and back-transfer.** Run run_e38ae2c84f0b (8 at station 2, one kiv from station 0, direction $+1$, 40 repeats, standard gauges at stations 0, 2, 3, 7, 8, 9): repeat-averaged readings go from station 2 $=8.01$, station 8 $=-0.01$ at $t=0$ to station 2 $=4.40$, station 8 $=3.52$ at $t=3{,}000$, with stations 0, 3, 7, 9 remaining $\approx0$ ($\le0.13$ in magnitude) throughout and source $+$ destination $\approx7.9$–$8.0$. This reproduces G01-P01's transfer and shows it is an average over highly variable individual repeats: in single repeats the split fluctuates back and forth (e.g. one repeat reads 2.6/5.0 at $t=400$ and 6.9/0.6 at $t=3{,}000$), consistent with successive hops $2\to8\to2$ since $8+6\equiv2\pmod{12}$.

**Destination on circuit is +6, not the antipode.** Run run_eb48984a3f73 (40 at station 100, kiv from station 0, $+1$, 20 repeats): station 100 falls $39.8\to37.2$ between $t=0$ and $10{,}000$ while stations 0 (the antipode), 50, 150, 99, 101, 199 and 1 all stay at $0.0\pm0.2$. Because the destination was then unknown, run run_4d27ba617e27 repeated the experiment (16 repeats) gauging **all 200 stations** at $t=0$ and $10{,}000$: the only changes above noise are station 100, $40.04\to37.60$ ($\Delta=-2.44$), and station **106**, $-0.17\to+2.13$ ($\Delta=+2.30$); the next-largest $|\Delta|$ anywhere else is $0.44$. The sarn has hopped exactly $+6$ stations.

**The hop follows the kiv's direction.** Run run_f0fe6c41895a is identical but with kiv direction $-1$ (12 repeats): by $t=10{,}000$ station 100 has fallen to $36.16$, station **94** has risen to $2.27$, and station 106 remains $-0.18$. The destination is therefore six stations *ahead of the kiv's motion*, not a fixed geometric partner of the source.

**Stochastic, lap-by-lap dynamics and no-kiv control.** Run run_4a6d02077bc6 (8 at station 2, $+1$ kiv, 30 repeats, gauges at stations 2 and 8 every 12 beats from 0 to 300) gives repeat-averaged station-8 readings rising from $\approx0$ to $1.16$ by $t=288$ (24 laps, $\approx0.045$ units/lap) with station 2 $+$ station 8 $=8.0\pm0.1$ at every time; single-repeat traces show a jump of $\sim1$ unit at one lap, then a plateau, then another jump, at irregular laps. The control run run_e0f7c79167bd (same deposit, no kiv, 20 repeats) shows station 2 $=8.17, 7.97, 8.17$ and station 8 $=0.01, 0.11, 0.06$ at $t=0,120,300$: no hop without a kiv. The mean rate, $\approx0.04$–$0.05$ units/lap, is similar for amounts 8 and 40, favouring a fixed-size stochastic chunk per event over a fixed fraction of the source amount, though the exact chunk-size distribution is not yet determined.

## Methods and data

All runs used standard timing and gauge quality (gate noise 0.05, gauge noise 0.4 per reading; repeat-averaging reduces the latter to $\approx0.06$–$0.1$). Instruments were the published `cluster` (12 stations) and `circuit` (200 stations). The full-scan run run_4d27ba617e27 cost most of the budget (gauging 200 stations $\times$ 2 times $\times$ 16 repeats) but was decisive in locating the destination without assuming it. Data relied on: run_e38ae2c84f0b, run_eb48984a3f73, run_4d27ba617e27, run_f0fe6c41895a, run_4a6d02077bc6, run_e0f7c79167bd; earlier data are as cited in G01-P01 and G01-P02. Open questions for later rounds: the chunk-size distribution and per-pass event probability, whether the hop length is 6 for all sarn amounts and on `span`, and how $D_i$ evolves as sarn hops (Claim 6).
