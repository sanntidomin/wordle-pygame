import pygame
from src.colors import *
from pygame import Rect

pygame.font.init()
FONT = pygame.font.SysFont("arial", 45)

def draw_center_text(screen, text, y, color=WHITE):
    """Dibuja texto centrado."""
    surface = FONT.render(text, True, color)
    rect = surface.get_rect(center=(screen.get_width()//2, y))
    screen.blit(surface, rect)


def draw_grid(screen, length, attempts, guesses, evaluations):
    """Dibuja la grilla tipo wordle."""
    cell = 70
    margin_x = (screen.get_width() - cell * length) // 2
    margin_y = 120

    for row in range(attempts):
        for col in range(length):
            x = margin_x + col * cell
            y = margin_y + row * cell

            rect = Rect(x, y, cell, cell)

            # Fondo según evaluación
            if row < len(evaluations) and col < len(evaluations[row]):
                color = evaluations[row][col][1]
                pygame.draw.rect(screen, color, rect)

            pygame.draw.rect(screen, DARK_GRAY, rect, 3)

            # Letras
            if row < len(guesses) and col < len(guesses[row]):
                letter = guesses[row][col].upper()
                surface = FONT.render(letter, True, WHITE)
                text_rect = surface.get_rect(center=rect.center)
                screen.blit(surface, text_rect)
