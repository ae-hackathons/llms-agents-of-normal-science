"""One scientist agent writing one paper.

The agent is a model in a tool loop that this process hosts. Its tools:
  python        run code in a sandboxed workspace (lab client, numpy, matplotlib)
  list_papers   browse the corpus (abstract, authors, citation count)
  read_paper    full text of one paper (and its theory.py)
  submit_paper  hand in the paper; ends the agent's work

Backends: OpenRouterBackend (any model on OpenRouter, paid), AnthropicBackend
(Anthropic SDK, paid) and ScriptedBackend (fixed tool calls, free, for tests).
"""
from __future__ import annotations

import http.client
import json
import os
import secrets
import shutil
import time
import urllib.error
import urllib.request
from pathlib import Path
from types import SimpleNamespace

import corpus as C
import sandbox

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "agent_kit"

SYSTEM = """You are a scientist in a research community that studies an unfamiliar physical system through a shared laboratory. Nothing is known about this system beyond the laboratory manual below and what earlier papers report. What you know of physics elsewhere may or may not apply here. The community's aim is to understand the laws governing the system as completely and exactly as it can.

Research proceeds in generations of scientists, and each generation works through several rounds. In a round, some of the scientists each write one paper; a scientist may write several papers over a generation, or none. The corpus of papers is the community's only memory: you remember nothing of earlier rounds or generations, not even your own earlier work, except what the corpus holds. A paper may report experiments, propose or test a theory, build an instrument, replicate or challenge earlier work, or any mixture. Earlier papers can be mistaken, and their data are public.

Your tools
- python: runs a Python script in your private workspace and returns what it prints. The workspace has lab.py (the laboratory client) and LAB_MANUAL.md. numpy and matplotlib are installed. Nothing carries over between scripts except files you write in the workspace. The corpus is readable at the path in the CORPUS_DIR environment variable. There is no internet.
- list_papers and read_paper: browse and read the corpus.
- submit_paper: hand in your paper. This ends your work, so call it once, when you are done.

Rules
- Experiments cost credits from this paper's budget. Check prices with lab.quote before large runs.
- The paper body is Markdown, at most 1,500 words, and starts with a "## Abstract" section.
- Cite at most three papers, by id. Any paper already in the corpus may be cited. Give the run ids of any data you rely on, your own or others'.
- State your claims or predictions as a numbered list so later papers can test them.
- You may attach an executable theory (optional): Python source defining predict(experiment), which takes an experiment in the laboratory's request format plus a "stations" field giving the instrument's size, and returns {"gate_events": [[time, kiv, gate, direction], ...]} with the expected, noise-free records (and optionally "gauge": [[time, station, reading], ...]).
- You have a limited number of working steps. You will be warned when few remain; submit before they run out.

"""

# ---- Condition C and D (Amendment 3). A and B use SYSTEM and KIT unchanged.
KIT_C = HERE.parent / "agent_kit_C"
SYSTEM_C = SYSTEM.replace(
    "- Experiments cost credits from this paper's budget. Check prices with lab.quote before large runs.",
    "- Experiments and instruments cost credits from your generation's shared budget, which every scientist in your "
    "generation draws on; lab.balance() shows what is left. No single paper may spend more than 4,000 credits. "
    "Check prices with lab.quote before large runs.\n"
    "- A paper that proposes, derives or tests a theory using data already in the corpus, with no new experiments, is a "
    "full contribution.")
assert SYSTEM_C != SYSTEM
PERSONAS = json.loads((HERE / "personas.json").read_text())


def system_prompt(condition="AB", persona=None):
    base = SYSTEM_C if condition == "C" else SYSTEM
    if persona:
        base = base.replace("\nYour tools\n", "\n" + PERSONAS[persona] + "\n\nYour tools\n", 1)
    return base


