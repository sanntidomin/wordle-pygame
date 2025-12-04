# validation.py

def is_valid_length(word: str, target_length: int) -> bool:
    """
    Verifica solo que la palabra tenga la longitud correcta.
    Ahora NO se valida contra la lista de palabras.
    """
    return len(word) == target_length


def is_valid_word(word: str, target_length: int) -> bool:
    """
    YA NO valida si la palabra existe en el diccionario.
    Solo importa que cumpla la longitud.
    """
    return is_valid_length(word, target_length)
