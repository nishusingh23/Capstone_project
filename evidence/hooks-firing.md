# Hook Unit and Execution Evidence

## Unit evidence

`backend/tests/test_hooks.py` contains executable unit checks for:

- Secret Guard denial on credential-like file content
- Destructive Command Bouncer denial on `rm -rf`
- Read-only SQL Guard denial on `DROP TABLE`
- Tests-on-Stop anti-loop behavior

The unit suite passed: 28 backend tests passed in the latest validation run.

## Live VS Code evidence

Live hook firing in the VS Code Copilot Hook output panel is NOT YET CAPTURED.
The scripts and JSON configurations are present, but live executions must be
triggered manually in Agent mode. No live block is claimed until the output
panel or hook log is saved here.
