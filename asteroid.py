import pygame
import random
from constants import ASTEROID_MIN_RADIUS
from circleshape import CircleShape


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen, color=(255, 255, 255), center=self.position, radius=self.radius)

    def update(self, dt):
        self.position += self.velocity*dt

    def split(self):
        old_radius = self.radius
        old_velocity = self.velocity
        old_position = self.position
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        new_radius = old_radius - ASTEROID_MIN_RADIUS
        random_angle = random.uniform(20, 50)

        # there is a lot of repeated code here
        new_velocity_1 = old_velocity.copy().rotate(random_angle) * 1.2
        new_velocity_2 = old_velocity.copy().rotate(-random_angle) * 1.2

        new_asteroid_1 = Asteroid(0, 0, new_radius)
        new_asteroid_1.position = old_position.copy()
        new_asteroid_1.velocity = new_velocity_1
        new_asteroid_2 = Asteroid(0, 0, new_radius)
        new_asteroid_2.position = old_position.copy()
        new_asteroid_2.velocity = new_velocity_2
