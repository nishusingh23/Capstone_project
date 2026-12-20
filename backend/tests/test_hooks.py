import json
import subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
SCRIPTS = PROJECT / ".github" / "hooks" / "scripts"


def run_hook(name: str, payload: dict) -> dict:
    result = subprocess.run(
        ["python3", str(SCRIPTS / name)],
        input=json.dumps(payload),
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(result.stdout)


def test_secret_guard_blocks_secret_write() -> None:
    result = run_hook(
        "secret_guard.py",
        {
            "tool_name": "apply_patch",
            "tool_input": {
                "path": "notes.md",
                "text": 'api_key="sk-abcdefghijklmnopqrstuvwxyz1234"',
            },
        },
    )
    assert result["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_bouncer_blocks_destructive_command() -> None:
    result = run_hook(
        "bouncer.py",
        {"tool_name": "run_in_terminal", "tool_input": {"command": "rm -rf notes"}},
    )
    assert result["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_sql_guard_blocks_non_select() -> None:
    result = run_hook(
        "sql_guard.py",
        {"tool_name": "execute_sql", "tool_input": {"sql": "DROP TABLE monthly_kpis"}},
    )
    assert result["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_tests_on_stop_guard_prevents_loop() -> None:
    result = run_hook("tests_on_stop.py", {"stop_hook_active": True})
    assert "continue" in result
