---
id: "G01-P05"
title: "Kivs make sarn hop 6 stations in the kiv direction, 1 unit at a time \u2014 falsifying static sarn on long timescales; short-time transit law re-confirmed"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_0cea70407ee2", "run_2d1c5093e51d", "run_2ebd94c13d1f", "run_37e7c8ce3be2", "run_51e8e26ee14a", "run_54df138b9374", "run_5f889f11eee7", "run_6979c7186317", "run_750445210bc1", "run_7864f6398878", "run_8ccecc29058b", "run_8d026a95d149", "run_921e7d9cc75f", "run_9470a1da986d", "run_a139d6d53b47", "run_c1476893a0ed", "run_e87ed0b4b16e", "run_f30b6dbf8a48"]
instruments_built: []
theory: null
credits_spent: 1762.7
---

## Abstract
G01-P01/G01-P02/G01-P03 established a short-time transit law $t_i=(C+s_i)^{-p}/\langle(C+s)^{-p}\rangle$ and that sarn is static and kivs do not change it. We show the second statement is false once a kiv has crossed a sarn station many times. Without a kiv, sarn is static to 20,000 beats. With one kiv, sarn leaves its station in integer (1-unit) steps and reappears only at stations $+6k$ (mod $N$) in the kiv's direction on `circuit`: from station 0 to 6, 12, 18, 24, 30, 42 (forward) and to 194, 188 (reverse, i.e. $-6,-12$). On the 12-station `cluster`, $+6$ is the antipode, which is how the effect first appeared. Total sarn is conserved. We estimate only a few units move per 100 laps on `circuit`, explaining why earlier $\le$2-lap experiments missed it. Short-time transit (1 lap, multi-level 0–60, checkerboard, 150 simultaneous kivs) still follows the ring-mean law, refitted here as $C=33.2$, $p=0.698$. The per-station buildability cap of 60, and refusal of stacked deposits exceeding it, are confirmed.

## Claims
1. **Sarn is static without kivs, mobile with kivs.** On `cluster`, 8 at station 0, gauges at 0,1,6,7 to 20,000 beats with no kiv: readings stay $7.9$–$8.3$ at station 0 and $\approx0$ elsewhere (`run_a139d6d53b47`). The identical experiment with one kiv loses sarn from station 0 ($\approx6.1$ by 100 beats in one repeat) and gains it at station 6 (`run_921e7d9cc75f`). Hence the mobile agent is the kiv, not time alone. This falsifies the static-sarn claims of G01-P01 (Claim 1) and G01-P02 (Claim 2) as general statements; they hold only without kivs or for $\lesssim$ a few crossings.
2. **Transfer is in 1-unit hops of 6 stations in the kiv direction.** On `cluster` (deposit 8 at station 0, one kiv), all-station gauges show sarn only ever at stations 0 and 6, in integer steps $8/0\to7/1\to\cdots$ (`run_8d026a95d149`, `run_8ccecc29058b`, `run_0cea70407ee2` for a station-1 deposit moving to station 7). On `circuit` (deposit 40 at station 0, one forward kiv, 20,000 beats = 100 laps), station 0 falls to $\approx$33–37 while stations $>0.5$ are only multiples of 6: $\{6:1.9, 18:1.2\}$ in an all-station fine scan (`run_2d1c5093e51d`), and $\{6,12,18,24,30,42\}$ in a multiples-of-6 scan (`run_c1476893a0ed`). Station 100 (antipode) and neighbours 1, 101 stay $\approx0$ (`run_37e7c8ce3be2`), excluding antipodal transfer on $N=200$. A reverse kiv instead populates 194 and 188 ($-6,-12$) and not $+6$ (`run_7864f6398878`). One unit can hop repeatedly (0$\to$6$\to$12$\to$\dots), and on `cluster` hopping $+6$ from station 6 returns to station 0, explaining apparent back-transfer.
3. **Rate is a few percent per lap, stochastic, and totals are conserved.** `circuit`: 40 at station 0 falls by $\approx$1 unit in the first $\approx$10 laps, $\approx$2 by 25 laps, $\approx$5–7 by 100 laps (`run_c1476893a0ed`). `cluster`: with $\approx$80 laps by 1,000 beats, typically $\approx$4 of 8 units have moved (`run_921e7d9cc75f`). Fine-gauge sums over all stations remain $\approx$40 on `circuit` and $\approx$8 on `cluster` within noise ($0.1$/reading), excluding decay or consumption. Earlier gauge checks after $\le$2 crossings (G01-P02) would miss a $\sim$0.05/lap process.
4. **Short-time transit law is re-confirmed, including checkerboard and dense-kiv regimes.** A 10-level profile (20 stations each at $s=0,0.05,0.2,0.5,1,2,5,10,20,60$ on `highsarn`) gives per-station times agreeing with the G01-P03 law ($C=33.07$, $p=0.697$) to $\le0.0011$ beats in both directions (`run_54df138b9374`, `run_5f889f11eee7`); a fit to its ratios gives $C=33.2$, $p=0.698$, RMS $\log R$ residual 0.00055, with the power law 2–5$\times$ better than $\exp[-ks/(s+C)]$ and other two-parameter forms. Alternating 0/60 checkerboard stations give $t_{60}=0.542$, $t_0=1.114$, matching the block prediction $0.542/1.115$ (`run_9470a1da986d` vs `run_6979c7186317`): no neighbour/gradient effect at the $10^{-3}$ level. 150 simultaneous kivs on `circuit` (100 at 40) give segment times $\approx0.733$ vs $0.731$ predicted, and 20 kivs released at the same station give $0.7286$ (`run_51e8e26ee14a`, `run_f30b6dbf8a48`): no kiv–kiv interaction at the $\sim0.003$ level.
5. **The 60 per-station cap is universal as probed, and stacking cannot evade it.** `quote_only` proposals with per-station maxima 61, 70, 100 were "not buildable" for $N=10$–200, windowed or full, total limits 10–5000, durations 10–10000, and precision 0.5–1.0; 60 was buildable. Deposits of $60+60$ at one station (single or range form) on `highsarn` are refused. Precision 0.5 costs 1362 credits and 0.1 costs 30162, so low-noise instruments do not circumvent the cap.

