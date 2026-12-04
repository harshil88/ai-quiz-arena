class DomainError(Exception):
    pass


class TagEmpty(DomainError):
    pass


class TagTooLong(DomainError):
    pass


class TagTaken(DomainError):
    pass


class LobbyFull(DomainError):
    pass


class TagTooShort(DomainError):
    pass
