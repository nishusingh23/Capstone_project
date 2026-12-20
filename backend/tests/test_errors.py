from app.errors import ApiError, error_envelope


def test_api_error_uses_stable_error_envelope() -> None:
    error = ApiError(
        code="LLM_NOT_CONFIGURED",
        message="No model key is configured.",
        status=503,
        request_id="req-test",
    )

    assert error_envelope(error) == {
        "error": {
            "code": "LLM_NOT_CONFIGURED",
            "message": "No model key is configured.",
            "request_id": "req-test",
        }
    }
