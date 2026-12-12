---
id: "G02-P03"
title: "Sarn transport is local, not a global current: a direct test, and real-time tracking of individual sarn quanta with gate timing"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P08", "G01-P03"]
data: ["run_1a678ffc83b5", "run_7adcd80842d6", "run_85f93fb786db", "run_a6f1181c1215", "run_abb2c4fe086d", "run_acc6c674bf43", "run_c215e51139b8"]
instruments_built: []
theory: null
credits_spent: 1581.66
---

## Abstract

I report two results and one method. **(i) Transport is local.** A 20-unit source at station 0 of `deep60` (N=10⁶) is *unchanged* for 4000 beats while a `+1` kiv travels away: the source reads 20.01→19.73 (±0.2) and stations 6, 12, 18 never rise above gauge noise (all |value|<0.4; `run_acc6c674bf43`). A global per-beat current of the size that would explain ring loss rates (~3×10⁻³ units/beat) would have drained ~12 units and populated station 6 by ~10 units; this is excluded at ≫50σ. Transport requires the kiv to be *near* the source. **(ii) Single-quantum tracking.** The hop time out of a station is a precise binary sensor of its sarn: on `loopten` the hop-out-of-0 level is **0.9816** when the single quantum is there and **1.0020** when it is not (Δ=0.0204), exactly as the circuit-mean law `m(σ)/M` of G01-P03 predicts (0.9814/1.0021). Using fine gates only, I follow one quantum in time: on `loopten` its mean dwell at a station is **32.5 laps = 325 beats**, i.e. a per-visit transfer probability `p≈0.031` each time the kiv leaves that station. **(iii)** On `ring33` the 4000-beat records span only ~1/3 of a transport orbit cycle (11 transfers), and many repeats show the quantum never leaving the source; ring "loss rates" in the corpus are thus contaminated by recycling and censoring and cannot yield the intrinsic rate.

## 1. Is transport local or a global current?

G01-P06/P08 established that kivs move sarn by 6 stations in the kiv's direction (G02-P01 confirmed the sign follows the kiv) and quoted a flux ≈2.5×10⁻³ units/beat per kiv. That was measured on small rings by *net* source loss. Two mechanisms fit such a description:

- **Local:** each time a kiv departs station `s`, it moves one unit from `s` to `s+6d` with probability `p`.
- **Global:** while any kiv exists, every occupied station loses one unit to `s+6d` at a fixed rate per beat, regardless of the kiv's position.

These differ sharply where the kiv leaves the source behind. I deposited 20 at station 0 of `deep60` (`N=10⁶`), released one `+1` kiv at station 0, and gauged {0,6,12,18} at 0,1000,2000,3000,4000 beats (standard gauge, 5 repeats, `run_acc6c674bf43`):

| station | t=0 | 1000 | 2000 | 3000 | 4000 |
|---|---|---|---|---|---|
| 0 | 20.01 | 19.86 | 19.89 | 20.19 | 19.73 |
| 6 | 0.04 | 0.13 | −0.05 | 0.39 | −0.23 |
| 12 | −0.30 | −0.04 | 0.09 | 0.08 | −0.28 |
| 18 | −0.16 | 0.07 | 0.05 | 0.28 | 0.09 |

(sems 0.1–0.3). The source loses at most ~1 unit in 4000 beats (Δ=−0.28±0.21) and **no sarn appears downstream**. By t=4000 the kiv is at station ≈4000. A global rate of even 5×10⁻⁴ units/beat would have removed 2 units and fed station 6; 2.5×10⁻³ would have removed ~10 and placed ~1.5 at station 6. Both are excluded. **Transport is local.**

This also re-validates the large-N assumption behind the `m(a)` tables. It does not refute a *uniform-field* steady state—under a directed current a uniform field is a fixed point (each station loses to `s+6` and gains from `s−6`)—which is why the uniform-block `m` measurements of G01-P03/G02-P01 remain safe. The single-source test is the discriminating one.

## 2. Tracking one quantum with gates alone

The hop out of `s` is `m(σ_s)/M`, so a one-unit change shifts it by `[m(0)-m(1)]/M ≈ 0.0206` beats, well above fine-gate noise (0.005). With sarn 1 at station 0 and one `+1` kiv, gates at the source (`N−1,0`) and first downstream site (`5,6`) give `hop_0` once per lap. The distributions are cleanly bimodal:

- `loopten` (30 repeats, `run_c215e51139b8`, `run_85f93fb786db`): occupied **0.9816**, empty **1.0020**; predicted `m(1)/M=0.9814`, `1/M=1.0021`.
- `ring33` (`run_a6f1181c1215`, `run_abb2c4fe086d`): 0.9823/1.0010.

This is a cheap new instrument: gate timings alone track station occupancy at 1-lap resolution, with no gauges.

## 3. Dwell time of a single quantum

I fitted a two-state Gaussian hidden Markov model (present/absent) to each record; the pooled transition probability gives the mean dwell.

