from random import Random, random
from tkinter.constants import NONE

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        rgen = Random()
        random_angle = rgen.uniform(20.0, 50.0)

        new_asteroid1 = Asteroid(self.position.x, self.position.y, self.radius / 2)
        new_asteroid1.velocity = self.velocity.rotate(random_angle)

        new_asteroid2 = Asteroid(self.position.x, self.position.y, self.radius / 2)
        new_asteroid2.velocity = self.velocity.rotate(-random_angle)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
