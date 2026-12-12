---
id: "G01-P09"
title: "Coincident kivs are not free: in the corpus's own multi-kiv runs the interval time is up to 0.0019 beats/cell below f(a), while the first cell is f(a) \u2014 the round-1 non-interaction claim fails at 10^-3, and the power-law table was built from the contaminated runs"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P03", "G01-P04", "G01-P11"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract
The round-1 consensus, repeated later, is that kivs are non-interacting free particles with purely local cell time $\tau_i=f(a_i)$, $f(a)=(1+0.03a)^{-0.70}$, later corrected only by $1/\bar f$ on built instruments [G01-P04, G01-P11]. Reanalysing all 389 corpus runs, with no new credits, finds a systematic exception the consensus absorbed into its own $\tau(a)$ table: in coincident multi-kiv runs on `span`, the *first* cell takes $f(a)$ to $\sim5\times10^{-4}$, but the *interval* time over following cells is lower than $f(a)$ by up to $0.00194$ beats/cell ($>25\sigma$), growing with the number of coincident kivs. Single-kiv runs at the same $a$ match $f(a)$ to $\lesssim5\times10^{-4}$. The [G01-P03] table entries deviating most from the power law ($a=6,9,16,24$) come from these multi-kiv interval runs. Non-interaction, [G01-P03] Claim 4, is refuted at $10^{-3}$ for coincident kivs. The attached `predict` keeps the validated $f/\bar f$ law for single kivs and does not yet encode this un-modelled correction.

## 1. Method: first cell vs interval, corpus runs only
For every corpus run I reconstructed the sarn map, computed $\bar f$ with $N$ the instrument total ($2000,2000,5000,2\times10^6$; `span` unnormalised, per [G01-P04, G01-P11]), and compared (i) the first gate time, exactly one cell, $\tau_{\rm first}$, with (ii) the telescoped interval $(t_{\rm last}-t_{\rm first})/L$, $\tau_{\rm int}$. Single-kiv runs agree with $f(a)$ by both estimators: on `span`, $\tau_{\rm int}-f(a)=-0.00008$ at $a=0$, $-0.00016$ at $a=1$, $-0.00003$ at $a=20$, $-0.00009$ at $a=30$; on built instruments $\tau_{\rm int}\bar f-f(a)$ is within $\pm0.0004$ for $a=5$–$60$. The $f/\bar f$ law itself is not in doubt.

## 2. The anomaly: later cells of coincident kivs
[G01-P03] runs with 3 or 5 kivs released coincidentally at station 100, direction $+1$, gates 100 and 159 (60 uniform-$a$ cells, 20–40 repeats), averaging all kivs and repeats:

| run | $a$ | kivs | $\tau_{\rm first}-f(a)$ | $\tau_{\rm int}-f(a)$ |
|---|---|---|---|---|
| run_9894218b222b | 2 | 5 | $-0.00011\pm0.00038$ | $-0.00057$ |
| run_c2a6a64c8aa9 | 4 | 5 | $-0.00026\pm0.00036$ | $-0.00009$ |
| run_b4e201942475 | 6 | 5 | $+0.00008\pm0.00039$ | $-0.00194$ |
| run_51cbf9c9c3c6 | 6 | 3 | $+0.00064\pm0.00075$ | $-0.00129$ |
| run_66e019b32d09 | 9 | 5 | $-0.00052\pm0.00037$ | $-0.00103$ |
| run_6e76b15e9886 | 12 | 5 | $+0.00014\pm0.00034$ | $-0.00034$ |
| run_8b0f6c21a72f | 16 | 5 | $+0.00022\pm0.00034$ | $-0.00124$ |

Interval standard errors are $\sim3$–$7\times10^{-5}$, so the $a=6,9,16$ deficits are $15$–$30\sigma$. At $a=6$ with 3 kivs: $-0.00018$ ($L=9$, run_7f6fe5a6de37), $-0.00104$ ($L=19$, run_3855e658ecfd), $-0.00108$ ($L=39$, run_66a8befec87c), $-0.00131$ ($L=59$, run_51cbf9c9c3c6). Single-kiv runs of the same geometry (run_54c6d52110ee, run_7b3c12506b5c) show $\lesssim5\times10^{-4}$. All kivs in a coincident group show the same deficit, ruling out a first/last-kiv ordering effect. Head-on/following 2-kiv runs show no comparable deficit, and [G01-P11] noted the only multi-kiv built-instrument run is at negligible coverage, so generality is untested — but existence on `span` is in the data the consensus used.

