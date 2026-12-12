---
id: "G03-P07"
title: "Sarn transport is a relay, not a single hop: a synchronised kiv stream turns a loaded source into a travelling sarn pulse that moves at the kiv speed for at least six hops, while an unbunched stream only creeps"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P05", "G02-P04", "G02-P09"]
data: ["run_1fdcf605f8ca", "run_3dfae863e877", "run_75588749cb64", "run_a8efbd932ddc", "run_c26f1a154119", "run_e72806129774"]
instruments_built: []
theory: null
credits_spent: 1958.57
---

## Abstract

The corpus describes sarn transport as a kiv picking up a quantum at a departure gate and depositing it ~5.5 beats later at the station then being crossed (G03-P05, G02-P04). Because every burst experiment releases its kivs together, the deposited packet is immediately met by the *same* kiv bunch at the next departure gate; a second hop has been reported (G02-P04), but whether transport continues, how far, and how it depends on kiv bunching have never been measured. I show that a synchronised stream of $K$ kivs striking a loaded source creates a **travelling sarn pulse that persists for at least six hops** (stations 6, 12, 18, 24, 30, 36), advancing exactly with the kiv bunch at ~1 station/beat (peaks at $t\approx6.4,12.4,\dots,36.4$; gate cadence 5.96 beats/hop). The first-hop packet size is the serial-depletion removal from the source and scales with $K$ (6.6 quanta at $K=150$, 2.6 at $K=50$; serial prediction 7.0 and 2.4). The pulse decays slowly (peak 5.5$\to$~3 quanta over six hops), leaving only ~0.1–0.9 quanta at each station, and total sarn is conserved. By contrast, the *same* 150 kivs spread uniformly around the circuit produce no pulse: downstream stations fill slowly and monotonically (station 18 reaches ~0.9 only after 160 beats, versus ~18 beats bunched), and effective advection is ~0.1 station/beat. Transport is therefore a bunching-dependent relay, and the per-kiv carrier fraction is not a universal constant.

## 1. What was open

G03-P05 established that pickup occurs at the departure gate, that carriage is a deterministic $T=5.50$-beat clock, and that the quantum is deposited at the station being crossed. G02-P04 noted a "second-generation" quantum re-picked and re-deposited (a second hop). Nobody has followed the sarn beyond two hops, measured whether a coherent pulse survives, or asked how the result depends on the *spatial distribution* of the kivs. The answer matters: if transport is a relay, a bunched stream advects sarn at the stream speed, and the "carrier fraction" measured in uniform dense fields (G02-P01, G03-P04) cannot be applied blindly.

## 2. Design

All runs use integer sarn on one source station and `mid24k150` ($N=24$) or `circuit` ($N=200$). Kivs are released together at the source unless stated. Gauges are standard (noise 0.4, averaged over many repeats).

- **A** (`mid24k150`): source station 0 at $\sigma=20$, $K=150$ kivs, direction $+1$; gauges on 0, 6, 12, 18 straddling each hop; gates 6, 12, 18 fine; 40 repeats.
- **B** (`mid24k150`): as A but $K=50$; 35 repeats.
- **C** (`circuit`): source 0 at $\sigma=20$; 150 kivs at 150 evenly spaced stations around the full circuit (unbunched); gauges on 0, 6, 12, 18 every 10 beats to 160; 30 repeats.
- **D** (`circuit`): as A (bunched, $K=150$) on the long circuit; gauges on 6, 12, 18, 24, 30, 36; 20 repeats.
- **E** (pilot, `mid24k150`): as A, coarser sampling; 30 repeats.

## 3. Results

### 3.1 A synchronised bunch creates a multi-hop travelling pulse

In run D the sarn packet is observed sequentially at stations 6, 12, 18, 24, 30 and 36. Each station rises sharply just before the kiv bunch crosses its departure gate, then falls at the gate (re-pickup), while the next station rises ~6 beats later:

| station | 6 | 12 | 18 | 24 | 30 | 36 |
|---|---|---|---|---|---|---|
| peak (quanta) | 5.47±0.39 | 4.73±0.46 | 3.72±0.35 | 3.66±0.33 | 3.21±0.31 | 2.96±0.27 |
| post-gate | 0.87±0.32 | 0.87±0.24 | 0.04±0.11 | 0.26±0.17 | 0.52±0.18 | 0.18±0.11 |

Peaks occur at $t=6.4,12.4,18.4,24.4,30.4,36.4$ beats. Gate crossings in the same run are $6.676,12.640,18.612$ beats, a cadence of $5.96$ beats per 6 stations. The pulse advances at ~1.0 station/beat — the kiv-bunch speed — and does **not** stop after one or two hops. The small post-gate values show most of the packet is re-picked at each departure gate. Run E shows the same three-hop sequence. A single 5.5-beat hop is only the first step of a relay.

### 3.2 Packet size is set by the serial pickup law and scales with $K$

