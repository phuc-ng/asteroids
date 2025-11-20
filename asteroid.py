import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, 
                           "white", 
                           self.position, 
                           self.radius, 
                           LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            first_velo = self.velocity.rotate(angle)
            second_velo = self.velocity.rotate(-angle)
            self.radius -= ASTEROID_MIN_RADIUS
            
            mini_asteroid1 = Asteroid(self.position[0], self.position[1], self.radius)
            mini_asteroid2 = Asteroid(self.position[0], self.position[1], self.radius)

            mini_asteroid1.velocity = first_velo * 1.2
            mini_asteroid2.velocity = second_velo * 1.2
