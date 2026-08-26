from pypdf import PdfReader


class PDFLoader:
    def load(self, pdf_path: str) -> str:
        reader = PdfReader(pdf_path)
        raw_text = "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

        return self._clean_text(raw_text)

    @staticmethod
    def _clean_text(text: str) -> str:
        return "\n".join(
            line.strip() for line in text.splitlines() if line.strip()
        )
