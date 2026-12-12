"""Pre-registration 4.1 judge, submitted through OpenRouter's Batch API (deviation D-5: billing route only).

Same model (anthropic/claude-opus-5.5), same rubric, same blinding, same request body and validation as judge.py;
only the transport differs (asynchronous batch at half price) and the fixed rubric is prompt-cached. Papers whose
response fails validation get one more try in a second batch, matching judge.py's two tries.

Usage (paid):
    python scoring/judge_batch.py runs/<run>/corpus [more corpora or paper.md files] --out results.json
    python scoring/judge_batch.py ... --per-run       # also writes runs/<run>/judge.json for each run
State (batch ids) is saved next to --out, so an interrupted wait can be resumed with --resume.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import judge as J  # noqa: E402

API = "https://openrouter.ai/api/v1/batches"
MODEL = J.JUDGE_MODEL  # anthropic/claude-opus-5.5, normal slug; the batch API picks the batch variant


def _req(method, url, key, body=None):
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(8):
        req = urllib.request.Request(url, data=data, method=method,
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            msg = e.read()[:1500]
            if e.code in (409, 429, 500, 502, 503, 504) and attempt < 7:
                time.sleep(min(60, 2 ** attempt * 2))
                continue
            raise RuntimeError(f"{method} {url} -> {e.code}: {msg!r}")
        except (urllib.error.URLError, TimeoutError):
            if attempt == 7:
                raise
            time.sleep(min(60, 2 ** attempt * 2))


def body_for(text, cache=True):
    # Cache only the fixed rubric (system block). Top-level automatic caching would also write each unique paper to
    # the cache at 1.25x the input price with no later reads, which the 2-paper test showed costs more, not less.
    system = [{"type": "text", "text": J.RUBRIC, **({"cache_control": {"type": "ephemeral"}} if cache else {})}]
    return dict(max_tokens=8000, reasoning={"effort": "medium"},
                messages=[{"role": "system", "content": system}, {"role": "user", "content": "PAPER\n\n" + text}])


def submit(items, key, model):
    payload = {"endpoint": "/v1/chat/completions", "model": model,
               "requests": [{"custom_id": cid, "body": body_for(text)} for cid, text in items]}
    b = _req("POST", API, key, payload)
    return b["id"]


def wait(batch_id, key, poll=60):
    while True:
        b = _req("GET", f"{API}/{batch_id}", key)
        st = b.get("status")
        print(time.strftime("%H:%M:%S"), batch_id, st, b.get("request_counts"), flush=True)
        if st in ("completed", "failed", "expired", "cancelled"):
            return b
        time.sleep(poll)


def results(batch_id, key):
    rows, cursor = [], None
    while True:
        url = f"{API}/{batch_id}/results?limit=500" + (f"&cursor={cursor}" if cursor else "")
        page = _req("GET", url, key)
        rows += page.get("data", [])
        if page.get("has_more") and page.get("next_cursor"):
            cursor = page["next_cursor"]
        else:
            return rows


def parse(row):
    resp = (row.get("response") or {}).get("body") or {}
    usage = resp.get("usage") or {}
    try:
        content = resp["choices"][0]["message"].get("content") or ""
    except (KeyError, IndexError, TypeError):
        return None, usage, resp.get("model"), row.get("error")
    m = re.search(r"\{.*\}", content, re.S)
    try:
        d = json.loads(m.group(0)) if m else None
    except json.JSONDecodeError:
        d = None
    return (d if d and J.validate(d) else None), usage, resp.get("model"), row.get("error")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--model", default=MODEL)
    ap.add_argument("--per-run", action="store_true")
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    files = []
    for p in map(Path, a.paths):
        files += sorted(p.glob("gen*/*/paper.md")) if p.is_dir() else [p]
    key = J._load_key("OPENROUTER_API_KEY")
    by_id = {f"p{i:05d}": f for i, f in enumerate(files)}
    state_path = Path(a.out).with_suffix(".state.json")
    state = json.loads(state_path.read_text()) if a.resume and state_path.exists() else {"batches": [], "done": {}}
    done = state["done"]
    for attempt in range(2):
        todo = [cid for cid in by_id if cid not in done or (done[cid]["codes"] is None and done[cid].get("tries", 0) <= attempt)]
        if not todo:
            break
        pending = [b for b in state["batches"] if b["attempt"] == attempt and not b.get("collected")]
        if not pending:
            bid = submit([(cid, J.blind(by_id[cid].read_text())) for cid in todo], key, a.model)
            pending = [{"id": bid, "attempt": attempt, "ids": todo}]
            state["batches"] += pending
            state_path.write_text(json.dumps(state, indent=1))
            print("submitted", bid, len(todo), "requests", flush=True)
        for b in pending:
            final = wait(b["id"], key)
            rows = {r.get("custom_id"): r for r in results(b["id"], key)}
            for cid in b["ids"]:
                codes, usage, model, err = parse(rows.get(cid, {}))
                prev = done.get(cid, {})
                cost = (prev.get("cost_usd") or 0) + float(usage.get("cost") or 0)
                done[cid] = dict(paper=by_id[cid].parent.name, path=str(by_id[cid]), judge_model=model or a.model,
                                 cost_usd=round(cost, 4), codes=codes, tries=prev.get("tries", 0) + 1,
                                 usage={k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "prompt_tokens_details", "completion_tokens_details")},
                                 **({"error": err or "no valid JSON"} if codes is None else {}))
            b["collected"] = True
            b["batch_usage"] = final.get("usage")
            # per-request usage carries no cost in batch results; spread the batch's billed cost over its requests
            share = float((final.get("usage") or {}).get("cost") or 0) / max(1, len(b["ids"]))
            for cid in b["ids"]:
                done[cid]["cost_usd"] = round(done[cid]["cost_usd"] + share, 5)
            state_path.write_text(json.dumps(state, indent=1))
    res = [done[cid] for cid in by_id if cid in done]
    Path(a.out).write_text(json.dumps(res, indent=1))
    if a.per_run:
        runs = {}
        for r in res:
            runs.setdefault(Path(r["path"]).parents[3], []).append(r)
        for run_dir, rs in runs.items():
            (run_dir / "judge.json").write_text(json.dumps(rs, indent=1))
    bad = sum(r["codes"] is None for r in res)
    print(f"{len(res)} papers, {bad} without valid codes, judge cost ${sum(r['cost_usd'] for r in res):.3f}")


if __name__ == "__main__":
    main()
