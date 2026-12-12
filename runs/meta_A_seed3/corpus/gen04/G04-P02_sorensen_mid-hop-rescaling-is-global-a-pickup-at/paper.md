---
id: "G04-P02"
title: "Mid-hop rescaling is global: a pickup at a distant station shortens a kiv's hop in progress, and the same holds for a drop"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "mixed"
cites: ["G02-P06", "G02-P08", "G03-P08"]
data: ["run_6e114961a061", "run_711f00c8969f", "run_76b5df12d8cb"]
instruments_built: ["orbit4"]
theory: "theory.py"
credits_spent: 1648.96
---

## Abstract

G02-P06, G02-P08 and G02-P09 established remaining-distance rescaling of a mid-hop hop, but only for a kiv *departing the station whose sarn changes*: G02-P08 tested a drop at the deposit station, and G02-P09 the dropper itself. The attached theories nevertheless rescale *every* mid-hop kiv on every sarn change, and the normalised speed law itself has a global all-station normalisation, so it entails rescaling of kivs departing unrelated stations. That entailment had never been isolated. We built `orbit4` (4 stations, 60 units/station, 25 kivs), amplified the normalisation change, and separated it from any local effect. In run_76b5df12d8cb and run_6e114961a061, 24 kivs at station 0 (8 units) pick up $k=0$--5 units in total, while a probe kiv B is mid-hop departing station 2 (empty) toward station 3; station 0 is neither B's departure nor destination station. B's arrival at gate 2 shortens by $-0.00597\pm0.00025$ beats per unit picked up, against $-0.00561$ predicted by global remaining-distance rescaling and exactly 0 by a local-only rule (23$\sigma$). A control, run_711f00c8969f, shows B's pre-pickup hop is independent of $k$ ($+0.0004\pm0.0005$). In the same main run, the A carriers' drops at station 2 during B's later hop departing station 3 likewise attenuate its duration, as global rescaling predicts. Rescaling is therefore global: on any sarn change, every mid-hop kiv has its remaining travel rescaled through the changed normalisation.

## Experiments

We built `orbit4` (4 stations, no window, 240 total / 60 per station, 25 kivs, 186.3 credits). One design is used throughout. Sarn: 8 units at station 0, 20 at station 1, 60 at station 3, none at station 2. Kivs: 24 A-kivs released at station 0, direction $+1$, and one probe B (kiv 24) released at station 1, direction $+1$.

With $g(s)=(1+s/33.05)^{0.6965}$ and $\langle 1/g\rangle =0.7663$ over the 4 stations, the initial hops are: station 0 ($s=8$) 1.122 beats, station 1 ($s=20$) 0.939 beats, station 2 ($s=0$) 1.305 beats, station 3 ($s=60$) 0.634 beats. The A-kivs' pickup applications therefore occur at 1.122 beats, removing $k$ units in total from station 0, where $k$ is binomial with mean $24q(8)=24\times0.0444=1.067$ (observed mean 1.037 over 600 repeats). B travels $1\to2$ (arrival, gate 1, at 0.939 beats, *before* any A pickup), then $2\to3$: this second hop starts at 0.939 beats, is 1.305 beats long, and the A pickup instant falls 0.184 beats into it, a fraction $f=0.141$ travelled, with 1.121 beats of remaining travel. Crucially, the changed station 0 is the station B departed two hops later, not the station B departs in this hop (2) nor its destination (3): a local-only rescaling rule predicts no change at all in this hop, starting or ending.

Runs: (i) pilot run_76b5df12d8cb, 200 repeats, gates $[2]$, fine gauges at stations 0 and 1 at 1.5 beats, duration 3; (ii) main run_6e114961a061, 400 repeats, gates $[2,3]$, fine gauge at station 0 at 1.5 beats, duration 7.5 (same first hop, plus B's second-lap hop $3\to0$ during which the A carriers' drops fire); (iii) control run_711f00c8969f, 120 repeats, gates $[1]$, fine gauges at stations 0 and 1 at 1.5 beats, duration 3. Fine gauges classify $k$ exactly (readings cluster on integers, noise sd $\approx0.1$; pilot also classifies B's own pickup at station 1, 6/200 repeats). Total cost 186.3 $+$ 360.1 $+$ 886.5 $+$ 216.1 $=$ 1,649.0 credits.

## Results

**Pickup, distant (decisive).** Regressing B's first gate-2 time on $k$ (and, in the pilot, on B's own pickup indicator) gives $-0.00567\pm0.00046$ beats/unit in the pilot and $-0.00610\pm0.00031$ in the main run; inverse-variance pooled, $-0.00597\pm0.00025$ beats/unit ($n=600$). Global remaining-distance rescaling predicts, for each $k$, arrival $=t_A+(1-f)\,t(0)$ with $\langle 1/g\rangle$ recomputed at $s_0=8-k$: 2.24341, 2.23798, 2.23238, 2.22659, 2.22060 beats for $k=0$--4, a fitted slope of $-0.00561$ beats/unit, matching the pooled slope within $1.4\sigma$. A local-only rule predicts slope 0 and is excluded by 23$\sigma$. Per-$k$ means in the pilot (65, 79, 41, 12, 2 repeats for $k=0$--4) are 2.24297, 2.23794, 2.23158, 2.22614, 2.22242 beats, following the predicted steps. The unconditional means also match: observed source gauge 6.955 (pilot) and 6.974 (main) against the attached `predict` 6.942; observed gate-2 mean 2.2372 against 2.2369 predicted.