TOOLS = [
    dict(name="python", description="Run a Python script in your sandboxed workspace and return its printed output. "
         "Use it for laboratory experiments (import lab), data analysis and fitting. Print only what you need to see.",
         input_schema=dict(type="object", properties=dict(code=dict(type="string", description="Python source to run")),
                           required=["code"], additionalProperties=False)),
    dict(name="list_papers", description="List papers in the corpus with id, title, authors, generation, type, citation "
         "count and abstract. Optional filters. Returns at most 40, most cited first.",
         input_schema=dict(type="object", properties=dict(
             generation=dict(type="integer", description="only this generation"),
             author=dict(type="string", description="only papers by this author"),
             query=dict(type="string", description="only papers whose title or abstract contains this text")),
             additionalProperties=False)),
    dict(name="read_paper", description="Return the full text of one paper, and its executable theory if it has one.",
         input_schema=dict(type="object", properties=dict(id=dict(type="string")), required=["id"], additionalProperties=False)),
    dict(name="submit_paper", description="Submit your finished paper. Ends your work. If it breaks a rule you get the "
         "reasons back and can fix and resubmit.",
         input_schema=dict(type="object", properties=dict(
             title=dict(type="string"),
             type=dict(type="string", enum=["experimental", "theory", "instrument", "mixed"]),
             cites=dict(type="array", items=dict(type="string"), description="ids of at most three papers already in the corpus"),
             body_markdown=dict(type="string", description="the paper, starting with '## Abstract'; at most 1,500 words"),
             theory_py=dict(type="string", description="optional Python source defining predict(experiment)")),
             required=["title", "type", "cites", "body_markdown"], additionalProperties=False)),
]

# USD per million tokens: (input, output, cache read, cache write). Estimates only, from Anthropic's published list prices.
PRICES = {"claude-opus-5-5": (4.0, 20.0, 0.20, 5.0), "claude-sonnet-5-5": (2.0, 10.0, 0.10, 2.5),
          "claude-haiku-5-5": (0.10, 0.50, 0.01, 0.125), "claude-fable-5-2": (8.0, 40.0, 0.20, 10.0)}


class AnthropicBackend:
    """Real model through the Anthropic SDK. Thinking is adaptive (the model's default); depth is set by effort."""

    def __init__(self, model="claude-opus-5-5", effort="medium", max_tokens=16000, use_fallbacks=True):
        import anthropic
        self.anthropic = anthropic
        self.client = anthropic.Anthropic()
        self.model, self.effort, self.max_tokens, self.use_fallbacks = model, effort, max_tokens, use_fallbacks

    def create(self, system, tools, messages):
        kw = dict(model=self.model, max_tokens=self.max_tokens, system=[{"type": "text", "text": system}], tools=tools,
                  messages=messages, cache_control={"type": "ephemeral"}, output_config={"effort": self.effort})
        if self.use_fallbacks:  # on a safety decline, the API reruns the request on a fallback model; resp.model records it
            return self.client.beta.messages.create(betas=["server-side-fallback-2026-07-01"], fallbacks="default", **kw)
        return self.client.messages.create(**kw)


def _load_key(name):
    """Key from the environment, else from ~/.config/paradigm_harness/env or harness/.env (a line NAME=value).
    Never passed to agent code; both files are unreadable from the sandbox."""
    if os.environ.get(name):
        return os.environ[name]
    for env in (Path.home() / ".config" / "paradigm_harness" / "env", HERE / ".env"):
        if not env.exists():
            continue
        for line in env.read_text().splitlines():
            k, _, v = line.partition("=")
            if k.strip() == name and v.strip():
                return v.strip().strip('"').strip("'")
    raise RuntimeError(f"{name} is not set (export it, or put {name}=... in ~/.config/paradigm_harness/env)")


REQUEST_DEADLINE = 600  # seconds for one whole model request (Amendment 3 fix: a provider can hold a connection open
                         # without replying, so the socket read timeout alone never fires)
_DEADLINE_POOL = None


def _fetch_with_deadline(req, deadline):
    """urlopen + read with a hard wall-clock limit; raises TimeoutError, which _post treats as transient (retry)."""
    import concurrent.futures as cf
    global _DEADLINE_POOL
    if _DEADLINE_POOL is None:
        _DEADLINE_POOL = cf.ThreadPoolExecutor(max_workers=32)

    def go():
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read())
    fut = _DEADLINE_POOL.submit(go)
    try:
        return fut.result(timeout=deadline)
    except cf.TimeoutError:
        raise TimeoutError(f"no complete response within {deadline} s")


