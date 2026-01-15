import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import *
from player import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            dt = random.uniform(20,50)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            a = self.velocity.rotate(dt)
            b = self.velocity.rotate(-dt)
            ast1 = Asteroid(self.position.x,self.position.y,new_radius)
            ast2 = Asteroid(self.position.x,self.position.y,new_radius)
            ast1.velocity = a * 1.2
            ast2.velocity = b * 1.2

