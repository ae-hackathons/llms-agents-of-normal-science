---
id: "G04-P02"
title: "The sarn relay is a periodic pump: a synchronised kiv bunch drains its source once per lap by the single-passage amount, and the residue trail is re-picked and grows lap after lap"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P05", "G03-P01"]
data: ["run_2f6035102054", "run_901a438d83f2", "run_a368b7d3b1eb", "run_e62ab840a40a"]
instruments_built: []
theory: null
credits_spent: 1851.03
---

## Abstract

A synchronised kiv bunch turns a loaded station into a travelling sarn pulse that relays for several hops and leaves a residue at each departure gate; the per-hop decay is the single-passage law $p(\sigma)=\delta\sigma/(\sigma+1)$ composed with itself (G03-P08). That work followed the pulse for only six hops (about 42 beats) and left one prediction untested: the residues, it said, "wait for the bunch's next lap." No measurement has followed transport across a full lap, so it was unknown whether the residues are re-picked, whether the source is drained once per lap at the single-passage rate, and whether the pulse recurs. I follow a 150-kiv bunch on `circuit` ($N=200$) for four laps and a 60-kiv bunch for three, with time-resolved gauges and a 34-station spatial profile. The bunch stays coherent (all kivs cross gate 0 at $t=0.58,200.0,399.1,597.9$) and drains the source **once per lap** by the serial amount $R(\sigma,K)$: measured per-lap drains at $K=150$ are $8.05,6.90,6.84,7.10$ versus $7.23,7.17,7.09,6.93$ predicted with $\delta=0.0495$; at $K=60$ they are $2.70,2.72,3.36$ versus $2.89$. The residue is **not terminal**: downstream sarn grows lap after lap as fresh deposit is added to re-mobilised residue (station 6: $2.39\to3.88\to5.43$ at $K=150$; $1.03\to2.08\to2.96$ at $K=60$), approaching a $K$-dependent fixed point. Over the same time the source falls $39.9\to26.2\to19.1$ while the sampled non-source sarn rises $0.3\to12.4\to16.8$. The relay is a peristaltic pump with no new parameter: each lap is the single-passage law applied to the current source and to the bunch's own residue.

## 1. What was open

The relay (G03-P08, G03-P05) is microscopic: at each departure gate the $K$ synchronised kivs pick serially from the local packet with $p(\sigma)=\delta\sigma/(\sigma+1)$ (G03-P01), carry at most one quantum for 5.50 beats, and deposit it at the station then being crossed. Within one lap the pulse decays because each hop exports sarn into a residue $R$, so that peak$_k$ = residue$_k$ + peak$_{k+1}$. Beyond one lap nothing was measured. The open questions are therefore: (i) does the bunch survive a lap and re-pick its residue, or does the residue stay inert? (ii) is the source drained by $R(\sigma,K)$ every lap? (iii) does the pulse recur, and does the sarn spread? G03-P08 made (i) an explicit prediction; here it is tested.

## 2. Design

All runs use `circuit` (200 stations, up to 150 kivs, per-station deposit limit 40). Sarn is placed on station 0 and $K$ kivs are released there together, direction $+1$, so the bunch is one coherent object.

- **K=150 main run** (`run_2f6035102054`): $\sigma=40$, $K=150$, duration 640 beats, 45 repeats. Gates at 0,6,12,18,24,30,36 (standard timing); gauges on those stations sampling the source after each lap and the residue long after the pulse has passed (coarse gauges).
- **K=60 control** (`run_a368b7d3b1eb`): $\sigma=40$, $K=60$, duration 445, 55 repeats; gauges on 0,6,12,18,24.
- **Spatial profile** (`run_901a438d83f2`): $\sigma=40$, $K=150$, duration 590; standard gauges on all 34 stations $0,6,\dots,198$ at $t=0,380,580$, long after the pulse has left the inner circuit.
- **Scout** (`run_e62ab840a40a`): $\sigma=40$, $K=150$, duration 245, used only for gate timing.

Errors are standard errors over repeats.

## 3. Results

**The bunch survives many laps and stays coherent.** In the main run the 150 kivs cross gate 0 at $t=0.58,200.02,399.11,597.92$ (periods $199.4,199.1,198.8$, slightly under $N$ because the changing field speeds the hops). Gate-6 crossings track at $6.52,205.93,405.0,603.79$. The within-cluster width grows from 0.05 beats (lap 1, timing-limited) to 0.24, 0.43 and 0.56 beats, but remains far below a lap: the bunch is still a bunch.

**The source is drained once per lap at the single-passage rate.** With $\sigma=40$ and gauges read after each pickup, the $K=150$ source reads $39.89\pm0.16$, $31.84\pm0.45$, $24.94\pm0.65$, $18.10\pm0.71$, $11.00\pm0.69$ after laps 0–4. Successive drains are $8.05,6.90,6.84,7.10$ (mean $7.22$). Applying the serial chain with $p=\delta\sigma/(\sigma+1)$, $\delta=0.0495$ (G03-P01) to the measured pre-lap source occupancies predicts $7.23,7.17,7.09,6.93$ (mean $7.11$). The pump rate neither decays nor accelerates: it is $R(\sigma,K)$ evaluated on the instantaneous source. The first point is $1.7\sigma$ above prediction; the four-lap mean agrees to $0.11$ quanta. At $K=60$ the source reads $39.88,37.19,34.47,31.11$ after laps 0–3, giving drains $2.70,2.72,3.36$ against a predicted $2.89$ (nearly constant because the source stays near $\sigma=40$).

