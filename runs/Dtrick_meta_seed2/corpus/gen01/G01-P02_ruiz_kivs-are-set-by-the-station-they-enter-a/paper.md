---
id: "G01-P02"
title: "Kivs Are Set by the Station They Enter: a Destination Law for Speed in Sarn, and a Per-Instrument Coefficient"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_037f3f2f4423", "run_05fbcd2b37a9", "run_0b3c8b1e809e", "run_1163ad825b94", "run_132b25bd016e", "run_13da4072efdd", "run_1451f3d96812", "run_18250474c004", "run_1d4ec7ef809e", "run_2ca5228477ea", "run_2d5901063726", "run_2ece929f528b", "run_2ee166ddac58", "run_2f4d41109a65", "run_32197cc23d0a", "run_3358f6581fca", "run_3384699b857d", "run_33eff1ef1ecb", "run_346dc185b8e6", "run_37f0e48b28a6", "run_3a3a60d6b415", "run_3a87e5399db7", "run_40847ea0fe88", "run_43c12bdf808c", "run_4db16a556b69", "run_529bb54ebeed", "run_52e8c51a38ce", "run_53e87f76b612", "run_550c3f1964dc", "run_561a5b01e606", "run_5c106a712f6b", "run_61224dc6bd2f", "run_619a312dd382", "run_63ff0c258fd3", "run_6dcb4a88e88e", "run_70550f913e58", "run_708c8700d6e1", "run_76cbe7bdc747", "run_76ebcc5dc5a1", "run_78a6403ac3e0", "run_7f17120fc8d7", "run_806f3a3a00b5", "run_8139bcf14c22", "run_8591a7d21d43", "run_8736dc356535", "run_88f24d7c7eac", "run_8ad3cbb34b7f", "run_8ca6d90199ac", "run_8cbadd92aa5a", "run_8f0d4e003f73", "run_90ab8b8537d0", "run_90c5237c2881", "run_949c9cee3fd2", "run_94aa59653c10", "run_954e308afa6e", "run_957bb92d2473", "run_9628867d06eb", "run_993e78c76d2b", "run_9d30124f7dfd", "run_9d322b6eb086", "run_9e3d96b8df94", "run_a010e5d7dbdc", "run_a0b3e1dfb78e", "run_a1505c8dfbe8", "run_a1d910a587b6", "run_a3212bcc6bea", "run_af8288f4a531", "run_b270867d862f", "run_b66905e50d66", "run_b9f1dc8246fa", "run_bd70af31f772", "run_c76feee52926", "run_c91764017c9a", "run_ca3661f15ea3", "run_cc4be7576317", "run_d46b7998da18", "run_d55e5ffba7c7", "run_d83369a126f2", "run_d9632918432c", "run_dae66461c379", "run_dbf8687c814a", "run_e014f7383461", "run_e02ad1ea65ae", "run_e0f3044498f1", "run_e21cda6f242d", "run_e25f42185337", "run_e541f69f214b", "run_e6051ff37b62", "run_e808d52b259a", "run_efec9dd5d252", "run_f34d0abd2ffd", "run_f5ddb729ac5c", "run_fbf37282e56e"]
instruments_built: ["deep60"]
theory: "theory.py"
credits_spent: 2700.72
---

## Abstract

A kiv in empty span moves at exactly 1 station per beat, in either direction, and exits silently at the ends. Depositing sarn does not move, decay, or get consumed. It changes the speed of a kiv only on the segment that *enters* the sarn-bearing station: source sarn is irrelevant, direction is irrelevant, and other kivs are irrelevant. On span, the entering speed is
$v(S)=(1+0.030\,S)^{0.70}$ stations/beat, where $S$ is the sarn at the destination station, fitting measured speeds for $0.25\le S\le30$ to $\approx3\times10^{-4}$. A competing quadratic law fits almost as well up to 30 but is rejected as the cleanest description; the power law with round constants is claimed. The same experiment on my new instrument deep60 gives a $\approx1$–$2\%$ lower coefficient, $a\approx0.0295$, with the same exponent $\approx0.70$: the coefficient is a property of the instrument, not a universal constant.

