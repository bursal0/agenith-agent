from models.retrieval import PageText, TextChunk


class TextChunker:
    """Split page texts into overlapping, character-based chunks.

    Chunks never cross page boundaries, so every chunk can be cited with a
    single page number.
    """

    def __init__(self, chunk_size: int, chunk_overlap: int):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be greater than zero.")
        if not 0 <= chunk_overlap < chunk_size:
            raise ValueError("chunk_overlap must be in [0, chunk_size).")

        self._chunk_size = chunk_size
        self._chunk_overlap = chunk_overlap

    def chunk_pages(self, pages: list[PageText]) -> list[TextChunk]:
        chunks: list[TextChunk] = []

        for page in pages:
            for text in self.split_text(page.text):
                chunks.append(
                    TextChunk(
                        chunk_index=len(chunks),
                        page_number=page.page_number,
                        text=text,
                    )
                )

        return chunks

    def split_text(self, text: str) -> list[str]:
        text = text.strip()
        pieces: list[str] = []
        start = 0

        while start < len(text):
            end = min(start + self._chunk_size, len(text))
            if end < len(text):
                end = self._find_break(text, start, end)

            piece = text[start:end].strip()
            if piece:
                pieces.append(piece)

            if end >= len(text):
                break

            # Step back by the overlap but always move forward.
            start = max(end - self._chunk_overlap, start + 1)

        return pieces

    def _find_break(self, text: str, start: int, end: int) -> int:
        """Prefer ending a chunk at whitespace in the second half of the window."""
        minimum = start + max(self._chunk_size // 2, self._chunk_overlap + 1)
        break_at = max(text.rfind(" ", minimum, end), text.rfind("\n", minimum, end))

        return break_at if break_at > start else end