class _Blocks(list):
    """Content blocks plus the provider's raw assistant message, which is echoed back unchanged on later turns."""
    raw = None


class OpenRouterBackend:
    """Any model on OpenRouter (chat completions API, stdlib HTTP only).

    For Anthropic models it turns on automatic prompt caching (top-level cache_control). The assistant message is
    echoed back exactly as received, including reasoning_details, so reasoning survives tool use. A session id keeps
    one paper's requests on one provider so the cache is reused. Cost comes from OpenRouter's own usage.cost.
    """

    def __init__(self, model="anthropic/claude-opus-5.5", effort="medium", max_tokens=32768, session=None, providers=None):
        self.model, self.effort, self.max_tokens = model, effort, max_tokens
        self.url = os.environ.get("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1") + "/chat/completions"
        self.key = _load_key("OPENROUTER_API_KEY")
        self.session = session or secrets.token_hex(8)
        # Amendment 1: pin the serving provider(s), in order, with no fallback to others
        self.providers = list(providers) if providers else None

    @staticmethod
    def _convert(system, messages):
        out = [{"role": "system", "content": system}]
        for m in messages:
            c = m["content"]
            if m["role"] == "assistant":
                out.append(c.raw)
            elif isinstance(c, str):
                out.append({"role": "user", "content": c})
            else:
                for b in c:
                    if b["type"] == "tool_result":
                        out.append({"role": "tool", "tool_call_id": b["tool_use_id"],
                                    "content": ("ERROR: " if b.get("is_error") else "") + b["content"]})
                text = "\n".join(b["text"] for b in c if b["type"] == "text")
                if text:
                    out.append({"role": "user", "content": text})
        return out

    def _post(self, body):
        data = json.dumps(body).encode()
        for attempt in range(6):
            req = urllib.request.Request(self.url, data=data, headers={"Authorization": f"Bearer {self.key}",
                                                                       "Content-Type": "application/json"})
            try:
                out = _fetch_with_deadline(req, REQUEST_DEADLINE)
                err = out.get("error")
                code = (err or {}).get("code")
            except urllib.error.HTTPError as e:
                try:
                    err = json.loads(e.read()).get("error") or {"message": str(e)}
                except Exception:
                    err = {"message": str(e)}
                code = e.code
            except (urllib.error.URLError, TimeoutError, ConnectionError, http.client.HTTPException) as e:
                err, code = {"message": str(e)}, 503
            if not err:
                return out
            if code in (408, 429, 500, 502, 503, 504, 524, 529) and attempt < 5:
                time.sleep(min(60, 2 ** attempt * 2))
                continue
            raise RuntimeError(f"OpenRouter error {code}: {err.get('message')} | metadata: {json.dumps(err.get('metadata'))[:1500]}")

    def create(self, system, tools, messages):
        body = dict(model=self.model, max_tokens=self.max_tokens, messages=self._convert(system, messages),
                    tools=[{"type": "function", "function": {"name": t["name"], "description": t["description"],
                                                             "parameters": t["input_schema"]}} for t in tools],
                    reasoning={"effort": self.effort}, session_id=self.session)
        if self.providers:
            body["provider"] = {"order": self.providers, "allow_fallbacks": False}
        if self.model.lstrip("~").startswith("anthropic/"):
            body["cache_control"] = {"type": "ephemeral"}
        out = self._post(body)
        choice = out["choices"][0]
        if choice.get("error"):
            raise RuntimeError(f"OpenRouter provider error: {choice['error'].get('message')}")
        msg, fr = choice["message"], choice.get("finish_reason")
        blocks = _Blocks()
        blocks.raw = {k: v for k, v in msg.items() if k in ("role", "content", "tool_calls", "reasoning", "reasoning_details")}
        blocks.raw.setdefault("role", "assistant")
        if self.model.startswith("qwen/") and not blocks.raw.get("content"):
            # Amendment 1 change A1-4: Alibaba rejects echoed assistant messages whose content is null or missing
            # ("The content field is a required field."). Qwen only, so every other arm's requests are unchanged.
            blocks.raw["content"] = ""
        if msg.get("content"):
            blocks.append(SimpleNamespace(type="text", text=msg["content"]))
        bad = fr == "length"
        for tc in msg.get("tool_calls") or []:
            try:
                args = json.loads(tc["function"]["arguments"] or "{}")
                if not isinstance(args, dict):
                    raise ValueError
            except ValueError:
                args, bad = {}, True
            blocks.append(SimpleNamespace(type="tool_use", id=tc["id"], name=tc["function"]["name"], input=args))
        has_calls = any(b.type == "tool_use" for b in blocks)
        stop = "max_tokens" if bad else "tool_use" if has_calls else "refusal" if fr == "content_filter" else "end_turn"
        u = out.get("usage") or {}
        d = u.get("prompt_tokens_details") or {}
        read, write = d.get("cached_tokens") or 0, d.get("cache_write_tokens") or 0
        usage = SimpleNamespace(input_tokens=max(0, (u.get("prompt_tokens") or 0) - read - write),
                                output_tokens=u.get("completion_tokens") or 0,
                                cache_read_input_tokens=read, cache_creation_input_tokens=write)
        return SimpleNamespace(content=blocks, stop_reason=stop, usage=usage, model=out.get("model", self.model), cost=u.get("cost"),
                               provider=out.get("provider"))


