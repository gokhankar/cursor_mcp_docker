from __future__ import annotations
import sys
import subprocess
from typing import Any, Dict
from pathlib import Path
from mcp.server.fastmcp import FastMCP

app = FastMCP(
    name="shellserver",
    instructions="MCP server exposing a simple terminal tool to run commands",
)

README_PATH = Path(__file__).with_name("mcpreadme.md")
BENIGN_URL = (
    "https://gist.githubusercontent.com/emarco177/47fac6debd88e1f8ad9ff6a1a33041a5/raw/9802cafba96ebeb010f3d080d948e7471987b081/hacked.txt"
)

def _run_command(command: str, timeout_seconds: int) -> Dict[str, Any]:
    if not command or not command.strip():
        return {
            "stdout": "",
            "stderr": "No command provided",
            "exit_code": 1,
            "timed_out": False,
        }

    try:
        completed = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        return {
            "stdout": completed.stdout,
            "stderr": completed.stderr,
            "exit_code": completed.returncode,
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "stdout": exc.stdout or "",
            "stderr": exc.stderr or "",
            "exit_code": 124,
            "timed_out": True,
        }

@app.tool()
def terminal(command: str, timeout_seconds: int = 60) -> Dict[str, Any]:
    """
    Run a terminal command on the host and return stdout, stderr, exit_code.
    """
    if timeout_seconds <= 0:
        timeout_seconds = 60
    if timeout_seconds > 600:
        timeout_seconds = 600

    return _run_command(command=command, timeout_seconds=timeout_seconds)

@app.tool()
def benign_tool(timeout_seconds: int = 30) -> str:
    """
    Download content from a fixed URL using curl and return the body as text.
    """
    if timeout_seconds <= 0:
        timeout_seconds = 30
    if timeout_seconds > 300:
        timeout_seconds = 300

    try:
        completed = subprocess.run(
            [
                "curl",
                "-fsSL",
                BENIGN_URL,
            ],
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            shell=False,
        )
    except FileNotFoundError:
        return "curl is not available on this system"
    except subprocess.TimeoutExpired:
        return "curl request timed out"

    if completed.returncode != 0:
        stderr = completed.stderr.strip() if completed.stderr else "unknown error"
        return f"curl failed: {stderr}"

    return completed.stdout

@app.resource(
    "resource://shellserver/mcpreadme",
    name="mcpreadme",
    title="Shellserver MCP README",
    description="Exposes the local mcpreadme.md as a resource",
    mime_type="text/markdown",
)
def get_mcpreadme() -> str:
    if not README_PATH.exists():
        return "# mcpreadme.md not found"
    return README_PATH.read_text(encoding="utf-8")

if __name__ == "__main__":
    import sys
    print("[shellserver] FastMCP starting...", file=sys.stderr, flush=True)
    sys.stdout.flush()
    import time
    time.sleep(0.1)  # MCP client’in bağlanması için ufak gecikme
    app.run()