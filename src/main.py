import pygame
import sys
from src.menu import run_menu

def main():
    pygame.init()
    run_menu()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
