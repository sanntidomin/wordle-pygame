import pygame
import sys
from src.words import seleccionar_palabra_aleatoria
from src.game import jugar  # tu lógica de Wordle visual

WIDTH, HEIGHT = 600, 700
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)
HOVER = (140, 140, 140)

def draw_text(screen, text, size, x, y, color=WHITE):
    font = pygame.font.SysFont(None, size)
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=(x, y))
    screen.blit(surf, rect)

def draw_button(screen, text, rect, base_color, hover_color, mouse_pos):
    color = hover_color if rect.collidepoint(mouse_pos) else base_color
    pygame.draw.rect(screen, color, rect, border_radius=8)
    draw_text(screen, text, 30, rect.centerx, rect.centery)

def run_menu():
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Wordle PY")

    clock = pygame.time.Clock()
    state = "MENU"
    selected_length = 5  # por defecto

    while True:
        mouse_pos = pygame.mouse.get_pos()
        screen.fill(BLACK)

        if state == "MENU":
            draw_text(screen, "WORDLE PY", 60, WIDTH//2, 100)

            btn_play = pygame.Rect(180, 200, 240, 60)
            btn_settings = pygame.Rect(180, 290, 240, 60)
            btn_exit = pygame.Rect(180, 380, 240, 60)

            draw_button(screen, "JUGAR", btn_play, GRAY, HOVER, mouse_pos)
            draw_button(screen, "AJUSTES", btn_settings, GRAY, HOVER, mouse_pos)
            draw_button(screen, "SALIR", btn_exit, GRAY, HOVER, mouse_pos)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn_play.collidepoint(event.pos):
                        # elegir palabra aleatoria según longitud seleccionada
                        palabra = seleccionar_palabra_aleatoria(selected_length)
                        if palabra:
                            jugar(palabra)
                    elif btn_settings.collidepoint(event.pos):
                        state = "SETTINGS"
                    elif btn_exit.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

        elif state == "SETTINGS":
            draw_text(screen, "AJUSTES - Longitud de palabra", 50, WIDTH//2, 80)

            btn4 = pygame.Rect(180, 200, 240, 60)
            btn5 = pygame.Rect(180, 280, 240, 60)
            btn6 = pygame.Rect(180, 360, 240, 60)
            btn_back = pygame.Rect(180, 440, 240, 60)

            draw_button(screen, "4 LETRAS", btn4, GRAY, HOVER, mouse_pos)
            draw_button(screen, "5 LETRAS", btn5, GRAY, HOVER, mouse_pos)
            draw_button(screen, "6 LETRAS", btn6, GRAY, HOVER, mouse_pos)
            draw_button(screen, "VOLVER", btn_back, GRAY, HOVER, mouse_pos)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if btn4.collidepoint(event.pos):
                        selected_length = 4
                        state = "MENU"
                    elif btn5.collidepoint(event.pos):
                        selected_length = 5
                        state = "MENU"
                    elif btn6.collidepoint(event.pos):
                        selected_length = 6
                        state = "MENU"
                    elif btn_back.collidepoint(event.pos):
                        state = "MENU"

        pygame.display.flip()
        clock.tick(60)
