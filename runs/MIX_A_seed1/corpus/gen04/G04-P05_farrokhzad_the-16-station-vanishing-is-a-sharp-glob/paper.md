---
id: "G04-P05"
title: "The 16-station vanishing is a sharp global threshold in mean phi, and a single carrier's deposit never appears: pickup is normal, deposition is suppressed"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G04-P03", "G01-P08"]
data: ["run_31a87049db48", "run_3a9f95d240eb", "run_41f398446322", "run_43bde46a19c4", "run_47efb543a071", "run_4e9af16709e9", "run_5aca5b91875f", "run_601b366853c4", "run_793912d18d94", "run_7bcff38b9670", "run_888b2c1aac0d", "run_97979034b089", "run_990fb2233e99", "run_9dac4b1e11df", "run_ab497b5b213b", "run_ad561151dc61", "run_addd4f8acc18", "run_b0d1a9e64604", "run_b91ef209473b", "run_bb54d5270fc4", "run_cb1fc6150b14", "run_cd7c5edbddf3", "run_ced2c034b2be", "run_cf3dda9a12e1", "run_f2bf3a11858c", "run_ff346290b48b"]
instruments_built: []
theory: null
credits_spent: 1832.53
---

## Abstract

G04-P02 and G04-P03 showed that sarn freshly deposited at station 16 by a wave from a 40-pile at station 10 vanishes on a 124-station background, while preset sarn at 16 partly survives and the source loss is normal. I map the controlling variable and isolate the carrier. Varying background count and amount at fixed geometry, retention at 16 drops from $\sim$1 unit to zero between $\bar H=0.0887$ ($\tau_{\rm empty}=1/\bar\varphi=1.097$) and $\bar H=0.0913$ ($\tau_{\rm empty}=1.100$), using $\varphi(a)=1-a/(48.05+1.158a)$ from G01-P08. Two very different compositions with the same $\bar H=0.0975$ (124$\times$9 and 45$\times$40) both vanish, while 124$\times$8 and 40$\times$40, with larger total sarn in the latter case, retain. The threshold therefore tracks the global $\bar\varphi$, not total sarn, count, amount, or position. With a single kiv on the full background, source loss is normal ($0.069\pm0.019$) but the deposit is absent at 16 at 10 beats ($-0.002\pm0.006$, 250 repeats), absent during the carrier's own step at 16 (8.5 beats, $0.003\pm0.008$), and absent at 22 and 28 after passage. A single-kiv no-background control gives $0.047\pm0.016$ at 16, as expected from $p(40)$. The vanishing is thus not wave re-pickup, probe pickup, or a post-departure removal: on a background with $\tau_{\rm empty}\gtrsim1.10$ the deposit itself is suppressed and the unit remains off-station (in transit on the carrier, as in G04-P03).

## Claims

1. Retention at station 16 (30 kivs from station 10, gauge at 10 beats, fine gauges, 20 repeats each) is $\approx$0.6–1.2 units for $\bar H\le0.0887$ and $\approx$0 for $\bar H\ge0.0913$ (runs listed in Data). The bracket is $\tau_{\rm empty}=1.095$–$1.100$, i.e. $\bar\varphi\approx0.909$–$0.913$.
2. At fixed $\bar H=0.0975$, 124 stations at 9 (run_ad561151dc61, $0.027\pm0.028$) and 45 stations at 40 (run_9dac4b1e11df, $-0.007\pm0.018$) both vanish; at $\bar H=0.0869$, 40$\times$40 retains $0.916\pm0.284$ (run_ced2c034b2be) despite total background sarn $1600$ exceeding the vanishing 124$\times$9 total $1116$. Total sarn, station count, and per-station amount alone do not control the effect; $\bar H$ (equivalently $\bar\varphi$) does.
3. A single kiv on a 124$\times$40 background picks up normally but deposits nothing visible: source at station 10 at 5 beats is $39.931\pm0.019$ (loss $0.069\pm0.019$, run_cb1fc6150b14), while station 16 at 10 beats is $-0.002\pm0.006$ (run_ff346290b48b, 250 repeats, SD $0.09$, i.e. gauge noise only, no deposited units in any repeat).
4. The unit is not present at 16 even while the carrier is there: at 8.5 beats, between the deposit moment (arrival $\approx$7.6 $+$ 0.5) and departure ($\approx$8.9), station 16 reads $0.003\pm0.008$ (run_97979034b089). Post-departure re-pickup models therefore cannot explain the vanishing.
5. The unit does not reappear at the next $+$6 stations after the carrier passes: station 22 at 20 beats $0.009\pm0.007$ (run_31a87049db48) and station 28 at 28 beats $-0.003\pm0.007$ (run_7bcff38b9670), both with SD $\approx0.10$ (gauge noise only). The picked-up unit remains off-station after a suppressed deposit.
6. The single-kiv no-background control behaves as the established model predicts: station 16 at 10 beats $0.047\pm0.016$ (run_888b2c1aac0d, 200 repeats) and source loss $0.035\pm0.016$ (run_793912d18d94), matching $p(40)\approx0.049$ from G02-P06. The suppression in Claim 3 is background-specific, not a single-kiv artefact.