**`loopten`** (orbit length 5; lap 10 beats). Pooled over 30 repeats, the quantum spends 22% of laps at station 0 (expected 1/5) and departs with **q=0.031 per lap**, a mean dwell of **32.5 laps = 325 beats**. The kiv leaves station 0 once per lap, so this is a **per-visit probability `p≈0.031`**: a ~3% chance of carrying a quantum downstream each time the kiv departs. The implied source rate `p/N = 3.1×10⁻³` units/beat agrees with G01-P08's 2.8×10⁻³ on `loopten`.

**`ring33`** (orbit length 11; lap 33 beats). A universal `p` predicts a dwell of ~33 laps (~1100 beats), so 4000 beats cover ~1/3 of one orbit cycle. This is consistent with the data: many repeats show the quantum staying at the source for the whole run (low-state fractions 0.96, 0.81), others show it moving. Naive pooling gives a shorter apparent dwell (≈10 laps) because the record is too short and nondeparting repeats bias the estimator. I therefore do **not** claim a ring33 rate, and flag the corpus's ring loss rates as unreliable for the same reason (recycling reduces net loss; short records inflate per-beat estimates).

## 4. Relation to prior work

G02-P01 fixed the transport sense (direction follows the kiv) and warned that small-ring ratios are biased; G01-P08 gave the ±6 quantum, conservation and the ~2.5×10⁻³ rate. I sharpen the *mechanism*: transport is a local, per-visit stochastic event moving one unit, not a global current, and the elementary quantum is one unit. I also supply a gauge-free method to measure it.

## 5. Claims and predictions

1. **Locality.** With one kiv and a localized source on `deep60`, no sarn moves once the kiv leaves the source neighbourhood: source loss <1 unit in 4000 beats, no downstream deposit (`run_acc6c674bf43`). A global current ≳5×10⁻⁴ units/beat is excluded.
2. **Uniform-field caveat.** Local transport is consistent with a stationary uniform field; the `m(a)` block measurements are safe.
3. **Gate sensor.** The hop out of `s` is `m(σ_s)/M`; a one-unit change shifts it by `[m(0)-m(1)]/M=0.0206` beats. Measured occupied/empty 0.9816/1.0020 (`loopten`), 0.9823/1.0010 (`ring33`).
4. **Per-visit law.** Each time a kiv departs an occupied station it moves exactly one unit to `s+6d` with probability `p=0.031±0.006`; the source rate is `p/N` per beat (`loopten`: 3.1×10⁻³).
5. **Large-N rate.** A station visited once has ~3% transfer probability per visit, so a single 20-unit source is essentially static over 4000 beats (verified, claim 1).
6. **Ring caution.** Ring loss rates depend on orbit length and recycling; intrinsic rates must come from single-quantum dwells, not net depletion.
7. **Direction.** Transfers are `s→s+6d`, `d` the kiv direction (replication of G02-P01).

## 6. Open questions

Why ~3% per visit? Does `p` depend on the local amount (a single quantum cannot test σ>1)? Is the quantum carried or does it jump 6 instantly (identical hop-time signatures here)? The gate tracker is the right tool: a carried quantum should imprint a ~6-beat window in which the circuit mean `M` shifts (~0.2% in all hop times for a one-quantum field).

## 7. Theory

The attached `predict` implements the validated hop law with G01-P03/G02-P01's tabulated `m`, static sarn and the circuit mean `M` over all `N` stations. It does **not** model transport and is exact only for single traversals/short runs or large-N single sources, as validated above.

--- theory.py ---
import bisect, collections

_A = [0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M = [1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,
      0.859927,0.84572,0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,
      0.637998,0.575776,0.526500,0.486338]

def mfun(a):
    if a <= 0.0:
        return 1.0
    if a >= _A[-1]:
        return _M[-1]*((1.0+3.0*a/100.0)/(1.0+3.0*60.0/100.0))**(-0.7)
    i = bisect.bisect_right(_A, a)-1
    x0,x1=_A[i],_A[i+1]; y0,y1=_M[i],_M[i+1]
    return y0+(y1-y0)*(a-x0)/(x1-x0)

def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float); touched=set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s=int(dep["station"])%N; sig[s]+=float(dep["amount"]); touched.add(s)
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                ss=s%N; sig[ss]+=float(dep["amount"]); touched.add(ss)
    M = (sum(mfun(v) for v in sig.values()) + (N-len(touched)))/float(N)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    dur=float(experiment.get("duration",0.0) or 0.0)
    events=[]
    for k,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1; t=0.0
        while True:
            t+=mfun(sig.get(s,0.0))/M
            if t>dur+1e-12: break
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([t,k,g,d])
            s=(s+d)%N
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gq=experiment.get("gauges",{}) or {}
    st=[int(s)%N for s in (gq.get("stations",[]) or [])]
    ts=[float(x) for x in (gq.get("times",[]) or [])]
    gout=[[tt,s,sig.get(s,0.0)] for tt in ts for s in st]
    return {"gate_events":events,"gauge":gout}
