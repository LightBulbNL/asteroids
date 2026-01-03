from constants import LINE_WIDTH
from circleshape import CircleShape
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.__colour = "white"

    def draw(self, screen):
        pygame.draw.circle(screen, self.__colour, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
