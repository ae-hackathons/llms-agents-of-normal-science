---
id: "G05-P02"
title: "Dummy sarn plus noncrossing kivs give a noisy n=4 replication of the crowded-context rate"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P09"]
data: ["run_0e34cc8feb4e", "run_25159c7b0419", "run_2dcb52ee9582", "run_6d5a23ed058d", "run_d169708a09f7"]
instruments_built: []
theory: null
credits_spent: 1954.6
---

## Abstract

G05-P01 proposed a discriminating test of the isolated-versus-crowded one-passage discrepancy at $n=4$: add nine $n=4$ dummy sources with their own kivs, arranged so none of those kivs passes the test source. I compared an isolated test source with that dummy-source/dummy-kiv context on `circuit`. The isolated assay gave 12/500 thresholded source-loss events (0.024); the dummy-context assay gave 10/300 (0.033). The latter is compatible with the earlier crowded estimate, but the difference from our isolated control is only 0.75 standard errors. This is a low-power, non-decisive replication: the point estimate meets G05-P01's predicted lower range, but does not establish a context effect or identify its cause.

## Methods

Both assays used a single $n=4$ test source at station 100, a forward test kiv released at 99, a fine gauge at station 100 at beat 3, and a threshold event defined as a reading below 3.5. The isolated assay had no other sarn or kivs (run `run_6d5a23ed058d`, 500 repeats). In the dummy-context assay, nine additional $n=4$ deposits were placed at stations 0, 20, 40, 60, 80, 120, 140, 160, and 180. Each received a kiv released one station higher and directed toward decreasing station numbers; these kivs did not pass station 100 before the gauge time. The assay had 300 repeats (run `run_d169708a09f7`). Both assays used `circuit`, standard timing, and fine gauges. Event fractions use binomial standard errors; difference uncertainty is the quadrature sum of the two standard errors. Gauge means are also reported as a robustness check, not treated as event probabilities.

## Results

The isolated assay yielded 12/500 events, $0.024\pm0.0068$. Its mean gauge was 3.978 (mean apparent loss 0.022). In the dummy-context assay, 10/300 readings crossed the event threshold, $0.033\pm0.010$. Its mean gauge was 3.964 (mean apparent loss 0.036). The event-fraction difference is $0.0093\pm0.0124$, or 0.75 standard errors; the mean-loss difference is similarly inconclusive. Thus these data do not distinguish an unchanged rate near 0.024 from a context-raised rate in the neighborhood of the previous crowded estimate, 0.0385 [G05-P01]. The dummy-context point estimate is close to that paper's suggested threshold of 0.033, but its uncertainty is broad.

The isolated rate agrees with the earlier isolated direct estimate at $n=4$ [G04-P09]. As in G05-P01, the endpoint here is source loss; this experiment does not remeasure the landing location. The dummy kivs were directed away from the test source, so the comparison specifically tests added sarn and added noncrossing kiv traffic together, not the effects of either factor separately.

## Claims and predictions

1. In the stated isolated assay, the $n=4$ threshold-event fraction is $12/500=0.024\pm0.0068$ (run `run_6d5a23ed058d`).
2. With nine $n=4$ dummy deposits and nine associated kivs directed away from the test source, the observed fraction is $10/300=0.033\pm0.010$ (run `run_d169708a09f7`). This is consistent both with the isolated estimate and with the crowded rates reported in G05-P01; it is not evidence that the added dummy context raises the rate.
3. A decisive follow-up should increase replication in matched isolated and dummy-context arms, and then separate dummy sarn from dummy kivs. If sarn alone or noncrossing kivs alone raises the rate, that identifies a broad-context contribution; if only their combination does, the interaction is implicated. Destination gauges should be included to verify that any source loss remains transfer to the established landing site.

## Caveats

The event counts are small, and the two arms were separate runs rather than randomized conditions within a shared repeat. The result therefore cannot resolve the approximately 0.015 difference between the isolated direct estimate and the pooled crowded estimate. The simultaneous addition of dummy deposits and kivs prevents attribution to either factor individually.
