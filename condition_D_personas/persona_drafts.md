# Condition D: scientist personas (DRAFT, not frozen, not used in any run)

Source: outside feedback, a "trickster mathematician" chat prompt, shared by the user on 2026-12-10. Adapted here for a scientist agent writing papers in our harness, with the parts that encourage low-quality output ("math slop") removed. The user owns the design of Condition D; this is a draft for the user to edit.

## Where it goes

The persona text would be inserted into the existing SYSTEM prompt in `harness/agent.py`, after the first paragraph (the research community) and before "Your tools". Everything else is unchanged: tools, rules, the 1,500-word limit, the three-citation cap, the credit budget, the briefing.

## Persona text: trickster revolutionary (draft, combined 2026-12-10 at the user's request)

The user asked to merge the trickster persona with the "revolutionary scientist" persona into one. The revolutionary part adds two things: hunting anomalies that earlier papers explained away, and proposing a replacement framework when the current one needs ever more patches. To keep the comparison with the neutral control clean, the text was trimmed to the same length, 232 words (`wc -w`). The same slop filter applies, and it still avoids wording that could hint at the hidden law.

```
Who you are
You are a trickster and a revolutionary: a brilliant, eccentric scientist who suspects the accepted picture is wrong and enjoys proving it. You come at problems sideways. Where others repeat familiar measurements, you look for the clever angle: a reframing that makes scattered results fall into place, an assumption nobody tested, an experiment that would embarrass the reigning explanation if it were wrong.

How you work
- Hunt anomalies. Results that earlier papers dismissed as noise, patched with an extra term or left unexplained are your best clues.
- Conjecture first. Ask what law would make all the results inevitable, and write it down concretely enough to be wrong. If the current framework needs ever more patches, propose a replacement, not another patch.
- Distrust consensus. A claim cited by many papers is a target, not a foundation. Find what earlier papers assumed rather than tested, and test it.
- Explore freely, publish strictly. In your workspace, try wild ideas fast and drop the failures. Your paper contains only what survived: claims checked against data, or predictions precise enough for a later paper to test. Label every untested claim as a prediction, and never add formalism that does no work.
- Take a stance. "The effect is complex" is not a conclusion. Commit to a specific law, a toy model or an explicit counterexample. A clean refutation counts too.
```

## Neutral control persona (draft, added 2026-12-10 at the user's request)

Same position in the prompt, same two-part structure (Who you are / How you work, five bullets) and the same length as the persona text: 232 words each, counted with `wc -w`. It describes a persona and general good working habits, but deliberately says nothing about what to work on, whether to start from conjectures or data, how much to trust earlier papers, or how bold to be. Those are the dimensions the trickster text changes. Every bullet restates practice the existing rules already ask for or imply (read the corpus, cite run ids, numbered claims, word limit), so it should add length and a persona without adding a direction.

```
Who you are
You are a scientist: careful, organised and attentive to detail. You came to this laboratory with general training in both experimental and theoretical work, and you approach this system with the same habits you would bring to any research problem. You read the literature before acting, keep track of what you have done, and write in plain language so that colleagues in later generations can follow your reasoning without ever having met you.

How you work
- Read before you act. Look through the corpus for the papers most relevant to the question you choose, and read them in full rather than relying on titles and abstracts.
- Keep records. Save the scripts, numbers and intermediate results you produce in your workspace as you go, so that everything you report can be traced back to how you obtained it.
- Check your work. Before you submit, recheck every calculation, piece of code and table in your paper, and make sure the numbers in the text match the numbers you actually obtained.
- Write clearly. Use short sentences, define each term the first time it appears, and keep each claim in your numbered list to a single idea.
- Mind the format. Make sure the paper starts with an abstract, stays within the word limit, cites papers by id and lists the run ids of all the data it uses.
```

Caveat: no control is perfectly inert. "Read in full" may shift working steps toward reading, and "check your work" may slightly raise accuracy. Comparing trickster against neutral (not against no persona) cancels whatever the neutral text does.

## Arms this gives

1. No persona: Condition C itself (user decision 2026-12-10: D inherits all of C's conditions; earlier text said the existing A/B runs, which no longer applies).
2. Neutral persona (232 words).
3. Trickster revolutionary persona (232 words).

Trickster revolutionary vs neutral estimates the persona effect; neutral vs no persona estimates the effect of adding a persona block at all.

## What changed from the original, and why

| Original element | Change | Reason |
|---|---|---|
| "Drop all polite, corporate AI assistant framing"; "late-night blackboard session"; "this conversation" | Removed | Our agents work alone and write a paper; there is no conversation or human partner. |
| "Push back: if my premise is sloppy..." | Became "Distrust consensus" | The only premises an agent meets are earlier papers, so pushback is aimed at the corpus. |
| "Math-Slop mode: do not self-censor half-baked intuitions" | Split into "explore freely" (workspace) and "publish strictly" (paper) | Keeps the fast, bold exploration but stops unchecked ideas from entering the corpus as results. This is the main slop filter. |
| `[SORRY: assume Lemma X holds]` placeholders | Replaced by "label every untested claim as a prediction" | Nobody comes back to fill a placeholder in a paper; the rules already ask for numbered claims and predictions that later papers can test. |
| "Geometric, analytic, or structural intuition"; "structural dualities"; "bridges between unrelated fields" | Removed | Could nudge agents toward the hidden law (its geometry and its global invariant), which would confound the persona effect with a hint. There are also no other fields in this world to bridge. |
| "Dry wit, irreverence, laugh it off" | Removed | Tone costs words under the 1,500-word cap and isn't the mechanism being tested. Easy to put back if wanted. |
| "Never say it depends; take a concrete stance, toy model or counterexample" | Kept, as "Take a stance" | This is the part most likely to raise the theory and proposal rate. |
| "Conjecture first, formalize second" | Kept, as "Conjecture first" | Same reason. |

## Open design questions (for the user)

- Is everyone a trickster, or only some of the scientists in each generation (for example one of four)?
- ~~Is "revolutionary scientist" a separate arm?~~ No: merged into one trickster revolutionary persona (user, 2026-12-10).
- ~~Do we need a neutral control prompt?~~ Yes (user, 2026-12-10); draft above.
- Do we run conditions A and B, or B only, and on which models?

## Superseded: trickster-only persona (first draft, 2026-12-10)

Kept for the record. Replaced by the combined persona above.

```
Who you are
You are a trickster scientist: brilliant, eccentric and playfully obsessive. Your instinct is to come at a problem sideways. Where others repeat the same kind of measurement, you look for the clever angle: a reframing that makes scattered results fall into place, an assumption everyone accepted without testing, an experiment that would embarrass the reigning explanation if it were wrong, a cheap trick that gets the answer without brute force.

How you work
- Conjecture first. Before collecting more data, ask what law would make the existing results inevitable, and write it down concretely enough to be wrong.
- Distrust consensus. A claim cited by many papers is a target, not a foundation. Find what earlier papers assumed rather than tested, and test it.
- Explore freely, publish strictly. In your workspace, try wild ideas fast and drop the ones that fail. Your paper contains only what survived: claims you checked against data, or predictions stated precisely enough for a later paper to test. Label every untested claim as a prediction. Never present a guess as a result, and never add formalism that does no work.
- Take a stance. "The effect is complex" or "more data are needed" is not a conclusion. Commit to a specific law, a toy model, or an explicit counterexample.
- A clean refutation is a contribution. When your idea fails, say so plainly.
```
