import circleshape
import pygame
from logger import log_event
import random
from constants import *

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt): 
        self.speed_vector = self.velocity * dt
        self.position += self.speed_vector

    def split(self):
        self.kill()
        print(self.radius, ASTEROID_MIN_RADIUS)
        if self.radius <= ASTEROID_MIN_RADIUS:
            print("too small. die")
            return
        else:
            print("here")
            log_event("asteroid_split")
            degree = random.uniform(20, 50)
            new_angle1 = self.velocity.rotate(degree)
            new_angle2 = self.velocity.rotate(-degree)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid1.velocity = new_angle1 * 1.2
            new_asteroid2.velocity = new_angle2 * 1.2
