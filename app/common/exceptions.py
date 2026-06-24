"""Domain exceptions, mapped to HTTP status codes in app/main.py."""


class ResourceNotFoundError(Exception):
    """Raised when a requested entity does not exist. -> HTTP 404."""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class BusinessRuleError(Exception):
    """Raised when a business rule is violated (e.g. duplicate SKU, negative stock). -> HTTP 400."""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
