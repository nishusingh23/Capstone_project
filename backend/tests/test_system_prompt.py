from pathlib import Path


def test_system_prompt_separates_verified_observations_and_hypotheses() -> None:
    prompt = Path(__file__).resolve().parents[1] / "app" / "prompts" / "system.md"

    assert prompt.exists()
    content = prompt.read_text(encoding="utf-8")
    assert "verified observations" in content.lower()
    assert "hypotheses" in content.lower()