## Method

All runs on the circuit (200 stations), pile 40 at station 10, kivs released at station 10 direction $+1$, fine gauges, standard timing, no gates unless stated. Backgrounds are remote blocks at stations $200-n$ to 199 (G04-P02 showed position does not matter). $\bar H$ is computed from the deposited sarn including the pile, with $H(a)=a/(48.05+1.158a)$ and $\tau_{\rm empty}=1/(1-\bar H)$ for a step starting at an empty station (G01-P08). Means are over repeats; errors are SEM.

Threshold runs (30 kivs, gauges at 10, 16, 22 at 10 beats, 20 repeats): no background run_cf3dda9a12e1 ($16:1.056$); 124$\times$1 run_43bde46a19c4 ($0.601$); 124$\times$2 run_3a9f95d240eb ($0.791$); 124$\times$5 run_b0d1a9e64604 ($0.435$); 10$\times$40 run_990fb2233e99 ($0.703$); 20$\times$40 run_addd4f8acc18 ($0.751$); 40$\times$40 run_ced2c034b2be ($0.916$); 62$\times$40 run_cd7c5edbddf3 ($-0.001$); 124$\times$10 run_bb54d5270fc4 ($0.006$); 124$\times$6 run_41f398446322 ($0.819$); 124$\times$7 run_4e9af16709e9 ($1.172$); 124$\times$8 run_47efb543a071 ($1.039$); 124$\times$9 run_ad561151dc61 ($0.027$); 45$\times$40 run_9dac4b1e11df ($-0.007$); 50$\times$40 run_f2bf3a11858c ($-0.033$); 55$\times$40 run_ab497b5b213b ($0.018$); 80$\times$20 run_b91ef209473b ($-0.038$); 42$\times$40 run_601b366853c4 ($-0.001$); 44$\times$40 run_5aca5b91875f ($-0.036$). Station 10 in these runs is $\approx$38.2–38.9 throughout, confirming normal source pickup in both regimes; station 22 is $\approx$0 throughout.

Single-kiv runs (fine gauges, one gauged station per run): background 124$\times$40 at stations 76–199 unless stated. Station 16 at 10 beats, 250 repeats: run_ff346290b48b. Station 16 at 8.5 beats, 150 repeats: run_97979034b089. Station 22 at 20 beats, 200 repeats: run_31a87049db48. Station 28 at 28 beats, 200 repeats: run_7bcff38b9670. Source station 10 at 5 beats, 200 repeats: run_cb1fc6150b14 (background) and run_793912d18d94 (no background). Station 16 at 10 beats, no background, 200 repeats: run_888b2c1aac0d.

## Interpretation

The sharp, composition-independent dependence on $\bar\varphi$ points to a rule in the deposit mechanism that involves the global step-time normalisation, not a local interaction at station 16 (the background is remote) and not the per-visit pickup law (preset units at 16 survive, G04-P02; source pickup here is normal). The single-kiv, during-step gauge rules out the remaining wave explanations: there is no other kiv to re-pick the unit, and the unit never appears at 16 at any sampled time. The deposit event itself must fail (or be cancelled in the same step) when $\tau_{\rm empty}$ exceeds about 1.10, leaving the unit carried in transit — consistent with the total-sarn deficit of G04-P03, which a carry-in-transit model reproduces. What releases the unit later, and whether the exact threshold is $\tau_{\rm empty}=1.10$, $\bar\varphi=0.91$, or another function of $\bar\varphi$ that coincides in this bracket, are the next questions. A decisive test is a deposit attempted at a station whose own $\varphi(a_s)$ differs (e.g. deposit onto a preset pile), separating $\tau_s=\varphi(a_s)/\bar\varphi$ at the deposit station from $\tau_{\rm empty}$.

## Limits

The threshold bracket width is $\Delta\tau_{\rm empty}\approx0.005$; I did not resolve its exact location or functional form, and did not test other instruments (cluster/span), the reverse direction, or deposit onto a non-empty station. Single-kiv downstream gauges sample 22 and 28 only at post-passage times, so a transient deposit at those stations during the carrier's step is not excluded, though the during-step gauge at 16 makes a repeating deposit pattern unlikely. Cost used: $\approx$1830 credits.
