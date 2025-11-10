from circleshape import *
import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            new_angle = random.uniform(20,50)
            new_direction_pos = self.velocity.rotate(new_angle)
            new_direction_neg = self.velocity.rotate(-new_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            new_obj_pos = Asteroids(self.position.x, self.position.y, new_radius)
            new_obj_pos.velocity = new_direction_pos * 1.2

            new_obj_neg = Asteroids(self.position.x, self.position.y, new_radius)
            new_obj_neg.velocity = new_direction_neg * 1.2


