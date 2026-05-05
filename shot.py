from circleshape import CircleShape
import pygame
from constants import SHOT_RADIUS, LINE_WIDTH, PLAYER_SHOT_SPEED

class Shot(CircleShape):
    def __init__(self, x, y, radius=SHOT_RADIUS):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt