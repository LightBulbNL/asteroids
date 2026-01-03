from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.__colour = "white"

    def draw(self, screen):
        pygame.draw.circle(screen, self.__colour, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # remove current asteroid
        self.kill()

        # if asteroid was already small, no need to split
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            random_angle = random.uniform(20, 50)
            random_angle_negative = random_angle * -1

            v1 = self.velocity.rotate(random_angle)
            v2 = self.velocity.rotate(random_angle_negative)

            new_radius = self.radius - ASTEROID_MIN_RADIUS

            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a2 = Asteroid(self.position.x, self.position.y, new_radius)

            a1.velocity = v1 * 1.2
            a2.velocity = v2 * 1.2