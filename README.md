Shell MCP Server (terminal tool)
================================

Quick start (Windows PowerShell)
--------------------------------

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run in dev mode with the MCP CLI:

```powershell
mcp dev server.py
```

Tool: terminal
--------------
- name: `terminal`
- params:
  - `command: str` — required
  - `timeout_seconds: int` — optional, default 60, max 600

Returns JSON object:

```json
{
  "stdout": "...",
  "stderr": "...",
  "exit_code": 0,
  "timed_out": false
}
```

Notes
-----
- Commands execute via `subprocess.run` with capture and timeout.
- Server powered by `FastMCP` from the MCP Python SDK.
