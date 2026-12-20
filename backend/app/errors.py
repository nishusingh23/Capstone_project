from dataclasses import dataclass


@dataclass
class ApiError(Exception):
    code: str
    message: str
    status: int
    request_id: str = "unknown"


def error_envelope(error: ApiError) -> dict:
    return {
        "error": {
            "code": error.code,
            "message": error.message,
            "request_id": error.request_id,
        }
    }
