import pygame
from constants import *
from player import Player


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x=SCREEN_WIDTH//2, y=SCREEN_HEIGHT//2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # initialize screen
        pygame.Surface.fill(screen, color=(0, 0, 0))

        player.draw(screen)

        # refresh screen
        pygame.display.flip()
        dt = clock.tick(60)


if __name__ == "__main__":
    main()
