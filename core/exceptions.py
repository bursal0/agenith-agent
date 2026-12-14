class ToolNotFoundError(Exception):
    pass


class DuplicateToolError(Exception):
    pass


class InvalidBrainResponseError(Exception):
    pass


class LLMServiceError(Exception):
    pass


class AgentLoopLimitError(Exception):
    pass


class EmailAlreadyRegisteredError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class InvalidAccessTokenError(Exception):
    pass


class ConversationNotFoundError(Exception):
    pass


class DocumentNotFoundError(Exception):
    pass


class InvalidDocumentError(Exception):
    """Raised when an uploaded file is not an acceptable, readable PDF."""


class DocumentTooLargeError(Exception):
    pass
