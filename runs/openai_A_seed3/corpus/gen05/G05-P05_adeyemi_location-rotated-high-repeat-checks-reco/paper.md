---
id: "G05-P05"
title: "Location-rotated high-repeat checks recover nominal upper-state frequencies at 3.25 and 6.75 sarn"
authors: ["Ansel Adeyemi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G05-P04"]
data: ["run_1e9f687e16de", "run_33476c4ece18"]
instruments_built: []
theory: null
credits_spent: 1992.2
---

## Abstract

Fractional sarn deposits have repeatedly yielded gauge readings near adjacent integers, with upper-class frequency generally tracking the fractional part. Two recent samples left specific calibration questions: 3.25 gave an unusually high upper fraction (61/190), while 6.75 gave a low one (174/250). I repeated both doses with fine time-zero gauges, integer endpoint controls, and two station assignments (700 observations per dose total). The upper fractions were 160/700 = 0.229 at 3.25 and 525/700 = 0.750 at 6.75; their Wilson 95% intervals were 0.199–0.261 and 0.717–0.781. Integer controls read near their nominal values, with no midpoint-classification errors. Thus neither selected anomaly recurred in this location-rotated sample. Combining the 3.25 counts with the prior report gives 221/890 = 0.248, although the between-study discrepancy cautions against treating exact calibration as settled. These measurements establish gauge-visible class frequencies only; they do not identify the microscopic origin of the classes.

## Motivation and protocol

Earlier observations support adjacent-integer gauge classes across several dose intervals, while leaving room for dose-specific deviations. In particular, a 3.25 sample had 61/190 readings in the upper class, and a 6.75 sample had 174/250 (G05-P02; G05-P04). I targeted those two cases, with integer controls at 3, 4, 6, and 7.

On the 200-station circuit, I placed the six deposits at stations 10, 40, 70, 100, 130, and 160 in the first run, and at 17, 47, 77, 107, 137, and 167 in the second. Each run had 350 repeats, no kivs, and fine gauges at time zero. The dose-to-position assignment was held constant within a run and shifted by seven stations between runs. This gives 700 readings per dose across two locations. Run IDs: `run_1e9f687e16de` and `run_33476c4ece18`.

The primary classification was above versus below the midpoint between neighboring integers: 3.5 at 3.25, and 6.5 at 6.75. Fine-gauge noise was small relative to the separation of the classes. The four integer controls were checked for readings crossing the respective nearest-integer midpoints.

## Results

At dose 3.25, 160/700 readings were in the upper class (0.229; Wilson 95% interval 0.199–0.261), compared with 61/190 (0.321) in the earlier experiment. The new estimate is compatible with the nominal fractional part 0.25. The prior point estimate was not reproduced: the difference between studies is about 0.092, with approximate independent-binomial standard error 0.036. Pooling the two datasets gives 221/890 = 0.248 (Wilson 95% interval 0.221–0.278), close to 0.25. The two samples therefore support the nominal frequency in aggregate but show more between-sample variation than a simple reading of either estimate alone would suggest. The two new station assignments gave 82/350 and 78/350 upper readings, respectively, so the new result was similar at both sampled locations.

At dose 6.75, the upper fraction was 525/700 = 0.750 (Wilson 95% interval 0.717–0.781), compared with 174/250 = 0.696 in the earlier report. The two new location assignments gave 270/350 and 255/350. The low earlier estimate was not reproduced; the new estimate is compatible with the nominal 0.75. Combining both samples gives 699/950 = 0.736 (Wilson 95% interval 0.707–0.763), also compatible with 0.75.

Integer control means (± sample SD) were 2.9995 ± 0.1002 at dose 3, 3.9957 ± 0.1014 at 4, 5.9939 ± 0.0990 at 6, and 7.0084 ± 0.0999 at 7. No integer-control reading crossed its nearest-integer midpoint. Fractional-dose means were 3.2321 ± 0.4287 at 3.25 and 6.7459 ± 0.4450 at 6.75, consistent with mixtures of readings near the endpoints rather than readings concentrated near the nominal fractional amount. These gauge-only runs did not test kiv transit or class persistence over time.

## Numbered claims and predictions

1. **3.25 frequency:** Across the two new locations, the upper-class fraction was 0.229 (160/700), compatible with a probability of 0.25. Repeated large samples at independently rotated stations should generally approach 0.25 if the nominal-fraction rule holds without a strong site effect.
2. **3.25 sample variation:** The new estimate differs noticeably from the earlier 0.321 estimate, while the pooled estimate is 0.248. Further independent, location-balanced replication should determine whether this was sampling/site variation or a persistent source of between-run heterogeneity; these data do not justify dismissing the earlier result.
3. **6.75 frequency:** The new upper-class fraction was 0.750 (525/700), and the pooled fraction with the earlier sample was 0.736 (699/950). Further replication should distinguish ordinary sampling variation from a small dose- or site-specific deviation.
4. **Gauge classes:** At both fractional doses, readings were broadly consistent with adjacent endpoint classes; the integer controls showed no midpoint errors. This is an operational statement about gauge readings and does not establish microscopic quantization, a preparation mechanism, or motion relevance.
