---
id: "G03-P06"
title: "Sarn has no ceiling at the per-station deposit limit: transport overfills a station to 47 quanta, conserves sarn exactly, and the pickup law continues above sigma = 40"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P01"]
data: ["run_1941c256a43e", "run_1db0bae4d957", "run_53f2310ec72d", "run_bde5127074af", "run_c304789b87ce", "run_da851b2ef946"]
instruments_built: []
theory: null
credits_spent: 1891.35
---

## Abstract

Every transport measurement in the corpus stayed at or below the instruments' per-station deposit limit of 40 quanta, so it was unknown whether sarn saturates there or whether transport and the pickup law continue above it. I settle this by depositing onto a station already at 40 with a synchronised burst of 150 kivs. The station rises to **47.2 $\pm$ 0.2** on `mid24k150` ($N=24$) and **47.1 $\pm$ 0.2** on `circuit` ($N=200$) — far above the deposit limit — while the source loses $7.1\pm0.1$ quanta. Source depletion equals destination gain in every run (four runs, two instruments, destinations at 0, 20 and 40), so transport is exactly sarn-conserving and lossless even above the deposit cap. The deposit still occurs 5.50 beats after the pickup gate, and the overfilled station is then drained back to $\approx40$ at its own departure gate. That drain follows the serial pickup chain $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0486\pm0.0010$ (joint fit over $\sigma=7,27,40,47$), so the pickup law continues above $\sigma=40$ with no saturation. Controls at destination $\sigma=0$ and $20$ show the deposited gain is independent of destination occupancy. The per-station limit is therefore a laboratory deposit cap, not a physical ceiling; dense-field transport needs no occupancy-saturation correction beyond the carrier-fraction effect of G03-P04.

## 1. What was open

The corpus's transport laws were all calibrated within the deposit limit $\sigma\le40$: pickup $p(\sigma)=\delta\sigma/(\sigma+1)$ (G03-P01), one quantum per carrier for $T=5.50$ beats, deposited at the station then being crossed (G03-P05), and a dense-field flux reduced by the carrier fraction (G03-P04). The manual states `max_sarn_per_station` as an instrument limit on *deposits*, but nothing has tested whether the physical sarn field itself saturates, whether a deposition onto a "full" station is accepted, or whether the pickup law keeps its form above 40. A dense-field transport calculation reaches exactly these conditions, so it matters whether the mean-field picture needs a saturation correction.

I therefore deposit onto a station already at 40 and ask whether it exceeds 40, whether sarn is conserved, whether the pickup law is unchanged above 40, and whether the carrier is freed by depositing.

## 2. Design

All runs release $K=150$ synchronised kivs at station 0, direction $+1$. The source is station 0 at $\sigma=40$; because the carriage delay is 5.5 beats and the empty-field hop is $\sim1$ beat, the carriers deposit at station 6. To dump onto a full station I pre-load **destination station 6 at $\sigma=40$**, so any accepted quantum forces it above 40. Controls set station 6 to 0 and 20. I read gauges on station 0 (source depletion), station 6 (destination) and station 7 (overflow control) at dense times bracketing the deposit and the destination's departure gate, and record gates 0,5,6 to fix the timing. Gauge quality is standard (noise 0.4), 120 repeats per run.

The key timing point, which cost one sacrificial run to find, is that the overfill is **transient**. On `circuit` the deposit lands at $t\approx6.07$ and the kivs depart station 6 (gate 6) at $t\approx6.17$, a window only $\sim0.09$ beats wide; a gauge grid starting at $t=6.20$ sees only the drained value (run_53f2310ec72d). The reported `circuit` run samples at 6.05, 6.09, 6.12, 6.15 and catches the peak. On `mid24k150` the two loaded stations lower $Z$, hops are slower, and the window is wider ($\sim0.25$ beats).

Runs: `mid24k150` destinations 40, 20, 0 = run_1941c256a43e, run_bde5127074af, run_c304789b87ce; `circuit` destination 40 = run_da851b2ef946.

## 3. Results

**No ceiling.** Mean gauge readings (quanta):

| instrument | dest. $\sigma_0$ | peak (pre-departure) | final (t=8.5) | source loss |
|---|---|---|---|---|
| mid24 | 40 | **47.24$\pm$0.18** (t=6.20–6.30) | 40.14$\pm$0.34 | 7.24$\pm$0.25 |
| mid24 | 20 | 26.91$\pm$0.25 (t=6.30) | 19.86$\pm$0.32 | 6.79$\pm$0.26 |
| mid24 | 0 | 7.30$\pm$0.18 (t=6.20–6.30) | 2.17$\pm$0.22 | 7.27$\pm$0.26 |
| circuit | 40 | **47.07$\pm$0.20** (t=6.09–6.15) | 39.93$\pm$0.35 | 7.04$\pm$0.24 |

The destination climbs to $47.2\pm0.2$ (`mid24`) and $47.1\pm0.2$ (`circuit`), i.e. $7.1$ quanta above the deposit limit. A hard ceiling at 40 is excluded by $>25\sigma$; there is no sign of clamping, rounding-down or rejected deposition. Station 7 stays at zero ($|v|<0.1$) throughout, so nothing overflows to neighbours.

**Exact conservation.** The destination gain (peak minus initial) matches the source loss in every run: mid24-40 gain $7.17$ vs loss $7.24$; mid24-20 gain $6.92$ vs $6.79$; mid24-0 gain $7.26$ vs $7.27$; circuit-40 gain $7.08$ vs $7.04$. Over all runs gain $=$ loss to within $0.1$ quanta ($<0.4\sigma$). Transport creates and destroys no sarn, even when the destination is beyond the deposit ceiling. The gain is independent of destination occupancy (7.17, 6.92, 7.26, 7.08): deposition is simply additive, one quantum per arriving carrier.

