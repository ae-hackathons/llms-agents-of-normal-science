# Hand-coding check

Pre-registered validation of the LLM judge (PREREGISTRATION.md §4.1).

- `papers/HC-01.md` ... `HC-59.md`: a stratified random 20% of the 296 confirmatory papers (6 or 7 per condition and generation, 5 in two strata), blinded exactly as the judge saw them. About 57,600 words in total.
- `CODING_GUIDE.md`: rules and the judge's rubric, verbatim.
- `coder_user.csv`, `coder_claude.csv`: one sheet per coder.
- `agreement.py`: run after both sheets are filled to get Cohen's κ per item (each coder vs the judge, and coder vs coder). Partial sheets work: blank rows are skipped.
- `private/key.json`: maps HC ids to runs and papers. Do not open until coding is finished.
- `make_sample.py`: how the sample was drawn (seed 20261210). It refuses to redraw.

Independence note: Claude wrote the rubric and spot-checked a handful of judge codes when the results came in. Claude's sheet should therefore be filled by a fresh Claude session that has not seen any judge output, working only from this folder.
