import pygame
import sys
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidField import AsteroidField
from shot import Shot


def main():
    # init local constants
    dt = 0

    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    asteroids = pygame.sprite.Group()
    asteroidField = pygame.sprite.Group()
    projectiles = pygame.sprite.Group()
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, projectiles)

    # dynamically adds a class variable

    asteroid_field = AsteroidField()
    player = Player(x=SCREEN_WIDTH//2, y=SCREEN_HEIGHT//2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.Surface.fill(screen, color=(0, 0, 0))
        # processes both how often input is detected and
        # magnitude of input
        dt = clock.tick(60) / 1000

        for updatable_element in updatable:
            updatable_element.update(dt)
        for drawable_element in drawable:
            drawable_element.draw(screen)

        for asteroid in asteroids:
            if asteroid.collision_check(player):
                print('Game Over!')
                sys.exit()
            for projectile in projectiles:
                if asteroid.collision_check(projectile):
                    asteroid.split()
                    projectile.kill()

        # refresh screen
        pygame.display.flip()


if __name__ == "__main__":
    main()
