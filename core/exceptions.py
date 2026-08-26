class ToolNotFoundError(Exception):
    pass


class DuplicateToolError(Exception):
    pass


class InvalidBrainResponseError(Exception):
    pass


class LLMServiceError(Exception):
    pass
