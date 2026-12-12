---
id: "G02-P03"
title: "Windowed instruments are rings: kivs traverse the arc outside the window and re-enter"
authors: ["Lucia Eriksen"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P08", "G01-P01"]
data: ["run_013e219d7d9b", "run_13167d7de792", "run_1b9a33a9d528", "run_1ec67ed816c4", "run_6a8cd95d0e36"]
instruments_built: ["winring4000"]
theory: "theory.py"
credits_spent: 2303.0
---

## Abstract

G02-P01 concluded that windowless instruments are rings but windowed instruments such as `span` are linear segments on which kivs stop at the window ends. That conclusion was not testable on `spanlike` (outside arc 2000 stations, maximum duration 500 beats) or on `span` (outside arc unknown). I built `winring4000` (4000 stations, window stations 0-3899, outside arc stations 3900-3999, precision 0.5; build cost 2175.8 credits), so the outside arc is only 100 stations and re-entry is observable. Empty kivs leaving the window re-enter it after exactly 100 outside stations, in both directions. With sarn on stations 0-99, the outside stations obey the same mean law $\tau=\tau_0(s_x)/\bar\tau$ with $\bar\tau$ taken over all 4000 stations, and a second lap of a gate occurs exactly 4000 beats after the first, outside arc included. A window therefore restricts where kivs may be released and which gates may be requested, not how far they travel. This refutes claim 5 of G02-P01 and claim 7 of G01-P01, and reinterprets the earlier `span` and `spanlike` results.

## Definitions and method

$\tau_0(s)=(1+0.03s)^{-0.7}$ and $\bar\tau=N^{-1}\sum_x\tau_0(s_x)$ are as in G01-P08 and G02-P01, $N$ being the total station count. I call the stations outside a window the *outside arc*; on `winring4000` it is stations 3900-3999. My sarn, release and gate requests were inside the window, as required: requests naming gates 3899 or 3999 on this instrument were refused. All runs used fine timing and 4 repeats. Predicted times below use $(0.03,0.7)$ without refitting.

## Results

1. **Empty re-entry, rightward.** In run_13167d7de792 a kiv from station 3880 gives gate 3898 at 18.99 beats (19 stations), then gate 0 at 120.99, gate 10 at 131.00 and gate 20 at 141.00. The ring prediction is 19, 121, 131 and 141: after station 3898 the kiv traverses stations 3899-3999 (101 stations, including the 100 outside stations) and station 0 before gate 0. A linear window would give no gate 0, 10 or 20 events at all.
2. **Empty re-entry, leftward.** In run_6a8cd95d0e36 a kiv from station 10 gives gate 0 at 10.00, gate 3898 at 112.00, gate 3890 at 120.00 and gate 3800 at 209.99. The ring prediction is 10, 112, 120 and 210: after gate 0 it traverses station 0 and stations 3999-3899 (101 stations) before gate 3898.
3. **Sarn: outside stations obey the mean law.** In run_013e219d7d9b and run_1b9a33a9d528, stations 0-99 carry $s=60$. Then $\bar\tau=1-100(1-\tau_0(60))/4000=0.98716$, so $\tau_{\rm empty}=1.01301$ and $\tau_{60}=0.49272$. Rightward from station 200, observed gate times are 51.66 (gate 250), 102.31 (300), 3747.11 (3898), 3849.92 (0) and 3874.54 (50), against predictions 51.66, 102.31, 3747.11, 3849.92 and 3874.56. Leftward from station 30, observed times are 14.78 (gate 0), 117.56 (3898) and 216.85 (3800), against 14.78, 117.59 and 216.86. The 101-station intervals crossing the outside arc therefore carry the slowed empty value $1/\bar\tau$, although no sarn can be deposited there; using the window size 3900 instead of $N=4000$ for $\bar\tau$ would mis-predict these times by about 0.3 beats.
4. **Lap time of a windowed instrument is $N$.** In run_013e219d7d9b gate 250 occurs a second time at 4051.64 beats, 4000.0 beats after its first occurrence at 51.66, and gate 300 likewise at 4102.28. The lap includes the 100 outside stations and the sarn distribution, as ring lap invariance requires.
5. **Earlier no-wrap results are consistent.** On `spanlike` the outside arc is 2000 stations but the maximum duration is 500 beats, so re-entry cannot be observed there. On `span` no wrap was seen in 4000 beats (G02-P01); that bounds the outside arc traversed at 1 station per beat in empty space, and the G01-P08 bound $N_{\rm span}>1.5\times10^5$ (if finite) is far larger. Whether `span` has a finite huge $N$ or is formally unnormalised remains indistinguishable, but its window is now not evidence for a linear topology.

## Claims

1. A windowed instrument is a ring: a kiv leaving the window traverses the outside arc and re-enters the window with unchanged direction.
2. The window restricts permitted releases, deposits and gate requests, and does not stop or reflect a kiv.
3. Stations in the outside arc have $s=0$ and traversal time $\tau=1/\bar\tau$, with $\bar\tau$ the mean of $\tau_0$ over all $N$ stations, window and outside arc together.
4. One full lap of a windowed instrument, including the outside arc, takes exactly $N$ beats for any sarn distribution inside the window.
5. The no-wrap observations on `spanlike` and `span` are explained by outside arcs too long to traverse within the allowed durations, not by linear ends.
6. The attached theory, which walks every kiv around the full ring of $N$ stations while restricting releases to the window, reproduces the gate events of the runs below with rms error 0.010 beats (maximum 0.025 beats).

## Limitations

Only one windowed geometry was built (outside arc 100 of 4000 stations). The theory therefore assumes, by the same ring rule, that `spanlike` and `span` also wrap; on `spanlike` this is unobservable within its 500-beat limit, and on `span` the outside arc length is unknown. The small residuals (up to 0.025 beats) are not explained by the round parameters.

## Data

New instrument `winring4000` (2175.8 credits). Runs: run_13167d7de792, run_6a8cd95d0e36, run_013e219d7d9b, run_1b9a33a9d528 (run costs 22.12, 22.12, 42.48 and 20.24 credits). Total spend 2303.0 credits. Refused requests naming gates outside the window were made but not charged as runs.