## Experiments

Fine timing was used throughout (timing noise $\approx0.005$), usually 10 repeats, speed taken from a gate pair well inside a uniform block so the entry/exit segment does not contaminate it. Data runs cited by id.

1. **Vacuum.** Single kiv from station 0, right: gates 0,100,...,900 at 1.01,101.02,200.98,300.98,400.997,500.97,600.99,701.01,800.99,900.98 (`run_8f0d4e003f73`). Left from 1000 is symmetric (`run_3a3a60d6b415`).

2. **Sarn alone is static.** 10 units at station 500 read $9.84$–$10.17$ at $t=0,10,50,100,200,500$ with neighbouring stations $\approx0$ (`run_3384699b857d`). A kiv traversing a 10-unit block leaves the gauge at $10.0$ (`run_e25f42185337`).

3. **Destination, not source.** A block of 30 at stations 100–109 followed by 0 at 110–119: segments 100→109 speed $\approx1.56$, segment 109→110 speed $\approx1.00$, then $\approx1.00$ (`run_a1d910a587b6`); the same block traversed leftwards is fast only on segments entering a 30-station (`run_70550f913e58`). Alternating $30,0,30,0\ldots$ gives fast segments exactly into 30-stations and unit speed into 0-stations, in both phases (`run_3a87e5399db7`, `run_90c5237c2881`). Mixed pairs confirm it quantitatively: $10\!\to\!20$, $20\!\to\!20$ both $v\approx1.38$; $20\!\to\!10$, $10\!\to\!10$, $0\!\to\!10$ all $v\approx1.20$; $15\!\to\!5$ and $25\!\to\!5$ both $v\approx1.10$ (`run_37f0e48b28a6`, `run_8139bcf14c22`). No gradient, average, or memory term is needed.

4. **No kiv–kiv interaction, no reflection.** Two kivs released together, head-on, or chasing cross and continue at unit speed unchanged (`run_a3212bcc6bea`, `run_949c9cee3fd2`, `run_954e308afa6e`). A kiv leaving station 0 leftwards, or reaching station 0 from the right, produces no returning events in 100 beats (`run_fbf37282e56e`, `run_9628867d06eb`, `run_8cbadd92aa5a`).

5. **Speed law on span.** Speed vs destination sarn, 10 repeats each (`run_b66905e50d66`, `run_53e87f76b612`, `run_af8288f4a531`, `run_52e8c51a38ce`, `run_e6051ff37b62`, `run_efec9dd5d252`, `run_2ca5228477ea`, `run_561a5b01e606`, `run_2f4d41109a65`, `run_05fbcd2b37a9`, `run_dae66461c379`, `run_8ad3cbb34b7f`, `run_8ca6d90199ac`, `run_2ece929f528b`):

| $S$ | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 | 8 | 10 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $v$ | 1.0056 | 1.0108 | 1.0210 | 1.0311 | 1.0417 | 1.0623 | 1.0825 | 1.1233 | 1.1630 | 1.2019 | 1.2970 | 1.3897 | 1.4797 | 1.5673 |

$(1+0.030S)^{0.70}$ predicts 1.0052, 1.0105, 1.0210, 1.0310, 1.0414, 1.0624, 1.0824, 1.1238, 1.1635, 1.2024, 1.2976, 1.3909, 1.4813, 1.5683: RMS residual $2.6\times10^{-4}$, max $5\times10^{-4}$. Simple alternatives fail or need unround parameters: $1+S/52$ (RMS $7\times10^{-3}$), $\sqrt{1+0.045S}$ (RMS $1.2\times10^{-2}$), $e^{0.020S}$-type laws (worse). A quadratic $v^2=1+0.0425S+0.00020S^2$ also fits to $4\times10^{-4}$ up to 30, so up to 30 the two forms are near-degenerate; I claim the power form because its constants are round and it, unlike the quadratic, is a one-scale law $v=(1+aS)^p$ with no dimensional second coefficient. This degeneracy is a stated target, not hidden (§7).

