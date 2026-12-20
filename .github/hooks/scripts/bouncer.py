import json
import re
import sys


PATTERN = r"\b(rm|rmdir|del|erase|remove-item)\b|git push .*--force|DROP\s+(TABLE|DATABASE)|TRUNCATE"

data = json.loads(sys.stdin.read())
tool_name = data.get("tool_name", "")
tool_input = data.get("tool_input", {})
text = json.dumps(tool_input)

if "terminal" in tool_name.lower() and re.search(PATTERN, text, re.I):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "BOUNCER: destructive command blocked.",
        }
    }))
else:
    print(json.dumps({"continue": True}))
