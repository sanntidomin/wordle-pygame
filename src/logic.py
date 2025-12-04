import random

def load_words(length):
    """Carga palabras desde /src/words/wordsN.txt"""
    path = f"src/words/words{length}.txt"
    with open(path, "r", encoding="utf8") as f:
        return [w.strip().lower() for w in f.readlines() if len(w.strip()) == length]


def choose_secret(length):
    words = load_words(length)
    return random.choice(words)


def evaluate_guess(secret, guess):
    """Devuelve lista de (letra, color) según la lógica Wordle."""
    from src.colors import GREEN, YELLOW, GRAY

    result = [(c, None) for c in guess]

    # Conteo de letras
    letter_count = {}
    for c in secret:
        letter_count[c] = letter_count.get(c, 0) + 1

    # Verdes
    for i, c in enumerate(guess):
        if c == secret[i]:
            result[i] = (c, GREEN)
            letter_count[c] -= 1

    # Amarillos y grises
    for i, (c, color) in enumerate(result):
        if color is None:
            if c in secret and letter_count[c] > 0:
                result[i] = (c, YELLOW)
                letter_count[c] -= 1
            else:
                result[i] = (c, GRAY)

    return result
