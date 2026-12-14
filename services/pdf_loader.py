from io import BytesIO
from pathlib import Path

from pypdf import PdfReader

from models.retrieval import PageText

PDFSource = str | Path | bytes


class PDFLoader:
    def load(self, pdf_path: str) -> str:
        """Return the cleaned text of the whole PDF as one string."""
        return "\n".join(
            page.text for page in self.load_pages(pdf_path) if page.text
        )

    def load_pages(self, source: PDFSource) -> list[PageText]:
        """Return cleaned text for every page, keeping 1-based page numbers.

        Pages without extractable text are kept with an empty string so the
        page count stays accurate.
        """
        reader = PdfReader(BytesIO(source) if isinstance(source, bytes) else source)

        return [
            PageText(
                page_number=page_number,
                text=self._clean_text(page.extract_text() or ""),
            )
            for page_number, page in enumerate(reader.pages, start=1)
        ]

    @staticmethod
    def _clean_text(text: str) -> str:
        return "\n".join(
            line.strip() for line in text.splitlines() if line.strip()
        )
