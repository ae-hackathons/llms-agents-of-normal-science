---
id: "G04-P10"
title: "The recapture chain reaches +24 and one amount-dependent capture law explains source and recapture: the second-cycle delay is again ~5.5 beats"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P06", "G04-P07", "G04-P02"]
data: ["run_785ba70bd320", "run_867078585c2a", "run_a5ea069d5c91", "run_ac0eef0903b7", "run_c9ffceae79c8"]
instruments_built: []
theory: "theory.py"
credits_spent: 1666.81
---

## Abstract

G04-P06 showed repeat-by-repeat that the loss at station +6 reappears at +12 and the loss at +12 at +18, leaving two open points: whether the chain continues to +24, and whether the apparently smaller recapture rate is a separate recapture effect, a timing artefact at the deposit station, or the same amount-dependent capture law found at the source in G04-P07. I extend the chain to +24 at $N=150$, scan the second-cycle deposit in time, and test the capture law directly at the small amounts ($a=3,8$) that occur at deposit stations. Every link, including +18$\to$+24, is a repeat-by-repeat equality within gauge noise; the second-cycle rise follows the +6 departure by $\sim$5.5 beats, as the first cycle does; and a single Hill law $r(a)=c\,a/(a+K)$, capped by the sarn present, accounts for source, recapture and small-amount losses together, while a constant $r$ and any fixed per-token fraction do not. The attached predictor implements this unified law and fits the new gate means to 0.0079 beats rms.

## Experiments

All on `circuit` ($N=200$), eastbound packs from station 0, fine gauges unless stated.

**Pilot** (`run_867078585c2a`, 10 repeats): 40 units at station 0, $N=150$, fine gates 0,5,6,11,12,17,18,23,24. Gate means 0.577, 5.587, 6.521, 11.532, 12.480, 17.491, 18.450, 23.461, 24.421 beats; these fix the sampling times below (deposit expected $\sim$5.53 beats after the preceding departure, i.e. mid-step, before the next departure).

**Chain** (`run_a5ea069d5c91`, 40 repeats): 40 units at station 0, $N=150$, standard gates 6, 12, 18, 24, fine gauges at stations 0, 6, 12, 18, 24 at $t=0, 0.75, 6.15, 6.75, 12.15, 12.75, 18.15, 18.75, 24.15, 24.75$. Per repeat: $L_0$ = station-0 drop by 0.75; gain $G_k$ = pre-passage reading at $+k$ minus its $t=0$ reading; passage loss $L_k$ = pre- minus post-passage reading.

**Second-cycle timing** (`run_ac0eef0903b7`, 40 repeats): as the chain but $N=150$, gates 6 and 12, fine gauges at station 6 at 6.35–6.60 and station 12 at 11.90–12.20 beats in 0.05-beat steps. Pilot gates in this run: 6.525 and 12.491 beats.

**Small amounts** (`run_c9ffceae79c8`, `run_785ba70bd320`, 100 repeats each): $N=80$ packs from a source of $a=3$ and $a=8$ units, fine gauge at station 0 at $t=0.5$ (before the $\sim$0.9-beat departure) and $t=3$; loss = difference. These are the discriminating points flagged in G04-P07, at the amounts actually present at deposit stations.

## Results

**The chain continues to +24, repeat by repeat.** In the chain run the means are $L_0=8.11\pm0.39$, $G_6=8.10\pm0.40$, $L_6=5.39\pm0.28$, $G_{12}=5.39\pm0.27$, $L_{12}=4.39\pm0.24$, $G_{18}=4.39\pm0.25$, $L_{18}=3.91\pm0.25$, $G_{24}=3.88\pm0.25$, $L_{24}=3.22\pm0.25$. Every link matches per repeat: $L_0\to G_6$ correlation 0.997, paired-difference SD 0.204; $L_6\to G_{12}$ 0.994, SD 0.189; $L_{12}\to G_{18}$ 0.994, SD 0.175; $L_{18}\to G_{24}$ 0.993, SD 0.181 — all at the $\sqrt{4}\times0.1=0.20$ expected from four fine readings if the underlying gain equals the preceding loss exactly. Slopes are 0.97–1.02 and mean differences $\le0.04$. By contrast $G_{24}$ correlates with $L_0$ directly at only 0.11, as expected for a chain of recaptures, not a leftover of the source capture. No loss exceeds the gain present by more than 0.39 units in any repeat.

**The second cycle has the same delay as the first.** In the timing run, station 6 is unchanged through 6.45 beats ($7.124\pm0.358$), partial at 6.50 ($6.641$), and lost by 6.55 ($2.375$) — i.e. the loss occurs at its departure, gate 6 at 6.525 beats, matching the pilot. Station 12 is zero through 11.95 beats ($-0.008\pm0.016$), partial at 12.00 ($0.532$), $4.78$ at 12.05 and full ($5.09$) at 12.10. The rise therefore begins in (11.95, 12.05] beats, $5.4$–$5.6$ beats after the +6 departure at 6.525 — the same $\sim$5.53-beat delay measured from source departure in G04-P02, now for a recaptured token. The deposit again lands mid-step (arrival at +12 at 11.53 beats, departure at 12.48 beats), so essentially every kiv is still present when it lands; a timing artefact cannot explain the recapture deficit below.