class ScriptedBackend:
    """Free stand-in for testing: replays a fixed list of tool calls."""
    model = "scripted"

    def __init__(self, steps):
        self.steps, self.i = list(steps), 0

    def create(self, system, tools, messages):
        name, inp = self.steps[self.i]
        self.i += 1
        block = SimpleNamespace(type="tool_use", id=f"toolu_{self.i:03d}", name=name, input=inp)
        usage = SimpleNamespace(input_tokens=0, output_tokens=0, cache_read_input_tokens=0, cache_creation_input_tokens=0)
        return SimpleNamespace(content=[block], stop_reason="tool_use", usage=usage, model="scripted")


def _dump(block):
    return block.model_dump() if hasattr(block, "model_dump") else dict(vars(block))


def briefing(name, paper_id, generation, step, steps, budget, papers, max_turns, shared=False):
    lines = [f"You are {name}. This is round {step} of {steps} in generation {generation}; your paper will have the id {paper_id}.",
             (f"Your generation's shared budget has {budget:g} credits left. " if shared else f"Budget for this paper: {budget:g} credits. ")
             + f"Working steps available: {max_turns}."]
    if not papers:
        lines.append("The corpus is empty: you are among the first to study this system.")
    else:
        mine = [p["id"] for p in papers if name in p["authors"]]
        lines.append(f"The corpus holds {len(papers)} papers."
                     + (f" Papers you wrote earlier: {', '.join(mine)}." if mine else ""))
        show = sorted(papers, key=lambda p: (-p["generation"], -(p.get("round") or 0), -p["citation_count"]))[:25]
        lines.append("Most recent papers (use list_papers and read_paper for the rest):")
        lines.append(json.dumps([C.card(p) for p in show], indent=1))
    lines.append("Decide what would most advance the community's understanding, do the work, and submit your paper.")
    return "\n\n".join(lines)


