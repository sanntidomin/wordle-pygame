import os

def load_words(word_length):
    """
    Carga el archivo correcto según la longitud de palabra elegida.
    Devuelve una lista con todas las palabras en minúscula.
    """
    base_path = os.path.join(os.path.dirname(__file__), "..", "words")
    file_path = os.path.join(base_path, f"words_{word_length}.txt")

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"No se encontró el archivo: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        words = [line.strip().lower() for line in file.readlines() if line.strip()]

    return words
