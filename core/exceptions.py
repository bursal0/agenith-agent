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
