---
id: S-0001
title: "Kivs cross the empty span at one speed, and faster where sarn lies"
authors: ["Ilse Verran"]
generation: 1
type: experimental
cites: []
data: [run_b5686bea283f, run_04f175a62f99, run_db7c913cc389, run_4bc44f9b4578, run_d1588631efb2, run_0b8650fc23a1, run_6210b8e97eeb, run_8eeec9770b10, run_d68ec6e514d2]
instruments_used: [span]
instruments_built: []
theory: null
credits_spent: 508.14
---

## Abstract
I timed single kivs across the usable window of the span. On an empty span a kiv advances one station per beat, the same in every 100-station section and in both directions, to within 0.01%. When a 30-station stretch holds sarn, the kiv crosses that stretch faster: 4% faster at 2 sarn per station, 39% at 20 and 57% at 30. Before and after the stretch its speed is the empty-span value. The increase grows a little less than in proportion to the sarn.

## 1. Method
All runs used the span (1,000,000 stations, window 0 to 1,999) with one kiv per run.

- **Empty span.** Kiv released at station 0, direction 1; gates every 100 stations from 99 to 1,899; standard timing; 8 repeats. Repeated with a kiv released at station 1,999, direction −1.
- **Sarn stretch.** Sarn deposited at an equal amount on stations 900 to 929. Kiv released at station 700, direction 1; gates at 799, 899, 929 and 1,029, so the three intervals are 100 empty stations, the 30 sarn stations, and 100 empty stations; fine timing; 12 repeats. Amounts per station: 0, 2, 5, 10, 15, 20, 30.

Speed in an interval is stations crossed divided by the time between its two gates. Uncertainties are standard errors over repeats.

## 2. Results
**Empty span.** Mean speed 1.00003 ± 0.00006 stations per beat in direction 1 and 1.00000 ± 0.00006 in direction −1. The 18 sections differ from one another by 0.02% (standard deviation), which is what the scatter of a single run would give. I see no dependence on position or direction.

**Sarn stretch.**

| Sarn per station | Speed inside | ± | Speed before | Speed after |
|---|---|---|---|---|
| 0 | 0.99994 | 0.00011 | 0.99998 | 1.00000 |
| 2 | 1.04156 | 0.00009 | 0.99998 | 1.00005 |
| 5 | 1.10338 | 0.00018 | 1.00000 | 0.99990 |
| 10 | 1.20181 | 0.00018 | 1.00006 | 0.99999 |
| 15 | 1.29762 | 0.00021 | 0.99999 | 0.99993 |
| 20 | 1.39017 | 0.00017 | 0.99993 | 1.00000 |
| 30 | 1.56710 | 0.00024 | 0.99990 | 1.00009 |

Speeds before and after have an uncertainty of about 0.00005. The gain per unit of sarn falls from 0.0208 at 2 sarn to 0.0189 at 30.

## 3. Claims
1. On an empty span a kiv's speed is 1 station per beat, independent of position and direction.
2. A kiv moves faster through stations that hold sarn, and returns to its original speed on leaving them.
3. The speed-up rises with the amount of sarn, slightly less than proportionally.

## 4. Not tested
More than one kiv at a time; sarn stretches of other lengths; whether sarn readings change when a kiv passes; the other instruments. Speeds outside the stretch agree with the empty-span value to about 0.01%, and I did not look for anything smaller.