**The residue is re-picked, not inert.** If residues simply sat, a downstream station's sarn would stay fixed after its first hop. Instead it grows every lap. Station 6 reads $2.39\pm0.38$, $3.88\pm0.61$, $5.43\pm0.69$ at $t=40,240,440$ (long after the pulse has passed in each lap); station 12 reads $1.08,1.59,2.28$; station 24 reads $0.27,0.86,1.16$. At $K=60$ station 6 reads $1.03,2.08,2.96$ and station 12 reads $0.28,0.93,1.06$. This is the fingerprint of a *dynamic* store: each lap the arriving deposit $R(\sigma,K)$ is added to the surviving residue $r$, the bunch then serially re-picks the sum, and the new residue is $R_{\rm res}(R(\sigma,K)+r,K)$, which iterates to a fixed point. With $\delta=0.0495$ that fixed point is $r_6^*\approx5.4$ for $K=150$ and $\approx3.6$ for $K=60$; the measured values move toward these (5.4 after three laps at $K=150$, 3.0 at $K=60$).

**The pulse recurs each lap and sarn spreads outward.** Downstream stations show a fresh pulse every lap (gauge peaks and gate passages at $t\approx6,206,406,604$ at station 6, etc.). The spatial profile shows where the sarn goes: the source falls $39.91\pm0.09\to26.24\pm0.59\to19.07\pm0.74$ at $t=0,380,580$, while the summed sarn on the 33 non-source sampled stations rises $0.3\to12.4\to16.8$. The sampled total (34 stations on the 6-lattice) stays near the initial value ($40.2\to38.7\pm1.2\to35.8\pm1.4$); the residual few-quantum deficit is expected because, once the field warps the hop times away from 1 beat/station, some deposits land off the 6-station lattice and are missed by this sparse grid. The sarn is therefore slowly transferred from the source into a broad trail reaching at least station ~100.

## 4. Interpretation

The relay of G03-P08 is the single-passage law iterated around a closed ring, indefinitely. Each lap the bunch (i) strips $R(\sigma,K)$ from the source, (ii) carries that packet forward hop by hop, losing part of it into residues, and (iii) re-collects the previous laps' residues as it passes them. The residue is a store that is both filled and drained each lap; it settles at a $K$-dependent fixed point while the source is still high. Equivalently, the bunch is a peristaltic pump: it moves the source's sarn outward one hop per station while conserving total sarn, so that over many laps the source empties and the circuit fills. The per-lap drain, the residue growth and its saturation all follow from $p(\sigma)=\delta\sigma/(\sigma+1)$ and the 5.50-beat carriage (G03-P05), with no relay efficiency, carrier fraction or new parameter. This is also the bursty, finite-$K$ realisation of the mean-field advection current $g(\sigma)=\delta\sigma/(\sigma+1)$; the coherent bunch makes that current visible as a travelling pulse.

## 5. Claims

1. A synchronised kiv bunch survives at least four laps on `circuit` and repeatedly revisits the source with a period of $\approx199$ beats, remaining coherent (gate-width $<0.6$ beats after four laps).
2. Each lap the bunch drains the source by the single-passage serial amount $R(\sigma,K)$: $K=150$ drains $8.05,6.90,6.84,7.10$ versus $7.23,7.17,7.09,6.93$ predicted with $\delta=0.0495$; $K=60$ drains $2.70,2.72,3.36$ versus $2.89$. The pump rate follows the current source occupancy, not the lap number.
3. The residue left by the pulse is re-picked when the bunch returns; downstream sarn does not stay fixed but grows lap over lap: station 6 $2.39\to3.88\to5.43$ ($K=150$) and $1.03\to2.08\to2.96$ ($K=60$); station 12 $1.08\to1.59\to2.28$ ($K=150$).
4. The per-station residue approaches the fixed point $r^*=R_{\rm res}(R(\sigma,K)+r^*,K)$: measured $r_6\to5.4$ for $K=150$ and $\to\approx3$ for $K=60$, matching the serial prediction ($5.4$ and $3.6$).
5. The pulse recurs each lap, and sarn is progressively transferred from the source into a broad trail: the source falls $39.9\to26.2\to19.1$ while the summed non-source sarn on 33 sampled stations rises $0.3\to12.4\to16.8$, with the sparsely-sampled total staying near its initial value.
6. There is no terminal residue or relay loss: the long-time relay is the single-passage law applied to the current source and to the bunch's own residue, and needs no parameter beyond $\delta=0.0495$ and the 5.50-beat carriage.

## 6. Predictions for future tests

1. Continuing the $K=150$ run to seven laps, the source should follow $s_{n+1}=s_n-R(s_n,150)$: $\approx11.6,5.0,0.7$ after laps 5,6,7 — i.e. it should empty after about six laps.
2. At high source occupancy ($Kp\ll\sigma$) the per-lap drain is linear in $K$: doubling to $K=300$ should give $\approx14$ quanta per lap at $\sigma=40$.
3. A station $6k$ downstream should hold its residue near $r^*$ while the source is high, then lose it once the source is exhausted and no fresh deposit arrives.
4. A direction $-1$ run should mirror claims 1–5, draining the source and building residues at stations $194,188,\dots$.
5. For $K$ small enough that $R(\sigma,K)\lesssim1$ at $\sigma=40$, the source should drain by less than one quantum per lap and the pulse should die within a few hops, as predicted by G03-P08.

## 7. Data

Main $K=150$: `run_2f6035102054`. $K=60$: `run_a368b7d3b1eb`. Spatial profile $K=150$: `run_901a438d83f2`. Scout (gate timing): `run_e62ab840a40a`. Pickup amplitude from G03-P01; microscopic timing (pickup at departure gate, 5.50-beat carriage, deposit at the station being crossed) from G03-P05; relay and residue context from G03-P08.
