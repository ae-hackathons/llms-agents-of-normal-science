"""Run generations of scientist agents.

Starts a private lab service for the run. Each generation is a new crop of
scientists and has several rounds. In each round every scientist writes a paper
with probability p, seeing everything filed in earlier rounds. Papers within a
round are written in parallel and cannot see each other. Papers already on disk are skipped, so an interrupted run
resumes without paying for finished papers again.

Everything for a run lives in runs/<run>/:
  corpus/genNN/GNN-PNN_author_title/   the papers
  workspaces/GNN-PNN/                  each agent's sandboxed working folder
  transcripts/GNN-PNN.json             full model transcript (hidden side)
  lab_state/                           instruments, public run data, ledger
  usage.jsonl, config.json

Usage (real model calls cost money):
    python run_generations.py --run pilot --generations 1 --scientists 4 --steps 5 --p 0.5 --model anthropic/claude-opus-5.5
"""
from __future__ import annotations

import argparse
import json
import os
import random
import secrets
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import agent as A
import corpus as C

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIRST = ["Ilse", "Tomas", "Mirela", "Dao", "Kofi", "Sunniva", "Rahim", "Anneke", "Jun", "Priya", "Emeka", "Lucia", "Henrik",
         "Mele", "Yara", "Chidi", "Saskia", "Bram", "Noor", "Tavita", "Ansel", "Zofia", "Idris", "Maren", "Teodor", "Amara",
         "Callum", "Leilani", "Osei", "Ingrid"]
LAST = ["Verran", "Adeyemi", "Okonjo", "Brandt", "Larsen", "Castellanos", "Oduya", "Vasquez", "Halloran", "Nakamura", "Sorensen",
        "Farrokhzad", "Abiodun", "Kowalczyk", "Lindqvist", "Moreau", "Tanaka", "Okafor", "Eriksen", "Greenberg", "Marchetti",
        "Ruiz", "Haddad", "Petrov", "Mwangi", "Dubois", "Achterberg", "Kealoha", "Sandoval", "Ferreira"]


def plan(seed, generations, scientists, steps, p):
    """Who exists and who writes when. Each generation is a new crop of uniquely named scientists; in each
    round every scientist writes a paper with probability p, so papers per scientist are Binomial(steps, p)."""
    rng = random.Random(seed)
    names = [f"{f} {l}" for f in FIRST for l in LAST]
    rng.shuffle(names)
    assert generations * scientists <= len(names), "not enough distinct names"
    out, k = [], 0
    for g in range(1, generations + 1):
        crop = names[k:k + scientists]; k += scientists
        n = 0
        for t in range(1, steps + 1):
            for slot, name in enumerate(crop):
                if rng.random() < p:
                    n += 1
                    out.append(dict(generation=g, round=t, author=name, paper=f"G{g:02d}-P{n:02d}", slot=slot))
    return out


class LabProcess:
    def __init__(self, state_dir: Path, instruments="span,circuit,cluster", mode="ab"):
        s = socket.socket(); s.bind(("127.0.0.1", 0)); self.port = s.getsockname()[1]; s.close()
        self.key, self.state = secrets.token_hex(16), state_dir
        self.proc = subprocess.Popen([sys.executable, str(ROOT / "experiment_service" / "server.py"), "--port", str(self.port),
                                      "--state", str(state_dir), "--instruments", instruments, "--mode", mode], env=dict(os.environ, EXPERIMENT_ADMIN_KEY=self.key),
                                     stdout=subprocess.DEVNULL)
        for _ in range(100):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{self.port}/instruments", timeout=1).read(); return
            except Exception:
                time.sleep(0.1)
        raise RuntimeError("lab service did not start")

    def _admin(self, path, body):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}{path}", data=json.dumps(body).encode(),
                                     headers={"X-Admin-Key": self.key, "Content-Type": "application/json"})
        urllib.request.urlopen(req).read()

    def grant(self, token, credits, paper_id, pool=None, cap=None):
        self._admin("/admin/grant", dict(token=token, credits=credits, paper_id=paper_id, **({"pool": pool} if pool else {}),
                                         **({"cap": cap} if cap else {})))

    def refund(self, token):  # Condition C: failed attempt's spend goes back to the generation pool
        self._admin("/admin/refund", dict(token=token))

    def set_pool(self, name, credits):  # Condition C: one shared budget per generation
        self._admin("/admin/pool", dict(name=name, credits=credits))

    def ledger(self):
        for _ in range(50):  # the lab replaces the file atomically; retry covers any older lab process
            try:
                return json.loads((self.state / "private" / "ledger.json").read_text())
            except (json.JSONDecodeError, FileNotFoundError):
                time.sleep(0.05)
        raise RuntimeError("ledger unreadable")

    def pool_left(self, name):
        return self.ledger()["pool::" + name]["credits"]

    def paper_record(self, token, paper_id, budget):
        ledger = self.ledger()
        runs = sorted(p.stem for p in (self.state / "public_runs").glob("*.json")
                      if json.loads(p.read_text()).get("paper_id") == paper_id)
        built = [i["id"] for i in json.loads((self.state / "instruments.json").read_text()).values() if i.get("built_by") == paper_id]
        acct = ledger[token]
        return runs, built, (acct["spent"] if acct.get("pool") else budget - acct["credits"])

    def stop(self):
        self.proc.terminate()


