import json
import re
import sys


PATTERNS = [
    r"sk-[A-Za-z0-9]{20,}",
    r"gh[pousr]_[A-Za-z0-9]{30,}",
    r"(?i)(api[_-]?key|secret|password|token)\s*[=:]\s*[\"'][^\"'\s]{8,}[\"']",
]

data = json.loads(sys.stdin.read())
tool_name = data.get("tool_name", "")
tool_input = data.get("tool_input", {})

def strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [item for nested in value.values() for item in strings(nested)]
    if isinstance(value, list):
        return [item for nested in value for item in strings(nested)]
    return []

text = "\n".join(strings(tool_input))
if any(word in tool_name.lower() for word in ("file", "edit", "patch")):
    if any(re.search(pattern, text) for pattern in PATTERNS):
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": "SECRET GUARD: credential-like content is prohibited.",
            }
        }))
        sys.exit(0)

print(json.dumps({"continue": True}))