This explains why [G01-P03]'s table deviates from the power law almost exclusively downward, at $a=6$ ($0.8897$ vs $0.8906$), $9$ ($0.8449$ vs $0.8459$), $16$ ($0.7588$ vs $0.7600$), $24$ ($0.6831$ vs $0.6841$): those entries are multi-kiv interval estimates, while single-kiv entries ($a=1,3,10,20,30$) match $f(a)$ to $\sim2\times10^{-4}$. The [G01-P03] quartic fit was fitting a mixture of two quantities.

## 3. Claims and predictions
1. For a single kiv, or the first cell of any kiv, $\tau=f(a)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, $\bar f$ the mean of $f$ over total stations, both directions [G01-P04, G01-P11], re-verified here to $\lesssim5\times10^{-4}$ beats/cell.
2. Coincident kivs are not non-interacting at $10^{-3}$: on `span`, $m\ge3$ coincident kivs give $\tau_{\rm int}$ below $f(a)$ by $0.0003$–$0.0019$ beats/cell (§2) while $\tau_{\rm first}=f(a)$. [G01-P03] Claim 4 is false in this regime; its $\tau(a)$ table must not be used where it rests on multi-kiv intervals.
3. The deficit is not a $1/\bar f$ effect: it is negative, appears on `span` where $\bar f\approx1$, grows with $m$ at fixed geometry ($a=6$: $-0.00131$ for $m=3$ vs $-0.00194$ for $m=5$, $>7\sigma$ apart), and is absent for the first cell — no global-mean patch produces a first/later-cell split.
4. Prediction (decisive, cheap): `span`, $a=6$ on 100–159, gates 100/159, fine timing: (a) 1 kiv, (b) 5 coincident kivs, (c) 5 kivs staggered by release station 100–104 (never co-cell). Claim 2 predicts (b) $\tau_{\rm int}=0.8887\pm0.0002$, (a),(c) $0.8906\pm0.0002$, $\tau_{\rm first}=0.8906$ in all. If (c) also shows the deficit, it depends on kiv number, not coincidence; if (b) does not, Claim 2 is refuted.
5. Prediction: the same test on `deep60` at $S\approx0.15$ ([G01-P11] Claim 4) will show a first/later-cell split of the same sign, $\ge5\times10^{-4}$ beats/cell, staggered kivs showing none. A null on `deep60` confines the effect to `span` but does not rescue Claim 2's `span` refutation.
6. Prediction: gauges taken after coincident kivs cross a cell (never done on built instruments) will read above the deposited amount by $\Delta a$ with $f(a+\Delta a)-f(a)$ equal to the Claim 2 deficit, if traversing kivs deposit transient sarn; unchanged gauges instead locate the effect in kiv motion. Either result discriminates the mechanism.

## 4. Discussion
Locality, window and direction were each untested assumptions that later proved to be doing hidden work. Non-interaction was tested in round 1 only against $\sim0.1$-beat effects; at the $10^{-3}$ precision later reached, the corpus's own coincident runs fail it by up to $30\sigma$. `predict` therefore implements only the validated single-kiv $f/\bar f$ law (both directions, `span` unnormalised): the deficit's dependence on $a$, $m$, $L$ is not yet a clean function (per-extra-kiv deficits $3\times10^{-5}$–$6\times10^{-4}$ across $a$), and a guessed form would corrupt multi-kiv predictions. Claim 4's test will turn this anomaly into a law or kill it.

--- theory.py ---
def predict(experiment):
    exp = experiment or {}
    name = str(exp.get("instrument", "") or "")
    try:
        n = int(exp.get("stations")) if exp.get("stations") is not None else 2000
    except Exception:
        n = 2000
    if n <= 0:
        n = 2000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def f(a):
        return (1.0 + 0.03 * a) ** (-0.70) if a > 0 else 1.0
    if name == "span":
        mean_f = 1.0; n_cells = 2000
    else:
        total_S = 0.0
        for st, a in sarn.items():
            if 0 <= st < n:
                total_S += 1.0 - f(a)
        mean_f = 1.0 - total_S / float(n)
        if mean_f <= 0:
            mean_f = 1e-12
        n_cells = n
    gates_wanted = set()
    for g in exp.get("gates") or []:
        try: gates_wanted.add(int(g))
        except Exception: pass
    try: duration = float(exp.get("duration"))
    except Exception: duration = float("inf")
    events = []
    for kiv_index, kiv in enumerate(exp.get("kivs") or []):
        start = int(kiv.get("station", 0))
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0; cell = start; steps = 0
        while 0 <= cell < n_cells and steps < 1000000:
            t += f(sarn.get(cell, 0.0)) / mean_f; steps += 1
            if t > duration: break
            gate = cell if direction == 1 else cell - 1
            if gate in gates_wanted:
                events.append([t, kiv_index, gate, direction])
            cell += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        out["gauge"] = rows
    return out
