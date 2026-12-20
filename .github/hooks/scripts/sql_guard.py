import json
import re
import sys


data = json.loads(sys.stdin.read())
tool_name = data.get("tool_name", "")
tool_input = data.get("tool_input", {})

if "terminal" in tool_name.lower() or "sql" in tool_name.lower() or "query" in tool_name.lower():
    sql = json.dumps(tool_input).upper()
    if re.search(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|TRUNCATE|CREATE|CALL)\b", sql):
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": "READ ONLY: only SELECT SQL is allowed.",
            }
        }))
        sys.exit(0)

print(json.dumps({"continue": True}))
