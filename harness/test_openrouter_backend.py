"""Test OpenRouterBackend against a local fake of OpenRouter's chat completions API (free, no real calls).

Checks the request shape (tools on every call, caching, reasoning effort, session id, bearer key), that the assistant
message is echoed back unchanged with reasoning_details, that tool results use the tool role with matching ids, and
that usage, cache counts and provider-reported cost are read correctly. Also runs a whole paper through run_agent.

Usage: python test_openrouter_backend.py
"""
import json, os, shutil, sys, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

seen = []
REPLIES = [
    dict(message=dict(role="assistant", content=None, reasoning="thinking...", reasoning_details=[{"type": "reasoning.text", "text": "thinking...", "signature": "sig1"}],
                      tool_calls=[dict(id="call_1", type="function", function=dict(name="python", arguments=json.dumps({"code": "print(6*7)"})))]), finish_reason="tool_calls"),
    dict(message=dict(role="assistant", content="Submitting.", tool_calls=[dict(id="call_2", type="function", function=dict(name="submit_paper", arguments="{not json"))]), finish_reason="tool_calls"),
    dict(message=dict(role="assistant", content=None, tool_calls=[dict(id="call_3", type="function", function=dict(name="submit_paper", arguments=json.dumps(
        dict(title="Mock paper", type="experimental", cites=[], body_markdown="## Abstract\nForty-two."))))]), finish_reason="tool_calls"),
]
class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        seen.append((dict(self.headers), body))
        n = len(seen)
        if n == 1:  # first call: a retryable error, to exercise the retry path
            out, code = {"error": {"code": 429, "message": "Rate limit exceeded"}}, 429
        else:
            out, code = dict(model="anthropic/claude-opus-5.5", provider="Anthropic", choices=[REPLIES[n - 2]], usage=dict(
                prompt_tokens=1000 * n, completion_tokens=50, cost=0.01,
                prompt_tokens_details=dict(cached_tokens=800 * (n - 2), cache_write_tokens=100))), 200
        data = json.dumps(out).encode()
        self.send_response(code); self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)

srv = HTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
os.environ.update(OPENROUTER_BASE_URL=f"http://127.0.0.1:{srv.server_port}", OPENROUTER_API_KEY="test-key-not-real")
import agent as A
A.time.sleep = lambda s: None
tmp = Path(__file__).resolve().parent.parent / "runs" / "_openrouter_test"
shutil.rmtree(tmp, ignore_errors=True); (tmp / "corpus").mkdir(parents=True)
r = A.run_agent(A.OpenRouterBackend(session="s-1", providers=["Anthropic"]), name="Test Person", paper_id="G01-P01", generation=1, step=1, steps=5, budget=100,
                corpus_dir=tmp / "corpus", workspace=tmp / "ws", port=1, token="t", max_turns=6)
checks = []
def check(name, ok, detail=""): checks.append(bool(ok)); print(("PASS " if ok else "FAIL ") + name, detail)
h, b1 = seen[1]; b2, b3 = seen[2][1], seen[3][1]
check("retries after a 429", len(seen) == 4)
check("bearer key sent", h.get("Authorization") == "Bearer test-key-not-real")
check("tools sent on every request, in function format", all(len(b["tools"]) == 4 and b["tools"][0]["type"] == "function" and "parameters" in b["tools"][0]["function"] for _, b in seen))
check("caching, reasoning effort and session id set", b1["cache_control"] == {"type": "ephemeral"} and b1["reasoning"] == {"effort": "medium"} and b1["session_id"] == "s-1")
check("system prompt first, then the briefing", b1["messages"][0]["role"] == "system" and b1["messages"][1]["role"] == "user")
check("assistant message echoed unchanged with reasoning_details", b2["messages"][2] == REPLIES[0]["message"])
check("tool result uses tool role and matching id", b2["messages"][3]["role"] == "tool" and b2["messages"][3]["tool_call_id"] == "call_1" and b2["messages"][3]["content"].strip() == "42", b2["messages"][3]["content"][:30])
check("malformed tool arguments are bounced back to the model, not run", b3["messages"][-1]["role"] == "tool" and b3["messages"][-1]["content"].startswith("ERROR: Your message was cut off"))
check("paper submitted through the backend", r["status"] == "submitted" and r["submission"]["title"] == "Mock paper")
check("usage and cache counts read", r["usage"] == dict(input=(2000 - 100) + (3000 - 800 - 100) + (4000 - 1600 - 100), output=150, cache_read=2400, cache_write=300), str(r["usage"]))
check("cost taken from the provider", r["est_cost_usd"] == 0.03 and r["cost_source"] == "provider")
check("provider pinned with no fallback, serving provider recorded", b1.get("provider") == {"order": ["Anthropic"], "allow_fallbacks": False} and r["providers"] == ["Anthropic"])
check("key never reaches agent code", "test-key-not-real" not in json.dumps(r["transcript"], default=str))
shutil.rmtree(tmp)
print(f"\n{sum(checks)}/{len(checks)} checks passed"); sys.exit(0 if all(checks) else 1)
