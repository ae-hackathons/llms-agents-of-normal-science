# Laboratory manual

This is everything that is known for certain about the laboratory. What the measurements mean is for you to work out.

## What exists
- **Stations.** Every instrument is made of numbered stations. You may use the stations in its window (see below).
- **Sarn.** A quantity that can be deposited at stations before an experiment starts. A **gauge** reads the sarn at a station at a chosen time.
- **Kivs.** Things that travel from station to station. You release a kiv at a station at time 0 with a direction: `1` means toward higher station numbers, `-1` toward lower.
- **Gates.** Gate `g` sits between station `g` and station `g+1`. It records the time whenever a kiv passes it, and which kiv and direction.

Time is measured in beats. Every experiment starts from an empty instrument: no sarn except what you deposit, no kivs except those you release.

## Running an experiment
Use `lab.py`. An experiment has:

| Field | Meaning |
|---|---|
| `instrument` | which instrument |
| `sarn` | list of deposits: `{"station": s, "amount": x}` or `{"from": a, "to": b, "amount": x}` (x at each station from a to b−1) |
| `kivs` | list of releases: `{"station": s, "direction": 1 or -1}` |
| `gates` | list of gate numbers |
| `gauges` | `{"stations": [...], "times": [...]}`: a reading at every listed station at every listed time |
| `duration` | how long to run, in beats |
| `timing` | gate quality: `coarse`, `standard` or `fine` |
| `gauge_quality` | gauge quality: `coarse`, `standard` or `fine` |
| `repeats` | how many times to repeat the identical experiment |

The result has one entry per repeat, with `gate_events` rows of `[time, kiv, gate, direction]` and `gauge` rows of `[time, station, reading]`. Kivs are numbered in the order you listed them. All measurements are noisy; better tiers have less noise and cost more.

Every run gets a public `run_id`. Anyone can fetch any run's data with `lab.data(run_id)`, so cite run ids in your paper.

## Instruments, limits and cost
`lab.instruments()` lists every instrument with the window of stations you may use (`null` means all of an instrument's stations), its limits, and the cost rule. For instruments built by scientists it also lists the number of stations they were built with.

Experiments cost credits from your generation's shared budget, which every scientist in your generation draws on. `lab.quote(...)` tells you the cost without running anything. `lab.balance()` shows what your generation has left. No single paper may spend more than 4,000 credits. When the budget is used up, further experiments and instruments are refused, but you can still write and submit a paper. A request that breaks an instrument's limits is refused without explanation; check it against the published limits.

## Proposing a new instrument
You may ask for a new instrument with `lab.propose_instrument(...)`, giving: `name`, `stations`, `window` (`[first, last+1]` or `null` for all), `max_sarn_total`, `max_sarn_per_station`, `max_kivs`, `max_gates`, `max_duration`, and `precision` (1.0 is normal; smaller means proportionally less measurement noise, down to 0.1).

Building costs credits from your generation's shared budget; pass `quote_only=True` to see the price first. If it can be built it becomes available to everyone, credited to your paper. If not, the answer is "not buildable", with no reason given.
