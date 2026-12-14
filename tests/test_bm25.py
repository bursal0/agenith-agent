from services.bm25 import BM25Index, tokenize


def test_tokenizer_folds_turkish_and_english_case_and_accents() -> None:
    assert tokenize("İSTANBUL'da Işık ÖZET, the QUICK fox!") == [
        "istanbul",
        "da",
        "isik",
        "ozet",
        "the",
        "quick",
        "fox",
    ]


def test_tokenizer_drops_single_letters_but_keeps_digits() -> None:
    assert tokenize("a b 7 ab") == ["7", "ab"]


def test_bm25_ranks_the_most_relevant_document_first() -> None:
    index = BM25Index(
        [
            "The cat sat on the mat.",
            "Revenue grew by twenty percent in the third quarter.",
            "Quarterly revenue report: revenue, revenue and margin.",
        ]
    )

    ranked = index.top_n("revenue margin", 3)

    assert [position for position, _ in ranked][:2] == [2, 1]
    assert all(position != 0 for position, _ in ranked)


def test_bm25_matches_turkish_text_typed_without_turkish_characters() -> None:
    index = BM25Index(["Şirketin özet raporu", "Hava durumu bugün güneşli"])

    assert index.top_n("sirketin ozet", 2)[0][0] == 0


def test_bm25_rare_terms_weigh_more_than_common_terms() -> None:
    index = BM25Index(
        [
            "common common rare",
            "common common common",
            "common filler words",
        ]
    )
    scores = index.scores("rare")

    assert scores[0] > 0
    assert scores[1] == scores[2] == 0


def test_bm25_returns_nothing_for_unknown_terms_or_empty_corpus() -> None:
    assert BM25Index(["alpha beta"]).top_n("gamma", 5) == []
    assert BM25Index([]).top_n("gamma", 5) == []
