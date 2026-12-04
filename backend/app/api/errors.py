from fastapi import Request
from fastapi.responses import JSONResponse

from app.domain.errors import DomainError, LobbyFull, TagEmpty, TagTaken, TagTooLong, TagTooShort

ERRORS: dict[type[DomainError], tuple[str, int, str]] = {
    TagEmpty: ("TAG_EMPTY", 400, "Your tag can't be empty"),
    TagTooShort: ("TAG_TOO_SHORT", 400, "Your tag needs at least 2 characters"),
    TagTooLong: ("TAG_TOO_LONG", 400, "Keep your tag under 30 characters"),
    TagTaken: ("TAG_TAKEN", 409, "That tag is already taken"),
    LobbyFull: ("LOBBY_FULL", 403, "The lobby is full (6/6). Try again when the next game starts."),
}


async def domain_error_handler(request: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, DomainError)
    code, status, message = ERRORS[type(exc)]
    return JSONResponse(status_code=status, content={"error": code, "message": message})
