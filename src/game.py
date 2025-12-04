import pygame
import sys

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
GRIS = (120, 124, 126)
AMARILLO = (201, 180, 88)
VERDE = (106, 170, 100)

# ---------------------------------------------
# Ventana emergente para GANAR / PERDER
# ---------------------------------------------
def ventana_resultado(screen, texto_principal, texto_secundario=""):
    font_title = pygame.font.SysFont("arial", 40)
    font_sub = pygame.font.SysFont("arial", 30)

    # Botones
    btn_reintentar = pygame.Rect(150, 380, 300, 60)
    btn_menu = pygame.Rect(150, 460, 300, 60)

    clock = pygame.time.Clock()

    while True:
        mouse_pos = pygame.mouse.get_pos()

        # Fondo translúcido
        overlay = pygame.Surface((600, 600), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        # Cuadro central
        pygame.draw.rect(screen, GRIS, (80, 120, 440, 350), border_radius=12)

        # Títulos
        screen.blit(font_title.render(texto_principal, True, BLANCO), (110, 150))
        if texto_secundario:
            screen.blit(font_sub.render(texto_secundario, True, BLANCO), (110, 220))

        # Botones
        pygame.draw.rect(screen, (160, 160, 160), btn_reintentar, border_radius=8)
        pygame.draw.rect(screen, (160, 160, 160), btn_menu, border_radius=8)

        screen.blit(font_sub.render("Jugar de nuevo", True, NEGRO),
                    (btn_reintentar.x + 40, btn_reintentar.y + 15))
        screen.blit(font_sub.render("Volver al menú", True, NEGRO),
                    (btn_menu.x + 50, btn_menu.y + 15))

        pygame.display.flip()
        clock.tick(60)

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_reintentar.collidepoint(mouse_pos):
                    return "REINTENTAR"

                if btn_menu.collidepoint(mouse_pos):
                    return "MENU"


# ---------------------------------------------
# Dibujo de la cuadricula del Wordle
# ---------------------------------------------
def dibujar_cuadricula(screen, intentos, longitud, palabra_objetivo):
    font = pygame.font.SysFont("arial", 48)

    for fila in range(6):  # 6 intentos
        for col in range(longitud):
            x = 100 + col * 60
            y = 100 + fila * 70
            rect = pygame.Rect(x, y, 55, 65)

            if fila >= len(intentos):
                pygame.draw.rect(screen, GRIS, rect, width=2)
                continue

            intento = intentos[fila]
            letra = intento[col] if col < len(intento) else ""

            if len(intento) == longitud:
                if letra == palabra_objetivo[col]:
                    color = VERDE
                elif letra in palabra_objetivo:
                    color = AMARILLO
                else:
                    color = GRIS
                pygame.draw.rect(screen, color, rect)
            else:
                pygame.draw.rect(screen, GRIS, rect, width=2)

            if letra:
                text = font.render(letra.upper(), True, BLANCO)
                screen.blit(text, (x + 10, y + 5))


# ---------------------------------------------
# Lógica principal del juego
# ---------------------------------------------
def jugar(palabra_objetivo: str):
    pygame.init()
    screen = pygame.display.set_mode((600, 600))
    pygame.display.set_caption("Wordle PY")

    longitud = len(palabra_objetivo)

    while True:  # Para permitir "Jugar de nuevo"
        intento_actual = ""
        intentos = []

        font_msg = pygame.font.SysFont("arial", 30)

        # LOOP del juego
        while True:
            screen.fill(NEGRO)

            dibujar_cuadricula(screen, intentos, longitud, palabra_objetivo)

            mensaje = f"Intento: {intento_actual.upper()}"
            screen.blit(font_msg.render(mensaje, True, BLANCO), (100, 500))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        return  # volver al menú

                    if event.key == pygame.K_BACKSPACE:
                        intento_actual = intento_actual[:-1]

                    elif event.key == pygame.K_RETURN:
                        if len(intento_actual) == longitud:
                            intentos.append(intento_actual.lower())

                            # GANASTE
                            if intento_actual.lower() == palabra_objetivo:
                                res = ventana_resultado(screen, "¡GANASTE!")
                                if res == "REINTENTAR":
                                    break  # inicia nueva partida
                                else:
                                    return  # volver menú

                            # PERDISTE
                            if len(intentos) == 6:
                                res = ventana_resultado(
                                    screen,
                                    "NO ADIVINASTE",
                                    f"La palabra era: {palabra_objetivo.upper()}"
                                )
                                if res == "REINTENTAR":
                                    break
                                else:
                                    return

                            intento_actual = ""

                    else:
                        if event.unicode.isalpha() and len(intento_actual) < longitud:
                            intento_actual += event.unicode.lower()

            pygame.display.flip()

        # Reinicia una nueva partida (MISMA PALABRA) si se eligió "REINTENTAR"
        continue