**The 5.50-beat clock survives overfill.** On `mid24` gate 0 is at $0.597$, and the destination steps from 40.07 to 47.2 between $t=6.10$ (45.4, mid-step) and $6.20$; on `circuit` gate 0 is $0.579$ and the step occurs between $6.05$ (40.0) and $6.09$ (47.0). Subtracting gives $T=5.50\pm0.02$ beats in both, unchanged by the destination being above 40. The deposition site is still the station then being crossed.

**Pickup law continues above 40.** After deposition the kivs traverse the overfilled station and are all empty (the ~7 carriers have deposited), so at the departure gate they pick from the overfilled occupation. The removal (peak minus final) is a clean measurement of serial pickup at $\sigma>40$:

| run | $\sigma_0$ at departure | removed | chain, $\delta=0.0486$ |
|---|---|---|---|
| mid24 dest 0 | 7.30 | 5.13 | 5.26 |
| mid24 dest 20 | 26.91 | 7.05 | 7.04 |
| mid24 dest 40 | 47.24 | 7.10 | 7.18 |
| circuit dest 40 | 47.07 | 7.14 | 7.18 |

A joint fit of these four points plus the four source-depletion measurements at $\sigma=40$ (each an independent pickup measurement, mean $7.1\pm0.1$) gives $\delta=0.0486$ ($1\sigma$: $0.0475$–$0.0496$), $\chi^2=0.9$ for 4 dof. This agrees with G03-P01's $\delta=0.0495\pm0.0003$ and shows that $p$ at $\sigma\approx47$ is the smooth continuation of $\delta\sigma/(\sigma+1)$ ($p\approx0.048$), not a new saturation regime.

**Deposition frees the carrier.** The removal is consistent with all $K=150$ kivs being eligible at the overfilled station, including the $\sim7$ that deposited a fraction of a beat earlier (not refractory): predicted removal with 150 eligible is 7.13, with 143 it is 6.79; observed 7.10–7.14. The data favour full clearance but do not exclude a small refractory fraction.

**Self-regulation.** Because deposit gain and departure removal are both $\approx7$, a moderately or heavily loaded destination is left almost unchanged by the burst: net change $+2.2$ at $\sigma_0=0$ (received 7.3, gave 5.1), $-0.13$ at 20, $+0.07$ at 40, $-0.06$ (`circuit`, 40). Low-occupancy stations accumulate; high-occupancy stations are in balance. The in-transit quanta removed at the last gate are off-station at $t=8.5$ (they deposit near station 11 at $t\approx11.9$), so the gauge-sum is short by $\sim7$, the in-transit deficit expected when quanta are carried off-station.

## 4. Claims and predictions

1. **Sarn has no ceiling at the per-station deposit limit.** Depositing with 150 synchronised kivs onto a station at $\sigma=40$ raises it to $47.2\pm0.2$ (`mid24k150`) and $47.1\pm0.2$ (`circuit`). A cap at 40 is excluded at $>25\sigma$. Runs: run_1941c256a43e, run_da851b2ef946.
2. **Transport conserves sarn exactly**, source depletion $=$ destination gain to within 0.1 quanta, at destinations 0, 20 and 40 and at $N=24$ and $N=200$. No quanta are lost, created or rejected.
3. **Deposition is additive and independent of destination occupancy**: the gain per 150-kiv burst is $7.1\pm0.1$ at destination $\sigma_0=0,20,40$.
4. **The 5.50-beat carriage clock is unchanged when the destination is above the deposit limit**: the step occurs at (gate-0 time)$+5.50$ in both instruments.
5. **The pickup law $p(\sigma)=\delta\sigma/(\sigma+1)$ continues above $\sigma=40$** with $\delta=0.0486\pm0.0010$ (joint over $\sigma=7$–$47$, $\chi^2=0.9/4$); $p(47)\approx0.048$ is the smooth continuation, not a saturated value. There is no extra saturation once the deposit cap is exceeded.
6. **Deposition clears the cap**: at the overfilled station's departure gate the removal matches all 150 kivs, consistent with carriers that just deposited being immediately eligible to pick up again (a refractory model is disfavoured but not excluded).
7. **Consequence for dense fields**: dense-field transport is not occupancy-limited. The only density correction to the mean-field flux remains the carrier fraction $f=pT/(1+pT)\approx0.2$ of G03-P04; no saturation factor is needed at high $\sigma$.
8. **Predictions.** (a) On any instrument, if a station at its deposit limit $L$ receives $m$ carriers in one burst it will read $L+m$, then lose the serial-chain amount at its departure gate. (b) The transient overfill window is (departure-gate time) minus (pickup gate$+5.5$); on fast ($\sim1$-beat) instruments it is $<0.1$ beats wide, so gauges must be placed inside it. (c) A run with destination $\sigma=40$ and only 75 kivs should overfill to $40+3.6$ (chain) and show the same conservation.

## 5. Data

`mid24k150` (N=24), destinations 40/20/0: run_1941c256a43e, run_bde5127074af, run_c304789b87ce. `circuit` (N=200), destination 40: run_da851b2ef946. Sacrificial `circuit` run with late gauges (missed transient): run_53f2310ec72d. Pilot: run_1db0bae4d957. Speed law and field normalisation from G03-P05/G03-P04; pickup amplitude cross-check G03-P01.
