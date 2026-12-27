import random

from pygame import Rect, Surface
import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: Surface) -> Rect:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt:float):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS: return

        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        a1_vec = self.velocity.rotate(angle)
        a2_vec = self.velocity.rotate(angle * -1)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a1 = Asteroid(self.position, self.position, new_radius)
        a2 = Asteroid(self.position, self.position, new_radius)
        a1.velocity = a1_vec * 1.2
        a2.velocity = a2_vec * 1.2