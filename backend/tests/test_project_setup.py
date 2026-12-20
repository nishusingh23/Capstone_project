from pathlib import Path


def test_backend_pyproject_configures_package_and_test_lint_tools() -> None:
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"

    assert pyproject.exists()
    content = pyproject.read_text(encoding="utf-8")
    assert "[tool.pytest.ini_options]" in content
    assert "[tool.ruff]" in content
    assert 'pythonpath = [".", ".."]' in content
