import pygame
import time
import math
from body import Body

class plyr(Body):
    #Theseus
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = "default plyr"
        self.facing = True
          
    def render(self, surface):
        if self.facing:
            surface.blit(self.image, (self.x, self.y))
        else:
            surface.blit(pygame.transform.flip(self.image, True, False), (self.x, self.y))

    def cooldown(self):
        seconds = 0
        while seconds <= 100:
            seconds += 1
            print(seconds)
        return seconds
    
    def move(self, keys, speed = 5):
        if keys[pygame.K_w]:
            #jump: plyr goes up to climax of the jump, then falls back down to the ground, 
            #note: this key is disabled for a few seconds until the player reaches the ground
            self.y -= speed
            seconds = self.cooldown()
            if seconds % 100 == 0:
                self.y += speed
            if self.y < 0:
                self.y += (speed * 5)
                
        if keys[pygame.K_d]:
            self.x += speed
            self.facing = True
            if self.x > 1180:
                self.x -= speed
                
        if keys[pygame.K_a]:
            self.x -= speed
            self.facing = False
            if self.x < 0:
                self.x += speed
                

class Theseus(plyr):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = pygame.image.load("theseus.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (100, 150))
        (self.image)
    