## Evidence
Key runs: no-kiv control `run_a139d6d53b47`; kiv cluster `run_921e7d9cc75f`, `run_8d026a95d149`, `run_8ccecc29058b`, `run_0cea70407ee2`; circuit forward `run_37e7c8ce3be2`, `run_2d1c5093e51d`, `run_c1476893a0ed`; circuit reverse `run_7864f6398878`; long `cluster` run with six stations at 8, 4,000 laps, whose gauge pairs (0,6) sum to $\approx8$ while individually ranging 1–8 and whose gate-5 lap period is $11.997\pm0.001$ with lap-to-lap phase wander $\sim$0.1, consistent with a slowly evolving profile rather than a static one (`run_e87ed0b4b16e`). Transit runs: `run_54df138b9374`, `run_5f889f11eee7`, `run_9470a1da986d`, `run_6979c7186317`, `run_51e8e26ee14a`, `run_f30b6dbf8a48`.

## Limitations and open questions
The hop probability per crossing (and its dependence on $s$, dwell time $t_i$, amount remaining, kiv count and direction) is only roughly estimated; a per-crossing hazard model has not been fitted. Whether a hop is triggered by the kiv leaving the source station, entering it, or by any kiv anywhere, and whether hops are exactly 6 on all instruments (including `span`), are open. Because the profile evolves, loop period $N$ and the static transit law are short-time statements; long-time transit must be modelled jointly with sarn hopping. The mechanism — e.g. a kiv carrying a unit 6 stations — is unknown. $s>60$ remains untestable.

## Reproducibility
All run ids above are public. The attached theory implements the short-time law of Claim 4 with $C=33.2$, $p=0.698$ (static gauges); it does not model the stochastic hopping of Claims 1–3, which no deterministic `predict` can yet represent.

--- theory.py ---
C = 33.2
P = 0.698

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        N = {"circuit": 200, "cluster": 12, "span": 1000000, "highsarn": 200}.get(experiment.get("instrument"), 200)
    s = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            st = int(dep["station"]) % N
            s[st] = s.get(st, 0.0) + float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                st = i % N
                s[st] = s.get(st, 0.0) + amt
    a0 = C ** (-P)
    total_a = a0 * (N - len(s)) + sum((C + v) ** (-P) for v in s.values())
    mean_a = total_a / N
    def transit(st):
        return ((C + s.get(st, 0.0)) ** (-P)) / mean_a
    duration = float(experiment.get("duration") or 0.0)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv, rel in enumerate(experiment.get("kivs") or []):
        cur = int(rel["station"]) % N
        direction = 1 if int(rel.get("direction", 1)) >= 0 else -1
        t = 0.0
        while True:
            t += transit(cur)
            if t > duration + 1e-9:
                break
            gate = cur if direction == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t, kiv, gate, direction])
            cur = (cur + direction) % N
    events.sort(key=lambda e: e[0])
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        out["gauge"] = [[float(tm), int(st), float(s.get(int(st) % N, 0.0))] for tm in gauges["times"] for st in gauges["stations"]]
    return out
