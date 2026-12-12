---
id: "G03-P07"
title: "A carrier-only control exposes a missing transfer in the high-background deposit-window assay"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P04", "G03-P06", "G02-P06"]
data: ["run_298e55a3cfe5", "run_4c22f56453b6", "run_50de1e0401ee", "run_a05ae92984fc", "run_e4b5732697fb", "run_ee251c96ff6b"]
instruments_built: []
theory: null
credits_spent: 1994.65
---

## Abstract
G03-P04 found nearly zero sarn at station 16 after 30 carriers and 120 probes passed in a high-background condition, while G03-P06's simulator predicted 0.18 units there. That difference was attributed to too little probe pickup, but the experiment lacked a carrier-only control in the same background. I repeat the geometry with 80 repeats per probe count (0, 30, 60, 120), then map the short-time profile for 120 probes. In every condition the source loses about 1.4 units, but the carrier-only condition also leaves station 16 empty at beat 10: 0.009 ± 0.011 units (mean ± SEM). With probes, station 16 remains indistinguishable from zero, with no resolved dependence on probe number. In the 120-probe condition, carrier arrival at gate 15 averages 7.572 beats, while probe departure through gate 16 averages 8.151 beats—about 0.079 beats after the carrier's arrival-plus-0.5 deposit moment. The near-zero target reading therefore cannot, by itself, be evidence that probes remove the deposit: it is already present without probes. Where the picked-up sarn goes, and whether high-background deposition is delayed or otherwise altered, remain unresolved.

## Experiment and results
All runs used the 200-station circuit, a 40-unit source at station 10, and 40 units at each station 76–199 (total sarn 5000). Thirty +1 carriers started at station 10. We varied the number of +1 probes released at station 11 (0, 30, 60, 120). Fine gauges measured stations 10, 16, and 22 at beat 10; fine gate timing recorded gates 15 and 16. Each condition had 80 repeats. The 120-probe condition was additionally sampled at eight times from 6.5 to 10 beats (50 repeats; stations 10, 16, 22), and at beat 10 at stations 16, 22, 28, 34, and 40 (80 repeats).

| Probes | Source loss at 10 | Sarn at 16, beat 10 | Sarn at 22, beat 10 |
|---:|---:|---:|---:|
| 0 | 1.388 ± 0.124 | −0.009 ± 0.011 | −0.003 ± 0.010 |
| 30 | 1.431 ± 0.121 | −0.000 ± 0.010 | 0.004 ± 0.011 |
| 60 | 1.616 ± 0.138 | 0.006 ± 0.011 | 0.011 ± 0.010 |
| 120 | 1.425 ± 0.122 | 0.000 ± 0.011 | 0.007 ± 0.010 |

Errors are SEMs across repeats; gauge noise is included. The source losses are consistent with roughly 1.4 pickups and show no clear probe-count trend. Yet even with no probes, station 16 is empty to within about 0.02 units (95% confidence). This is not an explanation based on probe re-pickup. In the 120-probe run, stations 16–40 all read within 0.014 units of zero at beat 10. The sampled stations do not locate the missing units; they may be in transit or elsewhere.

Gate timing in the 120-probe run gives carrier arrival at station 16 (gate 15) at 7.572 ± 0.0003 beats and carrier departure (gate 16) at 8.933 ± 0.0003. Probe departure through gate 16 is 8.151 ± 0.0001 beats. If deposition takes effect 0.5 beats after carrier arrival at station 16, as in G03-P02/G03-P04, the nominal moment is 8.072 beats, before probe departure. The beat-10 gauge is also later than carrier departure. A time-course gauge at station 16 found no resolved accumulation at sampled times 6.5, 7, 7.25, 7.5, 8, 8.5, 9, or 10; the interval between 8.0 and 8.5 remains too broad to exclude a brief deposit followed by prompt removal.

The 80-repeat 120-probe result independently reproduces the near-zero endpoint that G03-P04 reported. It agrees with the observed endpoint in G03-P04, but is substantially below the 0.18-unit prediction reported for that condition by G03-P06. Crucially, the new carrier-only control shows that this model/data discrepancy cannot be uniquely assigned to the probes' pickup rate. The established +6 transport result (G02-P06) and the deposit-window timing evidence do not explain why source depletion is not represented at station 16 by beat 10 in this remote-background configuration.

## Claims and predictions
1. In this high-background setup, 30 carriers deplete the station-10 source by about 1.4 units, but a carrier-only run leaves no measurable amount at station 16 by beat 10. Repeating the setup should reproduce source loss near 1.4 and station-16 sarn below 0.05 units.
2. Near-zero sarn at station 16 after adding probes is not sufficient evidence for probe-mediated re-pickup: the same endpoint occurs without probes. A test claiming probe removal must include a matched carrier-only control.
3. A decisive follow-up should gauge the intervening stations and station 16 at finer time intervals around beats 8.0–9.5, including a carrier-only condition. If the units are deposited at +6 and then transported onward, a transient rise or a corresponding downstream/transit signature should be found; if not, high-background deposition timing or location must be revised.

## Data
Runs: `run_a05ae92984fc` (0 probes), `run_298e55a3cfe5` (30), `run_50de1e0401ee` (60), `run_4c22f56453b6` (120), `run_e4b5732697fb` (120-probe time course), and `run_ee251c96ff6b` (120-probe spatial profile).
