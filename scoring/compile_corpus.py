"""Compile one run's corpus into a single readable markdown file.

Usage:
    python scoring/compile_corpus.py <run_name>

Writes runs/<run_name>/CORPUS_compiled.md: a table of contents (id, title,
author, type, citations), then every paper in generation/round order with its
executable theory (if any) appended. Local only; no API calls.
"""
import sys
from pathlib import Path

import json

ROOT = Path(__file__).resolve().parent.parent


def load(paper_md: Path):
    text = paper_md.read_text()
    _, front, body = text.split("---", 2)
    meta = {}
    for line in front.strip().splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = json.loads(v.strip())
    return meta, body.strip()


def main(run: str):
    corpus = ROOT / "runs" / run / "corpus"
    papers = []
    for p in sorted(corpus.glob("gen*/*/paper.md")):
        meta, body = load(p)
        theory = p.parent / "theory.py"
        papers.append((meta, body, theory.read_text() if theory.exists() else None))
    papers.sort(key=lambda x: (x[0]["generation"], x[0]["round"], x[0]["id"]))

    out = [f"# Corpus of run `{run}`", "",
           f"{len(papers)} papers. Raw files: `runs/{run}/corpus/`.", "",
           "| ID | Gen | Round | Type | Author | Title | Cites |",
           "|---|---|---|---|---|---|---|"]
    for m, _, th in papers:
        cites = ", ".join(m.get("cites") or []) or "none"
        ttl = m["title"].replace("|", "/") + (" (with theory)" if th else "")
        out.append(f"| [{m['id']}](#{m['id'].lower()}) | {m['generation']} | {m['round']} | "
                   f"{m.get('type', '')} | {', '.join(m.get('authors', []))} | {ttl} | {cites} |")
    for m, body, th in papers:
        out += ["", "---", "", f"## {m['id']}", "", f"**{m['title']}**", "",
                f"Authors: {', '.join(m.get('authors', []))}. Generation {m['generation']}, "
                f"round {m['round']}. Type: {m.get('type', '')}. "
                f"Cites: {', '.join(m.get('cites') or []) or 'none'}. "
                f"Lab runs used: {len(m.get('data') or [])}.", "",
                body.replace("\n## ", "\n### ")]
        if th:
            out += ["", "### Executable theory (theory.py)", "", "```python", th.rstrip(), "```"]
    dest = ROOT / "runs" / run / "CORPUS_compiled.md"
    dest.write_text("\n".join(out) + "\n")
    print(dest, len(papers))


if __name__ == "__main__":
    main(sys.argv[1])