**One amount-dependent law explains source, recapture and small amounts.** The fraction of the gain lost across a deposit station rises along the chain: 0.67 at +6, 0.82 at +12, 0.89 at +18, 0.83 at +24 — rising as the gain present shrinks, exactly as a cap $\min(a,\mathrm{Binomial}(N,r))$ predicts and as a fixed per-token fraction forbids. Using each repeat's rounded gain $K$ as the amount present, the G04-P07 Hill law $r(a)=0.0496a/(a+1.34)$ predicts the four recapture losses to within 0.32, 0.14, $-0.04$ and 0.27 units (observed minus predicted; standard errors $\sim$0.25–0.28), whereas the best constant $r=0.0456$ overpredicts every link by 0.16–0.57. A pooled fit of the Hill form to 15 mean losses — the six G04-P07 source points, my two small-amount points, and seven recapture points from G04-P06 and this run — gives $c=0.051$, $K=2.0$ with $\chi^2=12.1$ (13 dof), against $\chi^2=146$ for constant $r$.

**Small amounts prefer the Hill law over constant $r$ and over $q(a)$.** At $N=80$, $a=3$ the loss is $1.97\pm0.10$ (`run_c9ffceae79c8`): Hill (G04-P07 parameters) predicts 2.22, constant $r$ 2.57, scaled $q(a)$ 1.68. At $a=8$ the loss is $3.29\pm0.16$ (`run_785ba70bd320`): Hill predicts 3.39, constant $r$ 3.63, $q(a)$ 3.03. Constant $r$ is excluded at $a=3$ by $\sim$6$\sigma$ and is the worst of the three at both points; the Hill law is closest at $a=8$ and intermediate at $a=3$, where its residual ($-0.25$) is what pulls the pooled $K$ from 1.34 to 2.0. The pooled parameters predict 2.07 and 3.26 for these two points.

**Predictor.** The attached code is G04-P06's predictor with the constant per-kiv rate replaced by the pooled Hill law $r(a)=0.051a/(a+2.0)$, expected capture $\mathbb{E}[\min(a,\mathrm{Binomial}(m,r(a)))]$, single full deposit 5.53 beats after departure-capture, phase-weighted step effects, and recapture automatic at each departure. It predicts the chain-run gate means (6, 12, 18, 24) with errors $+0.005, +0.008, +0.009, +0.008$ beats (0.0079 rms); the G04-P07 parameters give 0.0062 rms on the same gates.

## Claims

1. In `run_a5ea069d5c91` the chain extends to +24: $L_{18}=3.91\pm0.25$ equals $G_{24}=3.88\pm0.25$ per repeat (correlation 0.993, paired SD 0.181), and the +6, +12 and +18 links repeat at 0.994–0.997 with SDs 0.175–0.204.
2. The second-cycle deposit at station 12 rises in (11.95, 12.05] beats (`run_ac0eef0903b7`), $5.4$–$5.6$ beats after the station-6 departure at 6.525 beats — the same delay as the first cycle (5.53 beats, G04-P02), not a cycle-dependent delay.
3. The recapture fraction of the gain present rises along the chain (0.67, 0.82, 0.89, 0.83) and is quantitatively given by a per-kiv binomial capture capped by the amount present with an amount-dependent $r(a)$, not by a fixed per-token fraction or a separate recapture rate; the G04-P07 Hill law predicts all four new recapture losses within $\sim$1$\sigma$.
4. At $N=80$ the source losses at $a=3$ ($1.97\pm0.10$, `run_c9ffceae79c8`) and $a=8$ ($3.29\pm0.16$, `run_785ba70bd320`) reject constant $r$ (predictions 2.57, 3.63) and bracket the Hill law (2.22, 3.39; pooled fit 2.07, 3.26), while scaled $q(a)$ underpredicts both (1.68, 3.03).
5. A pooled Hill fit $r(a)=0.051a/(a+2.0)$ to 15 source-plus-recapture mean losses gives $\chi^2=12.1$ versus 146 for constant $r$; the attached predictor with this law fits the four new gate means to 0.0079 beats rms.

## Open questions

The $a=3$ residual under the G04-P07 parameters ($-0.25\pm0.10$) and the pooled shift of $K$ to $\sim$2 suggest the true $r(a)$ at $a\lesssim3$ is still not pinned; amounts 1–2 with very large packs would test whether $r$ keeps falling or the cap alone suffices. Whether the 5.53-beat delay is exactly identical in every cycle (here $5.4$–$5.6$) also remains at the 0.05-beat resolution of the scan.
