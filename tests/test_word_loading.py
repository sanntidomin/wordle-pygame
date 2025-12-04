from src.logic import load_words

def test_load_words_length():
    for n in [4, 5, 6, 7]:
        words = load_words(n)
        assert len(words) > 0
        assert all(len(w) == n for w in words)


def test_words_are_lowercase():
    words = load_words(5)
    assert all(w == w.lower() for w in words)
