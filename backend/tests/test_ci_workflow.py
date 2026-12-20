from pathlib import Path


def test_ci_runs_backend_and_frontend_validation() -> None:
    workflow = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"

    assert workflow.exists()
    content = workflow.read_text(encoding="utf-8")
    for required in ("pytest", "ruff", "npm test", "npm run build"):
        assert required in content
