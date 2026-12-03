from fastapi import Request
from fastapi.responses import JSONResponse

ERRORS: dict[str, tuple[int, str]] = {
    "TAG_EMPTY": (400, "Your tag can't be empty"),
    "TAG_TOO_LONG": (400, "Keep your tag under 30 characters"),
    "TAG_TAKEN": (409, "That tag is already taken"),
    "LOBBY_FULL": (403, "The lobby is full (5/5). Try again when the next game starts."),
}


class AppError(Exception):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


async def app_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, AppError)
    status, message = ERRORS[exc.code]
    return JSONResponse(status_code=status, content={"error": exc.code, "message": message})