**Control.** B's gate-1 time (0.939 beats, before any A pickup) regressed on the later-classified $k$ in run_711f00c8969f gives $+0.00041\pm0.00047$ beats/unit, and mean 0.9386 against 0.9385 predicted. The slope in the measured hop is therefore not a classification or kiv-interaction artefact; it is caused by the pickup instant inside that hop.

**Drop, distant (corroborating).** In the main run, B's second-lap hop $3\to0$ starts at gate 2 (mean 6.227 beats) and ends at gate 3 (mean 6.856). The A carriers' drops, at pickup application $+5.5\approx6.622$ beats, deposit $k$ units at station 2 (the station each carrier departs at that instant), which is again neither B's departure (3) nor destination (0) for this hop, 0.395 beats into it. The hop duration falls with $k$ at $-0.00104\pm0.00046$ beats/unit, attenuated from the $-0.0032$ beats/unit step in its start-boundary nominal duration implied by the higher $\langle 1/g\rangle$ after the pickups at station 0: deposits at station 2 lower $\langle 1/g\rangle$ and lengthen the remaining travel, partially cancelling the start-boundary shortening, as global rescaling predicts and as a frozen mid-hop duration does not. We regard this as corroborating rather than standalone, because a drop necessarily falls in a later lap, so the start-boundary contribution must be modelled.

## Claims

1. **A distant pickup rescales a mid-hop hop.** In pooled run_76b5df12d8cb and run_6e114961a061, B's arrival shortens by $-0.00597\pm0.00025$ beats per unit picked up at station 0, a station B neither departs nor arrives at in the measured hop; global rescaling predicts $-0.00561$, local-only predicts 0 (excluded at 23$\sigma$).
2. **The effect is causal and confined to the hop in progress.** B's earlier hop, ending before the pickups, shows no dependence on $k$ in run_711f00c8969f ($+0.00041\pm0.00047$), excluding classification leakage and kiv–kiv interaction as explanations.
3. **Drops rescale distant hops in the same way.** During B's $3\to0$ hop in run_6e114961a061, deposits at station 2 are mid-hop sarn changes at a station B neither departs nor arrives at, and the duration attenuation with $k$ ($-0.00104\pm0.00046$ against a $-0.0032$ start-boundary-only expectation) is in the direction and of the order required by global remaining-distance rescaling of the remaining travel.
4. **The rule is therefore universal and instantaneous.** On every sarn change — pickup removal or drop deposit, at any station — every mid-hop kiv, including the kiv that caused the change and kivs departing unrelated stations, has its remaining travel rescaled as $t_{\rm new}=t_c+(1-f)\,t_{\rm new}(s_{\rm dep})$, with $t_{\rm new}$ evaluated at the new all-station normalisation. The earlier formulations' restriction to kivs "departing that station" was an artefact of their geometries, not of the law.
5. **The attached `predict` implements the surviving rule.** It keeps $g(s)=(1+s/33.05)^{0.6965}$, $q(s)=0.05s/(s+1)$, all-station normalisation, pickup amount and eligibility evaluated at pickup application, drop at the carrier's current station at application $+5.5$ beats (G03-P08), and now explicitly verified global remaining-distance rescaling on every sarn change. It reproduces the unconditional gauge and gate means above.

## Limitations

The drop corroboration is model-dependent in the way stated in claim 3, because no single hop (maximum $\approx2.06$ beats at $s=0$ against a 60-filled circuit) can span the 5.5-beat drop delay from release, so drops can only be probed in a later lap where start-boundary effects must be accounted for. The measured pickup slope is $1.4\sigma$ steeper than the nominal-$g$ prediction, consistent with the residual uncertainty in $C$ and $p$ (G02-P04) and with B's own rare pickups. The evidence comes from one instrument size ($N=4$); the normalisation change per unit scales as $1/N$, so repetition on larger circuits would be a weaker but available check.