def run(args, make_backend):
    run_dir = ROOT / "runs" / args.run
    corpus_dir = run_dir / "corpus"
    for d in ("corpus", "workspaces", "transcripts"):
        (run_dir / d).mkdir(parents=True, exist_ok=True)
    (run_dir / "config.json").write_text(json.dumps(vars(args), indent=1))
    cond_c = getattr(args, "condition", "AB") == "C"
    lab = LabProcess(run_dir / "lab_state", args.instruments, mode="c" if cond_c else "ab")
    log = (lambda m: print(m, flush=True)) if args.verbose else None
    summary = []
    schedule = plan(args.seed, args.generations, args.scientists, args.steps, args.p)
    (run_dir / "schedule.json").write_text(json.dumps(schedule, indent=1))
    try:
        for g in range(1, args.generations + 1):
            for t in range(1, args.steps + 1):
                jobs = [j for j in schedule if j["generation"] == g and j["round"] == t]
                pool = f"gen{g:02d}" if cond_c else None
                if cond_c and t == 1:
                    if "pool::" + pool not in lab.ledger():  # matched to B: budget x the generation's scheduled papers; set once
                        lab.set_pool(pool, args.budget * sum(1 for j in schedule if j["generation"] == g))
                done = {p["id"] for p in C.load(corpus_dir)}
                # D-6 fix: a slot whose attempt finished without a paper (capability failure, recorded in
                # usage.jsonl) is done too; retrying it on resume would let a new agent read the later corpus.
                if (run_dir / "usage.jsonl").exists():
                    done |= {json.loads(ln)["paper"] for ln in (run_dir / "usage.jsonl").read_text().splitlines() if ln.strip()}

                def one(job):
                    pid, name = job["paper"], job["author"]
                    if pid in done:
                        return dict(paper=pid, status="already_done")
                    # Amendment 1 change A1-2: an infrastructure error (an exception from the provider or the
                    # harness) gets one fresh retry of the whole paper; a second failure stops the run so that
                    # papers are never written out of order. Every failed attempt is logged.
                    for attempt in (1, 2):
                        token = secrets.token_hex(12)
                        lab.grant(token, 0 if cond_c else args.budget, pid, pool=pool, cap=args.paper_cap if cond_c else None)
                        shown = lab.pool_left(pool) if cond_c else args.budget
                        backend = make_backend(pid, job) if getattr(make_backend, "per_job", False) else make_backend(pid)
                        try:
                            r = A.run_agent(backend, name=name, paper_id=pid, generation=g, step=t, steps=args.steps,
                                            budget=shown, corpus_dir=corpus_dir, workspace=run_dir / "workspaces" / pid,
                                            port=lab.port, token=token, max_turns=args.max_turns, log=log,
                                            condition="C" if cond_c else "AB", persona=getattr(args, "persona", None))
                            break
                        except Exception as e:
                            with open(run_dir / "infrastructure_errors.jsonl", "a") as fh:
                                fh.write(json.dumps(dict(paper=pid, attempt=attempt, error=repr(e)[:3000], t=time.time())) + "\n")
                            shutil.rmtree(run_dir / "workspaces" / pid, ignore_errors=True)
                            if cond_c:
                                lab.refund(token)
                            if attempt == 2:
                                raise
                    (run_dir / "transcripts" / f"{pid}.json").write_text(json.dumps(r["transcript"], default=str))
                    rec = dict(paper=pid, author=name, generation=g, round=t, slot=job.get("slot"), family=job.get("family"), status=r["status"], turns=r["turns"],
                               usage=r["usage"], models=r["models"], providers=r.get("providers", []), est_cost_usd=r["est_cost_usd"], cost_source=r["cost_source"])
                    if r["submission"]:
                        runs, built, spent = lab.paper_record(token, pid, args.budget)
                        folder = C.write(corpus_dir, r["submission"], paper_id=pid, author=name, generation=g, step=t,
                                         data=runs, built=built, credits_spent=spent)
                        rec.update(folder=folder.name, credits_spent=round(spent, 2))
                    with open(run_dir / "usage.jsonl", "a") as fh:
                        fh.write(json.dumps(rec) + "\n")
                    return rec

                with ThreadPoolExecutor(max_workers=args.parallel) as ex:
                    recs = list(ex.map(one, jobs))
                summary += recs
                print(f"generation {g} round {t}: " + (", ".join(f"{r['paper']}={r['status']}" for r in recs) or "no papers"), flush=True)
    finally:
        lab.stop()
    return summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--generations", type=int, default=1)
    ap.add_argument("--scientists", type=int, default=4, help="new scientists per generation")
    ap.add_argument("--steps", type=int, default=5, help="rounds per generation")
    ap.add_argument("--p", type=float, default=0.5, help="chance a scientist writes a paper in a round")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--instruments", default="span,circuit,cluster",
                    help="base instruments at the start: 'span,circuit,cluster' (condition A) or 'span' (condition B)")
    ap.add_argument("--budget", type=float, default=2000)
    ap.add_argument("--max-turns", type=int, default=40)
    ap.add_argument("--parallel", type=int, default=3)
    ap.add_argument("--provider", choices=["openrouter", "anthropic"], default="openrouter")
    ap.add_argument("--model", default=None, help="default: anthropic/claude-opus-5.5 on OpenRouter, claude-opus-5-5 on Anthropic")
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--providers", default=None, help="OpenRouter provider names, comma-separated, tried in order with no fallback (Amendment 1)")
    ap.add_argument("--no-fallbacks", action="store_true")
    ap.add_argument("--mix", default=None, help="JSON file: {\"slots\": [family per scientist slot], \"models\": {family: {model, providers}}} (Amendment 2)")
    ap.add_argument("--condition", default="AB", choices=["AB", "C"], help="C = Amendment 3: shared generation budget, C manual, C pricing")
    ap.add_argument("--paper-cap", type=float, default=4000, help="Condition C: most one paper may spend from the shared pool")
    ap.add_argument("--persona", default=None, choices=["neutral", "trickster"], help="Condition D persona arm (Amendment 3)")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    if a.model is None:
        a.model = "anthropic/claude-opus-5.5" if a.provider == "openrouter" else "claude-opus-5-5"
    if a.mix:
        # Mixed community (Amendment 2): scientist slot k of every generation uses family k of the mix file.
        # The schedule (who writes when) is unchanged; model identity is kept on the hidden side only.
        mix = json.load(open(a.mix))
        families = mix["slots"]
        assert len(families) == a.scientists, "one family per scientist slot"
        A._load_key("OPENROUTER_API_KEY")

        def make(pid, job):
            fam = families[job["slot"]]
            job["family"] = fam
            spec = mix["models"][fam]
            pins = [p.strip() for p in spec["providers"].split(",")] if spec.get("providers") else None
            return A.OpenRouterBackend(spec["model"], a.effort, session=f"{a.run}-{pid}", providers=pins)
        make.per_job = True
        a.model = "mixed"
    elif a.provider == "openrouter":
        A._load_key("OPENROUTER_API_KEY")  # fail early if the key is missing
        pins = [p.strip() for p in a.providers.split(",")] if a.providers else None
        make = lambda pid: A.OpenRouterBackend(a.model, a.effort, session=f"{a.run}-{pid}", providers=pins)
    else:
        make = lambda pid: A.AnthropicBackend(a.model, a.effort, use_fallbacks=not a.no_fallbacks)
    out = run(a, make)
    total = sum(r.get("est_cost_usd") or 0 for r in out)
    print(json.dumps(out, indent=1)); print(f"estimated model cost: ${total:.2f}")
