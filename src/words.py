import os
import random

# Carpeta actual donde está /src/
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Carpeta donde están los .txt
WORDS_DIR = os.path.join(BASE_DIR, "words")

def cargar_palabras(longitud):
    archivo = os.path.join(WORDS_DIR, f"words_{longitud}.txt")

    if not os.path.exists(archivo):
        print(f"[ERROR] No se encontró el archivo: {archivo}")
        return []

    try:
        with open(archivo, "r", encoding="utf-8") as f:
            palabras = [p.strip().lower() for p in f.readlines() if len(p.strip()) == longitud]
        return palabras

    except Exception as e:
        print(f"[ERROR] No se pudieron cargar palabras: {e}")
        return []

def seleccionar_palabra_aleatoria(longitud):
    palabras = cargar_palabras(longitud)

    if not palabras:
        print(f"[ERROR] No se encontraron palabras de {longitud} letras")
        return None

    return random.choice(palabras)