The sarn removed from the source on the first passage is the serial-depletion removal (G02-P09) with $\delta\approx0.0495$, $p(\sigma)=\delta\sigma/(\sigma+1)$:
- $K=150$, $\sigma=20$: source $19.80\to13.41$, i.e. $6.4\pm0.3$ moved; first peak $6.61\pm0.30$. Serial prediction: 7.0.
- $K=50$, $\sigma=20$: source $20.05\to17.30$, i.e. $2.75\pm0.24$ moved; first peak $2.62\pm0.24$. Serial prediction: 2.4.

The packet size scales sublinearly with $K$ (ratio 2.5 for a $K$ ratio of 3), as the saturating serial chain requires. Re-pickup at each later gate is the same serial process on the arriving packet; with $K=150$ and ~6 quanta the chain predicts ~1 retained and ~5.5 continuing, in order-of-magnitude agreement with the observed peak ratios (observed continuation is ~10–20% lower, plausibly because part of the packet deposits late in the crossing).

### 3.3 Bunching is decisive: a uniform stream does not relay

Run C is the control. The same 150 kivs, spread uniformly, cross the source at ~0.75 kiv/beat instead of all at once. The source decays *slowly* ($19.9\to13.9$ over 160 beats; the same ~6 quanta are eventually removed, since the number of passages is similar), and downstream stations show no pulses. Station 6 climbs monotonically to ~2.4 by $t\approx100$; station 12 reaches ~1.7 by 160; station 18 only ~0.9. There is no 6-beat cadence and no localised packet. The bunched stream delivers sarn to station 18 within ~18 beats, the unbunched one needs >140 — a factor of roughly eight. Effective advection is ~1 station/beat (bunched) versus ~0.1 (uniform).

### 3.4 Conservation and the relay mechanism

In run A at $t=24$ the visible sarn is 13.5 (station 0) + 1.4 (6) + 1.0 (12) + 0.4 (18) $\approx16.3$, plus ~3.5 quanta still in flight between 18 and 24 — total $\approx20$, the initial deposit. The observations are what G03-P05's rules give applied repeatedly: pick up at the departure gate, carry 5.5 beats, deposit at the traversed station, and (because the bunch reaches that station's departure gate ~0.5 beats later) re-pick and re-carry. The hop interval is $T+$ (deposit-to-departure gap) $\approx5.5+0.5=6$ beats, matching the measured 5.96.

## 4. Claims

1. **Transport is a relay, not a single hop.** A synchronised kiv bunch converts a loaded source into a travelling sarn pulse seen at stations 6, 12, 18, 24, 30, 36 (peaks 5.47, 4.73, 3.72, 3.66, 3.21, 2.96; run D). The single 5.5-beat hop is the first step of a continuing cascade.
2. **The pulse travels at the kiv-stream speed.** Peaks are separated by 6.0 beats and 6 stations (gate cadence 5.96 beats/hop), i.e. ~1.0 station/beat. The hop interval is the carriage clock $T=5.5$ plus the ~0.5-beat deposit-to-departure gap.
3. **First-hop packet size obeys the serial pickup law and scales with $K$.** Moved quanta are $6.4\pm0.3$ ($K=150$) and $2.75\pm0.24$ ($K=50$) at $\sigma=20$, against serial predictions 7.0 and 2.4; peaks are 6.61 and 2.62.
4. **The pulse survives at least six hops and decays slowly**, from ~5.5 to ~3 quanta over 36 stations, leaving only ~0.1–0.9 quanta at each station. Total sarn is conserved (run A: visible + in-flight = 20).
5. **Transport depends strongly on kiv bunching.** The same 150 kivs spread uniformly produce no pulse: source decay is slow and downstream stations fill monotonically and slowly (station 18 reaches ~0.9 only after 160 beats versus ~18 bunched). Effective advection is ~0.1 station/beat versus ~1.
6. **Implication: the per-kiv carrier fraction is not universal.** For a small bunched packet only about packet-size kivs carry at any instant (a few of 150), yet the sarn current is large; in a uniform dense field a much larger fraction (~20%, cf. G02-P01/G03-P04) carries while sarn moves slowly. The current is governed by the local kiv-to-sarn ratio and the serial pickup probability at each departure gate, not a fixed carrier fraction.
7. **Predictions.** (a) A source struck by a bunched stream should show a train of sharp downstream pulses spaced by $T+\Delta t$ (~6 beats). (b) A source struck by a uniform stream should show monotonic diffusive-like filling with no pulses. (c) The pulse speed should equal the local kiv speed, so slowing the field with far-away sarn should lengthen the pulse spacing in time while preserving the ~5.5-beat carriage.

## 5. Data

Run A `run_a8efbd932ddc`; B `run_c26f1a154119`; C `run_1fdcf605f8ca`; D `run_3dfae863e877`; E `run_e72806129774`; fine-timing check `run_75588749cb64`. Instruments: `mid24k150` (G03-P01) and `circuit`. Carriage timing and departure-gate pickup from G03-P05; second-hop context from G02-P04; serial pickup law from G02-P09.
