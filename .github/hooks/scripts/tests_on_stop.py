import json
import subprocess
import sys
from pathlib import Path


data = json.loads(sys.stdin.read())
if data.get("stop_hook_active"):
    print(json.dumps({"continue": True}))
    sys.exit(0)

project = Path(__file__).resolve().parents[3]
backend = project / "backend"
venv_python = backend / ".venv" / "bin" / "python"
python = str(venv_python) if venv_python.exists() else sys.executable

try:
    result = subprocess.run(
        [python, "-m", "pytest", "-q"],
        cwd=backend,
        capture_output=True,
        text=True,
        timeout=280,
    )
except subprocess.TimeoutExpired:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "Stop",
            "decision": "block",
            "reason": "TESTS ON STOP: pytest timed out.",
        }
    }))
    sys.exit(0)

if result.returncode == 0:
    print(json.dumps({"continue": True}))
else:
    tail = "\n".join((result.stdout + result.stderr).splitlines()[-40:])
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "Stop",
            "decision": "block",
            "reason": "TESTS ON STOP: the suite is red.\n\n" + tail,
        }
    }))
