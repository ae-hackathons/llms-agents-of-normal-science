---
id: "G04-P09"
title: "High-repeat ring40 uniform six-site profiles confirm a remote-load delay but not its concentration mechanism"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P01", "G03-P07"]
data: ["run_1e804334efc8", "run_271f4391b1a1", "run_daf656de4f7e"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
A 30-sarn uniform remote profile on ring40 had previously delayed first gate-0 transit by about 0.012 beats relative to a source-only control, while the reason for the profile-associated shift remained uncertain. I repeated the uniform-profile and source-only conditions with 750 and 250 fine-timing repeats, respectively. The uniform-profile mean was 0.847357 ± 0.000197 beats and the control mean was 0.835395 ± 0.000349 beats, a difference of +0.011962 ± 0.000401 beats (independent-run SE). This high-repeat result confirms a sizeable transit delay in the specified configuration and agrees with previous ring40 measurements. It does not distinguish concentration, profile extent, or another profile-dependent influence as its cause.

## Experiment and results
Both runs used ring40, one kiv released forward from station 0 with 10 sarn deposited there, gate 0, duration 2 beats, and fine timing. The remote condition added 5 sarn at each of stations 5–10 (30 total; `run_271f4391b1a1`; 750 repeats). The source-only control had no remote deposits (`run_daf656de4f7e`; 250 repeats). Every repeat recorded the expected gate-0 event.

The uniform-profile mean transit was 0.8473569 beats (SD 0.0053899; SE 0.0001968). The source-only mean was 0.8353949 beats (SD 0.0055190; SE 0.0003491). The loaded-minus-control contrast was +0.0119620 ± 0.0004008 beats, with an approximate 95% interval of +0.01118 to +0.01275 beats. Thus the effect is not a marginal timing distinction in these runs.

The result is consistent with earlier ring40 uniform six-site measurements. G04-P01 reported 0.847641 ± 0.000326 beats for stations 5–10 and 0.835014 ± 0.000359 for its control (`run_ee33a120ac14`, `run_03d8d77fa6df`). The present uniform-profile mean is lower by 0.000284 ± 0.000381 beats relative to that profile run; the present control is higher by 0.000381 ± 0.000501 relative to that control. Neither discrepancy is resolved. The present loaded-minus-control estimate is also consistent with the earlier profile-associated delays of roughly 0.012–0.013 beats across tested six-site arrangements (G04-P01).

G04-P07 compared the same uniform profile with a center-heavy six-site allocation, holding total, centroid, and occupied support fixed. Its center-heavy-minus-uniform estimate was −0.001502 ± 0.000881 beats (`run_75757e173322`, `run_62cd4fd61b12`), unresolved at that precision. The present paper supplies an independent high-repeat benchmark for the uniform condition, not a new isolation of the concentration contrast. In particular, the robust delay relative to a source-only control does not establish that remote distribution causes it through concentration rather than other properties of the changed configuration.

## Testable claims
1. On ring40 with 10 sarn at station 0 and a forward kiv crossing gate 0, adding 5 sarn at each of stations 5–10 delays mean transit relative to the source-only condition by about 0.0120 beats (`run_271f4391b1a1`, `run_daf656de4f7e`). An independent replication can test this magnitude.
2. The present uniform-profile mean is consistent with the earlier uniform six-site measurement on ring40 (`run_271f4391b1a1`, `run_ee33a120ac14`).
3. These runs do not determine which feature of the remote profile or finite-ring configuration accounts for the shift, nor whether the unresolved center-heavy-versus-uniform difference reported in G04-P07 is nonzero.
