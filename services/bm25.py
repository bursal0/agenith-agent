import math
import re
import unicodedata
from collections import Counter

_TOKEN_PATTERN = re.compile(r"\w+", re.UNICODE)
# Turkish dotted/dotless I would otherwise casefold inconsistently
# ("İ" -> "i̇", "I" -> "i", "ı" stays "ı"); fold them all to "i".
_TURKISH_I = str.maketrans({"İ": "i", "I": "i", "ı": "i"})


def tokenize(text: str) -> list[str]:
    """Lowercase, strip accents and split text into word tokens.

    Accent stripping lets "ozet" match "özet", which helps users who type
    Turkish without Turkish characters. Single-letter tokens are dropped.
    """
    normalized = unicodedata.normalize(
        "NFKD", text.translate(_TURKISH_I).casefold()
    )
    without_marks = "".join(
        character
        for character in normalized
        if not unicodedata.combining(character)
    )
    return [
        token
        for token in _TOKEN_PATTERN.findall(without_marks)
        if len(token) > 1 or token.isdigit()
    ]


class BM25Index:
    """Okapi BM25 lexical ranking over an in-memory list of documents."""

    def __init__(self, documents: list[str], k1: float = 1.5, b: float = 0.75):
        self._k1 = k1
        self._b = b
        self._term_frequencies = [Counter(tokenize(text)) for text in documents]
        self._lengths = [sum(tf.values()) for tf in self._term_frequencies]
        self._average_length = (
            sum(self._lengths) / len(self._lengths) if self._lengths else 0.0
        )
        document_frequencies: Counter[str] = Counter()
        for term_frequency in self._term_frequencies:
            document_frequencies.update(term_frequency.keys())

        count = len(documents)
        self._idf = {
            term: math.log((count - frequency + 0.5) / (frequency + 0.5) + 1.0)
            for term, frequency in document_frequencies.items()
        }

    def __len__(self) -> int:
        return len(self._term_frequencies)

    def scores(self, query: str) -> list[float]:
        query_terms = set(tokenize(query))
        results: list[float] = []

        for term_frequency, length in zip(self._term_frequencies, self._lengths):
            score = 0.0
            length_norm = 1 - self._b + self._b * (
                length / self._average_length if self._average_length else 0.0
            )
            for term in query_terms:
                frequency = term_frequency.get(term, 0)
                if frequency == 0:
                    continue
                score += self._idf[term] * (
                    frequency * (self._k1 + 1)
                    / (frequency + self._k1 * length_norm)
                )
            results.append(score)

        return results

    def top_n(self, query: str, n: int) -> list[tuple[int, float]]:
        """Return up to n (document_index, score) pairs with a positive score."""
        ranked = sorted(
            (
                (index, score)
                for index, score in enumerate(self.scores(query))
                if score > 0
            ),
            key=lambda item: (-item[1], item[0]),
        )
        return ranked[:n]