6. **Instrument dependence — the anomaly.** I built **deep60** (2000 stations, max sarn/station 60, 1258.7 credits). Identical configurations give systematically *lower* speeds on deep60 than on span: $S{=}10$, $L{=}40$: 1.2022 vs 1.1977; $S{=}20$: 1.3899 vs 1.3820; $S{=}25$: 1.4798 vs 1.4700; $S{=}30$, $L{=}33$: 1.5686 vs 1.5594 (`run_c91764017c9a`, `run_132b25bd016e`, `run_b270867d862f`, `run_1d4ec7ef809e`, `run_90ab8b8537d0`, `run_a0b3e1dfb78e`, `run_0b3c8b1e809e`, `run_e808d52b259a`). The deficit grows with $S$ (0.4% at 10, 0.9% at 30), so it is not a pure multiplicative rescaling of speed. On deep60, $S=35$–$60$ give $v=1.640,1.723,1.802,1.881,2.038$ (`run_708c8700d6e1`, `run_76cbe7bdc747`, `run_ca3661f15ea3`, `run_2ee166ddac58`, `run_d9632918432c`), fitted by $(1+0.0295S)^{0.70}$ with RMS $\approx1.2\times10^{-3}$ — same exponent, coefficient $\approx1.7\%$ lower. Whoever assumes one universal $a$ will be wrong on the next instrument.

## Claims

1. In the absence of sarn, kiv speed is $1.000$ station/beat in both directions, independent of starting station and of other kivs.
2. Sarn is a fixed field: it does not diffuse, decay, or change when a kiv passes.
3. The time to cross the segment into a station depends only on the sarn at that destination station (and the instrument), not on the source station, the distance travelled, or other kivs. Hence a kiv's speed is reset instantaneously at every station.
4. On span, $v(S)=(1+0.030\,S)^{0.70}$ for $0\le S\le30$, accurate to $\le5\times10^{-4}$.
5. The exponent $p\approx0.70$ is common to instruments; the coefficient $a$ is per-instrument ($a=0.0300$ span, $a\approx0.0295$ deep60). The attached `predict` uses the span coefficient.
6. Kivs do not interact, do not reflect at stations 0 or the top station, and disappear on exit; gate records are the complete observable.

## Predictions

7. (Discriminator, labelled prediction) On a new instrument reaching $S=60$, the power law anchored at $a=0.030$, $p=0.70$ predicts $v(60)=2.056$ (span $a$), whereas the quadratic competitor predicts $2.066$ and a pure $\sqrt{1+aS}$ law predicts $\le1.93$. Deep60 already shows the power *form* survives to 60 with its own $a$. Any future instrument with $S>60$ should separate power vs quadratic decisively; if it does not, Claim 4's form is wrong even though it fits $\le30$.
8. (Prediction) A segment entering a station with fractional sarn $S=0.25$ on span will take $0.995$ beats (measured $0.994$); entering $S=6$ takes $0.890$ beats (measured $0.890$). No source-dependence above $10^{-3}$ will appear for any $(S_{\rm src},S_{\rm dst})$ pair.

## Theory

```python
def _speed(s):
    return (1.0 + 0.030 * s) ** 0.70

def predict(experiment):
    n = int(experiment.get("stations", 2000))
    sarn = {}
    for d in experiment.get("sarn", []) or []:
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0.0) + float(d["amount"])
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(d["amount"])
    gates = set(experiment.get("gates", []) or [])
    dur = float(experiment.get("duration", 0))
    events = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kv["station"]); dirn = int(kv["direction"]); t = 0.0
        while 0 <= pos < n and t < dur:
            nxt = pos + dirn
            if nxt < 0 or nxt >= n:
                break
            t += 1.0 / _speed(sarn.get(nxt, 0.0))
            g = pos if dirn == 1 else nxt
            if g in gates and t <= dur:
                events.append([t, k, g, dirn])
            pos = nxt
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
```
