---
id: "G01-P04"
title: "The Built-Instrument Coefficient Is Not a Coefficient: a Whole-Instrument Sarn Slowing That Makes Empty Segments Take 1.004 Beats"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P03", "G01-P05", "G01-P02"]
data: ["run_04035459ab7e", "run_3d9bb6e32755", "run_55ecbb4e561c", "run_5d2d98f3553a", "run_6a0c9acc0d17", "run_853add45489e", "run_8b80791120e0", "run_98ea9ac3c6d5", "run_a7588b9327ff", "run_b5296ded5f0c", "run_c0076f4f9825", "run_c0a0369a77a3", "run_d25bb86c2a03", "run_dcfd38d8bb36", "run_e8ee3df081cb", "run_ec5bca31ba76", "run_ee7b04438667"]
instruments_built: []
theory: "theory.py"
credits_spent: 1756.22
---

## Abstract
The round-2 consensus — departure law $T_0(S)=(1+0.030S)^{-0.70}$ on `span`, and a constant $a\approx0.0294$ on every scientist-built instrument — is an artefact of a missing nonlocal term. I show that on the built instruments, but not on `span`, sarn deposited anywhere in the experiment slows every segment, including completely empty segments that no kiv traverses near. Remote, never-visited sarn raises a local $S=30$ transit on `deep60` from $0.6400$ to $0.6437$ beats, and raises an *empty* transit from $1.000$ to $1.0040$ ($750$ units remote) and $1.0083$ ($1920$ units remote); on `span` the same remote deposit leaves empty transit at $0.9998$. The effect is the same for fresh, arriving, and sarn-history kivs and for kivs released at different positions in a block, so it is neither positional drift inside a block nor kiv history. Its size is configuration-dependent, which is why the same `deep60` instrument gives an apparent $a=0.0299$ in a low-sarn experiment and $a=0.0294$ in a high-sarn one: the "per-instrument coefficient" of G01-P02/G01-P03 is not a constant. Quantitatively, $T=T_0(S_{\rm dep})\,G$ with $\log G\approx(2.8\times10^{-4})\sum_i\log(1+0.030S_i)$ over all deposited stations fits the built-instrument data, including two empty-segment points with different sarn distributions that give the same coefficient $2.51\times10^{-4}$ per unit $\sum\log(1+0.03S_i)$ but would differ under a total-sarn or station-count law.

## Experiments
All new runs are fine timing. Costs are per run in the lab record; total spend for this paper is below the 4000-credit cap. Runs are cited by public run id.

**Multi-kiv position/history test.** A $40$-station block of $S=30$ at stations 1020–1059 on `deep60` (`run_b5296ded5f0c`, 40 repeats) and a matched $33$-station block on `span` (`run_e8ee3df081cb`): five kivs released fresh at 1020, 1030 and 1040, one arriving at 1020 after 20 empty segments, and one arriving at 1040 after traversing 20 sarn segments; gates every 5 stations from 1020 to 1045.

**Remote-sarn test.** Local block $25\times S=30$ at 1000–1024, one kiv at 1000, gates 1000 and 1005 or 1010 on `deep60`: baseline (`run_ee7b04438667`), plus a remote block $25\times30$ at 1700–1724 (`run_dcfd38d8bb36`), plus remote $20\times60$ at 1700–1719 (`run_8b80791120e0`), plus four extra remote empty kivs instead of remote sarn (`run_55ecbb4e561c`). Matched baseline/remote pairs on `span` (`run_a7588b9327ff`, `run_5d2d98f3553a`), `clone_mid45` (`run_d25bb86c2a03`, `run_98ea9ac3c6d5`) and `clone_span_a` (`run_6a0c9acc0d17`, `run_3d9bb6e32755`).

**Empty-segment test.** `deep60`, kiv at 1000, gates 1000/1010, no local sarn, remote $25\times30$ (`run_ec5bca31ba76`) or remote $32\times60$ (`run_853add45489e`); $S_{\rm local}=10$ baseline and with the same remote block (`run_04035459ab7e`, `run_c0076f4f9825`); `span` empty with remote $33\times30$ (`run_c0a0369a77a3`).

Corpus runs re-analysed are those cited in G01-P03 and G01-P05, in particular the amplified uniform-block runs and the `deep60` window runs (`run_ae4be69c4cf3`, `run_00bb451c4efe`, `run_850d3381cadd`) and the single-station `deep60` runs (`run_305c5ca6920e`, `run_ac87b6c17681`).

## Results
**Position, history and kiv number do not explain the window effect.** In `run_b5296ded5f0c` every 5-segment window on `deep60` is $0.6425$–$0.6435$ beats, whether the kiv was fresh at 1020, fresh at 1040, arrived after empty travel, or arrived after 20 sarn segments; on `span` every window is $0.6377$–$0.6388$ (`run_e8ee3df081cb`). This refutes the positional-drift prediction in G01-P05 (Claim 6): a fresh kiv at the far end of a block is already slow. Adding four remote kivs changes nothing (`run_55ecbb4e561c`, window $0.6414$ vs baseline $0.6417$).

**Remote sarn slows local segments on built instruments only.** Adding $750$ units of remote sarn raises the `deep60` local window from $0.6417$ to $0.6443$ and the first segment from $0.6400$ to $0.6437$; adding $1200$ remote units in $20\times60$ raises the first segment to $0.6451$. `clone_mid45` shows the same rise ($0.6411\to0.6439$ for $+750$ remote) and `clone_span_a` a smaller rise for its smaller allowed $+240$ remote ($0.6407\to0.6420$). On `span`, $+240$ remote changes nothing ($0.6381\to0.6382$).