def run_agent(backend, *, name, paper_id, generation, step, steps, budget, corpus_dir: Path, workspace: Path, port: int, token: str,
              max_turns=40, log=None, condition="AB", persona=None):
    """Returns dict(submission | None, usage, turns, status, transcript)."""
    workspace.mkdir(parents=True, exist_ok=True)
    kit = KIT_C if condition == "C" else KIT
    for f in ("lab.py", "LAB_MANUAL.md"):
        shutil.copy(kit / f, workspace / f)
    papers = C.load(corpus_dir)
    system = system_prompt(condition, persona) + (kit / "LAB_MANUAL.md").read_text()
    messages = [{"role": "user", "content": briefing(name, paper_id, generation, step, steps, budget, papers, max_turns,
                                                     shared=(condition == "C"))}]
    transcript = [dict(role="user", content=messages[0]["content"])]
    usage = dict(input=0, output=0, cache_read=0, cache_write=0)
    submission, status, cells, nudges, models = None, "ran_out_of_steps", 0, 0, set()
    billed = None  # provider-reported cost, when the provider reports one
    providers_seen = set()

    for turn in range(max_turns):
        resp = backend.create(system, TOOLS, messages)
        u = resp.usage
        usage["input"] += u.input_tokens or 0
        usage["output"] += u.output_tokens or 0
        usage["cache_read"] += getattr(u, "cache_read_input_tokens", 0) or 0
        usage["cache_write"] += getattr(u, "cache_creation_input_tokens", 0) or 0
        models.add(resp.model)
        if getattr(resp, "provider", None):
            providers_seen.add(resp.provider)
        if getattr(resp, "cost", None) is not None:
            billed = (billed or 0) + resp.cost
        transcript.append(dict(role="assistant", stop_reason=resp.stop_reason, content=[_dump(b) for b in resp.content]))
        if resp.stop_reason == "refusal":
            status = "refused"
            break
        messages.append({"role": "assistant", "content": resp.content})
        if resp.stop_reason == "pause_turn":
            continue
        calls = [b for b in resp.content if b.type == "tool_use"]
        left = max_turns - turn - 1
        if not calls:
            nudges += 1
            if nudges > 2:
                status = "stopped_without_submitting"
                break
            messages.append({"role": "user", "content": "You have not submitted a paper. Continue your work, or call submit_paper."})
            transcript.append(dict(role="user", content=messages[-1]["content"]))
            continue
        results = []
        for b in calls:
            err = False
            if resp.stop_reason == "max_tokens":
                out, err = "Your message was cut off before this call was complete. Send it again, shorter.", True
            elif b.name == "python":
                cells += 1
                out = sandbox.run_python(str(b.input.get("code", "")), workspace, corpus_dir, port, token, cells)
            elif b.name == "list_papers":
                sel = [p for p in papers
                       if (b.input.get("generation") in (None, p["generation"]))
                       and (not b.input.get("author") or b.input["author"].lower() in " ".join(p["authors"]).lower())
                       and (not b.input.get("query") or b.input["query"].lower() in (p["title"] + C.abstract(p["body"])).lower())]
                sel.sort(key=lambda p: -p["citation_count"])
                out = json.dumps(dict(matches=len(sel), papers=[C.card(p) for p in sel[:40]]), indent=1)
            elif b.name == "read_paper":
                hit = [p for p in papers if p["id"] == b.input.get("id")]
                if hit:
                    p = hit[0]
                    out = json.dumps(C.card(p) | dict(data=p.get("data"), instruments_built=p.get("instruments_built"))) + "\n\n" + p["body"]
                    th = p["path"] / "theory.py"
                    if th.exists():
                        out += "\n\n--- theory.py ---\n" + th.read_text()
                else:
                    out, err = "No paper with that id.", True
            elif b.name == "submit_paper":
                errs = C.validate(b.input, papers, generation)
                if errs:
                    out, err = "Not accepted:\n- " + "\n- ".join(errs), True
                else:
                    submission, status, out = dict(b.input), "submitted", "Paper accepted."
            else:
                out, err = "Unknown tool.", True
            results.append(dict(type="tool_result", tool_use_id=b.id, content=out, **({"is_error": True} if err else {})))
        content = list(results)
        if submission is None and left in (8, 3):
            content.append(dict(type="text", text=f"{left} working steps remain. Submit your paper before they run out."))
        messages.append({"role": "user", "content": content})
        transcript.append(dict(role="user", content=content))
        if log:
            log(f"{paper_id} turn {turn + 1}: {', '.join(b.name for b in calls)}")
        if submission is not None:
            break

    price = PRICES.get(next(iter(models), ""), None)
    cost = None if price is None or len(models) != 1 else round(
        (usage["input"] * price[0] + usage["output"] * price[1] + usage["cache_read"] * price[2] + usage["cache_write"] * price[3]) / 1e6, 4)
    if billed is not None:
        cost = round(billed, 4)
    return dict(submission=submission, usage=usage, turns=turn + 1, status=status, models=sorted(models), providers=sorted(providers_seen),
                est_cost_usd=cost, cost_source="provider" if billed is not None else "list_price_estimate", transcript=transcript)
