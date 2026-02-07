import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event #so we can log stuff when splitting
import random  #so we can use random.uniform for spawning new asteroids after initial split

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
       
    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle_change = random.uniform(20,50)
        new_vector_asteroid_1 = self.velocity.rotate(angle_change)
        new_vector_asteroid_2 = self.velocity.rotate(-angle_change)
        new_radius = self.radius = ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity  = new_vector_asteroid_1 * 1.2
        asteroid2.velocity  = new_vector_asteroid_2 * 1.2




    #example: velocity = velocity.rotate(random.randint(-30, 30))

