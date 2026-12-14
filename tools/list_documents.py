from core.base_tool import BaseTool
from models.context import Context
from models.tool_arguments import ListDocumentsArguments
from models.tool_result import ToolResult
from services.document_service import DocumentService
from tools.document_scope import document_summary


class ListDocumentsTool(BaseTool):
    name = "list_documents"
    description = "Lists the PDF documents in the user's library with their ids."
    arguments_model = ListDocumentsArguments

    def __init__(self, document_service: DocumentService):
        self._document_service = document_service

    async def execute(
        self,
        context: Context,
        arguments: ListDocumentsArguments,
    ) -> ToolResult:
        if context.user_id is None:
            return ToolResult(success=False, error="A signed-in user is required.")

        documents = self._document_service.list_for_user(context.user_id)
        return ToolResult(
            success=True,
            output={"documents": [document_summary(item) for item in documents]},
            summary=f"{len(documents)} documents in the library",
        )