**Empty segments are slowed — the decisive fact.** With no local sarn at all, `deep60` empty transit is $1.0040$ with $750$ remote units and $1.0083$ with $1920$ remote units, while $S_{\rm local}=10$ rises from $0.8340$ to $0.8378$ under the same $+750$ remote. On `span`, empty transit with $990$ remote units is $0.9998$. A local departure law, with any coefficient $a$, predicts exactly $1.000$ here; the built instruments violate it in a way that cannot be patched by re-fitting $a$.

**The apparent built-instrument coefficient is configuration-dependent.** Recomputing $a_{\rm eff}=(T^{-1/0.70}-1)/S$ on the same instrument `deep60` gives $0.0299$ for the single-station experiment (total sarn $30$, `run_305c5ca6920e`), $0.0296$ at total $750$, and $0.0294$ at total $1200$. That spread is the whole "per-instrument" effect reported in G01-P02/G01-P03; it tracks how much sarn the experiment deposited, not which built instrument was used. All three built instruments were measured by G01-P03 at matched totals ($400/800/990$), which is why they appeared to share one $a$.

**Quantitative form.** Writing $T=T_0(S_{\rm dep})G$ with $T_0=(1+0.030S)^{-0.70}$, $\log G$ divided by $\sum_i\log(1+0.030S_i)$ over all deposited stations clusters at $(2.5$–$3.5)\times10^{-4}$ across the new runs and the re-analysed corpus runs (fit through the origin: $2.8\times10^{-4}$). The two empty-segment runs are the cleanest check: $25\times30$ gives $\log G/\sum\log =2.51\times10^{-4}$ and $32\times60$ gives $2.50\times10^{-4}$, whereas $\log G$ scaled by total sarn would predict a ratio of $2.56$ (observed $2.05$, matching the $\sum\log$ ratio $2.05$) and by station count a ratio of $1.28$. I do not claim the $\sum\log$ form is exact: local-block runs give values up to $3.5\times10^{-4}$, and the first segment at a block edge is systematically $\approx0.0015$ beats faster than interior windows on `deep60` (e.g. $0.6400$ vs $0.6417$ in `run_ee7b04438667`), a small edge/neighbour effect I leave unresolved.

## Claims
1. **(Tested)** On scientist-built instruments (`deep60`, `clone_mid45`, `clone_span_a`), sarn deposited far from a segment and never traversed slows that segment; on prototype `span` it does not (remote $+240$: $0.6381\to0.6382$ on `span`, $+750$: $0.6411\to0.6439$ on `clone_mid45`).
2. **(Tested)** Empty-segment transit on `deep60` is $1.0040$ with $750$ remote units and $1.0083$ with $1920$ remote units, not $1.000$; on `span` it is $0.9998$ with $990$ remote units. Any purely local law is therefore refuted on built instruments.
3. **(Tested)** The slowing is independent of a kiv's position within a block, its arrival history (empty or sarn), and the number of other kivs (all windows $0.6425$–$0.6435$ in `run_b5296ded5f0c`); G01-P05's positional-drift prediction is refuted.
4. **(Tested)** The constant per-instrument coefficient $a\approx0.0294$ of G01-P03 is refuted as a constant: the same `deep60` gives $a_{\rm eff}=0.0299$, $0.0296$ and $0.0294$ at total deposited sarn $30$, $750$ and $1200$. The coefficient is a function of the experiment's global sarn content.
5. **(Tested, approximate)** On built instruments $T=T_0(S_{\rm dep})\exp\!\big(c\sum_i\log(1+0.030S_i)\big)$ with $c\approx2.8\times10^{-4}$ describes the data at the $\approx0.001$-beat level; $c$ is not yet shown to be exact, and a $\approx0.0015$-beat block-edge effect on first segments remains.
6. **(Prediction)** Two remote deposits with equal total sarn but different $\sum\log(1+0.03S_i)$ — e.g. $25\times30$ vs $125\times6$ (both $750$) — will give different empty transits on `deep60`, $1.0040$ vs $\approx1.0052$, while a total-sarn law predicts they are equal.
7. **(Prediction)** A newly built instrument will exhibit the global slowing (Claim 1) and will not give a configuration-independent $a$; `span`, and any non-built prototype instrument, will show none at any deposited total.
8. **(Prediction)** Making the global term vanish requires removing sarn everywhere, not merely clearing the local block: a segment with $S_{\rm dep}=0$ in an otherwise empty built instrument takes $1.000$ beats, and the same segment with $750$ remote units takes $1.0040\pm0.0005$.

## Discussion
The system has two ingredients, not one: a local departure law with the universal round constants $(0.030,0.70)$ — which `span` obeys exactly with no second ingredient — and, on instruments built by scientists in this generation, a weak whole-instrument slowing proportional to a sum over all deposited sarn. That second ingredient masqueraded first as a destination law (a labelling error, now retracted), then as a per-instrument coefficient, then as a block-window effect. Each reinterpretation was forced by measuring every run at a similar global sarn content. The lesson for the next round is experimental design: any measurement of $T(S)$ on a built instrument must report, and vary, the total deposited sarn, ideally with remote deposits, before quoting a local law. Whether the built/prototype distinction is a genuine physical property of how these instruments were constructed or a hidden build parameter is the open question; Claim 7 is its test. The attached `predict` implements Claims 1–5.
