import re
from typing import Any

from models.agent_trace import SourceReference
from models.tool_result import ToolResult

_CITATION = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")


class SourceCollector:
    """Keep citation numbers unique across all tool calls of one agent run.

    The first search keeps its own numbering ([1]..[n]). Later searches are
    renumbered *before* their output is shown to the LLM, and identical
    passages reuse their existing number. Because the LLM only ever sees the
    final numbers, the citations in its answer match ``sources``.
    """

    def __init__(self):
        self._sources: list[SourceReference] = []
        self._by_key: dict[tuple[int, int, str], int] = {}

    @property
    def sources(self) -> list[SourceReference]:
        return list(self._sources)

    def cited_in(self, text: str) -> list[SourceReference]:
        """Return only the sources the final answer cites.

        Retrieval returns top-k passages, but some are irrelevant. When the
        answer cites anything, showing uncited passages only adds noise. When
        it cites nothing, every retrieved source is kept for transparency.
        """
        cited: set[int] = set()
        for match in _CITATION.finditer(text):
            cited.update(int(number) for number in match.group(1).split(","))

        if not cited:
            return self.sources

        return [source for source in self._sources if source.index in cited]

    def absorb(self, result: ToolResult) -> ToolResult:
        output = result.output
        if not result.success or not isinstance(output, dict):
            return result

        raw_sources = output.get("sources")
        if not isinstance(raw_sources, list) or not raw_sources:
            return result

        mapping: dict[int, int] = {}
        renumbered: list[dict[str, Any]] = []
        for raw in raw_sources:
            try:
                source = SourceReference.model_validate(raw)
            except ValueError:
                continue

            key = (source.document_id, source.page, source.snippet)
            index = self._by_key.get(key)
            if index is None:
                index = len(self._sources) + 1
                self._by_key[key] = index
                self._sources.append(source.model_copy(update={"index": index}))
            mapping[source.index] = index
            renumbered.append(self._sources[index - 1].model_dump())

        if all(old == new for old, new in mapping.items()):
            return result

        new_output = dict(output)
        new_output["sources"] = renumbered
        if isinstance(output.get("answer"), str):
            new_output["answer"] = self._rewrite_citations(output["answer"], mapping)

        return result.model_copy(update={"output": new_output})

    @staticmethod
    def _rewrite_citations(text: str, mapping: dict[int, int]) -> str:
        def replace(match: re.Match[str]) -> str:
            numbers = [int(part) for part in re.split(r"\s*,\s*", match.group(1))]
            return "".join(f"[{mapping.get(number, number)}]" for number in numbers)

        return _CITATION.sub(replace, text)
