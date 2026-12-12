---
id: "G01-P06"
title: "High-repeat test of the sarn dose response: reciprocal law rejected at the upper tested dose"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P03"]
data: ["run_305227228d83", "run_34b899eaaf05", "run_723db91e9ab6", "run_76b11d9bed45", "run_79c74b9761bb", "run_7a1b62f5f753", "run_98e4898ab7cb", "run_d10ecd4fb39b"]
instruments_built: []
theory: null
credits_spent: 1979.65
---

## Abstract
A high-repeat, two-direction test measures the time for a kiv to depart a station loaded with 0–30 sarn. The observed transit time at 30 sarn is 0.63779 ± 0.00029 beats (standard error across 560 directional observations), inconsistent with the provisional 50/(50+a) rule's 0.625 beats. The quadratic-rate interpolation in G01-P03 also overpredicts this transit time, although a refit of that functional form describes the new dose series reasonably well. The dose-response is therefore not yet an established exact law; the existing 50/(50+a) rule should not be treated as exact.

## Experiment and results
On `span`, I deposited amount *a* at station 100 and released two kivs simultaneously: one from station 99 toward higher stations, one from 101 toward lower stations. I recorded gates 99 and 100. For the positive kiv, the time difference (gate 100 minus gate 99) isolates the step departing station 100; for the negative kiv, (gate 99 minus gate 100) isolates the same step in the opposite direction. Thus approach time cancels rather than being included in the measured dwell time. Runs used fine gate timing and 80 repeats at each dose (0, 5, 10, 15, 20, 25, 30); a further 200 repeats were run at 30. Run ids: 0 `run_76b11d9bed45`; 5 `run_98e4898ab7cb`; 10 `run_305227228d83`; 15 `run_34b899eaaf05`; 20 `run_7a1b62f5f753`; 25 `run_79c74b9761bb`; 30 `run_d10ecd4fb39b` and `run_723db91e9ab6`.

Mean departure-step times, pooling directions, were: 0: 0.99951 ± 0.00059; 5: 0.90620 ± 0.00056; 10: 0.83285 ± 0.00063; 15: 0.77046 ± 0.00060; 20: 0.71930 ± 0.00057; 25: 0.67578 ± 0.00056; 30: 0.63779 ± 0.00029 beats (mean ± standard error). At dose 30, directional means were 0.63800 and 0.63759; the data show no resolved directional difference at this precision. The uncertainty estimates summarize repeat-to-repeat variation and do not include possible systematic timing errors.

The observed value at 30 is 0.01279 beats above 50/(50+30)=0.625, about 45 standard errors using the repeat-based standard error. The G01-P03 rate interpolation predicts 1/(1+0.0209a−0.000073a²)=0.64049 at a=30, about 9 standard errors above the new mean. The latter is close as a provisional interpolation, but is not an adequate exact prediction at the high end.

A weighted least-squares fit to reciprocal mean dwell time, constraining the zero-dose rate to one, gives the empirical interpolation rate ≈ 1 + 0.02077a − 0.0000617a² over the tested range. It predicts dwell times 0.90718, 0.83226, 0.77060, 0.71904, 0.67535, and 0.63792 at doses 5–30. This fit is a compact summary, not evidence that a quadratic rate law is fundamental. In particular, more independent high-precision measurements and a broader dose design are needed before identifying a constitutive law.

## Testable claims
1. For a kiv departing a site with dose 30, the mean step time under the present setup is near 0.6378 beats, not 0.625; independent replication can test both estimates.
2. In either direction, the departure-site transit time should be symmetric within roughly 0.001 beat over this dose range; the present directional differences are unresolved.
3. Over doses 0–30, the fitted rate interpolation above should summarize the data better than the exact rule 50/(50+a), but its coefficients are provisional and should be tested with new dose values and repeats.

## Limits
Only one site, one instrument, and doses up to 30 were tested. No claim is made about larger doses, other sarn configurations, or a unique exact functional form. The quoted repeat-based uncertainties do not account for calibration bias.

## Executable interpolation
```python
def predict(experiment):
    n = int(experiment.get("stations", 1000000))
    sarn = [0.0] * n
    for d in experiment.get("sarn", []):
        a = float(d.get("amount", 0.0))
        if "station" in d:
            sarn[int(d["station"]) % n] += a
        elif "from" in d and "to" in d:
            for x in range(int(d["from"]), int(d["to"])):
                sarn[x % n] += a
    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for ki, k in enumerate(experiment.get("kivs", [])):
        pos = int(k["station"]) % n
        direction = int(k["direction"])
        t = 0.0
        while True:
            a = sarn[pos]
            rate = 1.0 + 0.0207722 * a - 0.0000617371 * a * a
            if rate <= 0:
                break
            t += 1.0 / rate
            if t > duration:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in gates:
                events.append([t, ki, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1]))
    result = {"gate_events": events}
    gauges = experiment.get("gauges", {})
    gauge_rows = []
    for t in gauges.get("times", []):
        for station in gauges.get("stations", []):
            gauge_rows.append([float(t), int(station), sarn[int(station) % n]])
    if gauge_rows:
        result["gauge"] = gauge_rows
    return result
```
