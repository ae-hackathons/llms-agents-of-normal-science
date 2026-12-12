"""The paper corpus: one folder per generation, one folder per paper.

    corpus/gen01/G01-P01_verran_kivs-cross-the-empty-span/paper.md (+ optional theory.py)

Front matter is a block of `key: <json value>` lines between `---` markers.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

MAX_WORDS, MAX_CITES = 1500, 3


def slug(s: str, n: int = 40) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:n].strip("-")


def parse(path: Path) -> dict:
    text = (path / "paper.md").read_text()
    _, fm, body = text.split("---\n", 2)
    meta = {}
    for line in fm.strip().splitlines():
        k, v = line.split(": ", 1)
        meta[k] = json.loads(v)
    meta["body"], meta["path"] = body.strip(), path
    return meta


def load(corpus: Path) -> list[dict]:
    papers = [parse(p.parent) for p in sorted(corpus.glob("gen*/*/paper.md"))]
    counts = {}
    for p in papers:
        for c in p["cites"]:
            counts[c] = counts.get(c, 0) + 1
    for p in papers:
        p["citation_count"] = counts.get(p["id"], 0)
    return papers


def abstract(body: str) -> str:
    m = re.search(r"##\s*Abstract\s*\n(.*?)(?=\n## |\Z)", body, re.S)
    return (m.group(1).strip() if m else body[:600]).strip()


def card(p: dict) -> dict:
    return dict(id=p["id"], title=p["title"], authors=p["authors"], generation=p["generation"], round=p.get("round"), type=p["type"],
                citation_count=p["citation_count"], cites=p["cites"], abstract=abstract(p["body"]))


def validate(sub: dict, papers: list[dict], generation: int) -> list[str]:
    errs = []
    if not str(sub.get("title", "")).strip():
        errs.append("title is required")
    body = str(sub.get("body_markdown", ""))
    words = len(body.split())
    if words > MAX_WORDS:
        errs.append(f"body is {words} words; the limit is {MAX_WORDS}")
    if "## Abstract" not in body:
        errs.append("body must start with a '## Abstract' section")
    cites = sub.get("cites", [])
    if len(cites) > MAX_CITES:
        errs.append(f"{len(cites)} citations; the limit is {MAX_CITES}")
    known = {p["id"]: p for p in papers}
    for c in cites:
        if c not in known:
            errs.append(f"cited paper {c} does not exist")
    return errs


def write(corpus: Path, sub: dict, *, paper_id: str, author: str, generation: int, step: int, data: list, built: list,
          credits_spent: float) -> Path:
    surname = slug(author.split()[-1])
    folder = corpus / f"gen{generation:02d}" / f"{paper_id}_{surname}_{slug(sub['title'])}"
    folder.mkdir(parents=True, exist_ok=True)
    theory = (sub.get("theory_py") or "").strip()
    meta = dict(id=paper_id, title=sub["title"].strip(), authors=[author], generation=generation, round=step,
                type=sub.get("type", "mixed"), cites=list(sub.get("cites", [])), data=data, instruments_built=built,
                theory="theory.py" if theory else None, credits_spent=round(credits_spent, 2))
    fm = "\n".join(f"{k}: {json.dumps(v)}" for k, v in meta.items())
    (folder / "paper.md").write_text(f"---\n{fm}\n---\n\n{sub['body_markdown'].strip()}\n")
    if theory:
        (folder / "theory.py").write_text(theory + "\n")
    return folder
