import pygame

pygame.font.init()
TITLE_FONT = pygame.font.SysFont(None, 60)
BTN_FONT = pygame.font.SysFont(None, 35)

# Valor por defecto
WORD_LENGTH = 5


def set_word_length(n):
    """Actualiza el largo configurado."""
    global WORD_LENGTH
    WORD_LENGTH = n


def get_word_length():
    """Retorna la longitud de palabra configurada."""
    return WORD_LENGTH


def draw_button(screen, text, rect, hover_color=(100,100,100), base_color=(70,70,70)):
    mouse = pygame.mouse.get_pos()
    color = hover_color if rect.collidepoint(mouse) else base_color
    pygame.draw.rect(screen, color, rect, border_radius=10)
    txt = BTN_FONT.render(text, True, (255,255,255))
    screen.blit(txt, (rect.x + rect.w//2 - txt.get_width()//2,
                      rect.y + rect.h//2 - txt.get_height()//2))


def run_settings_menu(screen):
    """Muestra el menú de ajustes sin cerrar la ventana principal."""
    clock = pygame.time.Clock()

    btn_len_4 = pygame.Rect(200, 220, 200, 55)
    btn_len_5 = pygame.Rect(200, 290, 200, 55)
    btn_len_6 = pygame.Rect(200, 360, 200, 55)

    btn_back = pygame.Rect(20, 20, 140, 45)   # botón volver arriba izquierda

    running = True
    while running:
        screen.fill((30, 30, 30))

        # Título
        title = TITLE_FONT.render("Ajustes", True, (255,255,255))
        screen.blit(title, (300 - title.get_width()//2, 100))

        # Botones de longitudes
        draw_button(screen, "4 letras", btn_len_4)
        draw_button(screen, "5 letras", btn_len_5)
        draw_button(screen, "6 letras", btn_len_6)

        # Botón volver
        draw_button(screen, "← Volver", btn_back)

        # Texto de longitud actual
        current_len_txt = BTN_FONT.render(f"Largo actual: {WORD_LENGTH}", True, (255,255,255))
        screen.blit(current_len_txt, (300 - current_len_txt.get_width()//2, 460))

        # Eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return

            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_len_4.collidepoint(event.pos):
                    set_word_length(4)

                elif btn_len_5.collidepoint(event.pos):
                    set_word_length(5)

                elif btn_len_6.collidepoint(event.pos):
                    set_word_length(6)

                elif btn_back.collidepoint(event.pos):
                    return  # ← volver al menú principal

        pygame.display.flip()
        clock.tick(60)
