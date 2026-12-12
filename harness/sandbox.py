"""Run scientist-written Python inside a macOS sandbox (sandbox-exec).

Inside the sandbox, code can read only its own workspace, the corpus and the
Python installation; write only to its workspace; and open network connections
only to the lab service on localhost. Everything else under the user's home
folder (the simulator, design notes, service state, credentials) is unreadable.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

HOME = str(Path.home())
VENV = str(Path(sys.prefix))
BASE = str(Path(sys.base_prefix))


def profile(workspace: Path, corpus: Path, port: int) -> str:
    ro = " ".join(f'(subpath "{p}")' for p in (workspace, corpus, VENV, BASE))
    return f"""(version 1)
(allow default)
(deny file-read* (subpath "{HOME}"))
(deny file-read* (subpath "/tmp") (subpath "/private/tmp") (subpath "/private/var/folders"))
(allow file-read-metadata (subpath "{HOME}"))
(allow file-read* {ro})
(deny file-write*)
(allow file-write* (subpath "{workspace}") (literal "/dev/null"))
(deny network*)
(allow network* (remote ip "localhost:{port}"))
(deny process-info*)
(allow process-info* (target self))
"""


def run_python(code: str, workspace: Path, corpus: Path, port: int, token: str, n: int, timeout: int = 300,
               max_chars: int = 8000) -> str:
    workspace, corpus = workspace.resolve(), corpus.resolve()
    (workspace / "tmp").mkdir(parents=True, exist_ok=True)
    script = workspace / f"cell_{n:03d}.py"
    script.write_text(code)
    sb = workspace / "tmp" / "profile.sb"
    sb.write_text(profile(workspace, corpus, port))
    env = dict(PATH="/usr/bin:/bin", HOME=str(workspace), TMPDIR=str(workspace / "tmp"), MPLBACKEND="Agg",
               MPLCONFIGDIR=str(workspace / "tmp"), PYTHONDONTWRITEBYTECODE="1",
               LAB_URL=f"http://localhost:{port}", LAB_TOKEN=token, CORPUS_DIR=str(corpus))
    try:
        r = subprocess.run(["/usr/bin/sandbox-exec", "-f", str(sb), str(Path(VENV) / "bin" / "python"), script.name],
                           cwd=workspace, env=env, capture_output=True, text=True, timeout=timeout)
        out = r.stdout + (("\n[stderr]\n" + r.stderr) if r.stderr.strip() else "")
    except subprocess.TimeoutExpired:
        out = f"[timed out after {timeout} s]"
    out = out.strip() or "[no output]"
    if len(out) > max_chars:
        out = out[: max_chars // 2] + f"\n... [{len(out) - max_chars} characters omitted] ...\n" + out[-max_chars // 2:]
    return out
