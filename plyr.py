#imports
import pygame
import time
import math
from body import Body
import body

#numbers to be reused
#to diff from simple tap to hold
JUMP_STRENGTH = -16.7 * 1.3
TAP_STRENGTH = -10.5 * 1.3
#adds smoothness to jumps
JUMP_BUFFER = 9

#so you can go faster in the air
AIR_SPEED = 7.5

#if i wanted other players, i dont know y but like this is how i was told to do it so yea
class plyr(Body):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.image = "default plyr"
        self.facing = True
        self.jump_held = False
        self.jump_buffer = 0
        self.top = 0
        self.height = 100

    #so he can bleed
    def get_hurtbox(self):
        return pygame.Rect(self.x, self.y + self.top, 100, self.height)
    
    #so he can be seen
    def render(self, surface):
        #makes mboi turn
        if self.facing:
            surface.blit(self.image, (self.x, self.y))
        else:
            surface.blit(pygame.transform.flip(self.image, True, False), (self.x, self.y))
        
        #i wanna see him get hurt
        pygame.draw.rect(surface, (255, 0, 0), self.get_hurtbox(), 2)

    #movement yknow
    def move(self, keys, speed = 5):
        if keys[pygame.K_w] and not self.jump_held:
            self.jump_buffer = JUMP_BUFFER
        self.jump_held = keys[pygame.K_w]

        if self.jump_buffer > 0 and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False
            self.jump_buffer = 0

        if self.jump_buffer > 0:
            self.jump_buffer -= 1

        if not keys[pygame.K_w] and self.vel_y < TAP_STRENGTH:
            self.vel_y = TAP_STRENGTH

        if not self.on_ground:
            speed = AIR_SPEED

        if keys[pygame.K_s]:
            self.image = self.crouch
            self.top = 40
            self.height = 60
            self.image = pygame.transform.scale(self.image, (100, 100))
            speed = 3.5
            if self.on_ground == False:
                body.GRAVITY = 7
        else:
            self.image = self.normal
            self.top = 0
            self.height = 100
            self.image = pygame.transform.scale(self.image, (100, 100))
            body.GRAVITY = 0.4 * (1.3 ** 2)
        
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
                            
#the big man
class Theseus(plyr):
    def __init__(self, x, y):
        super().__init__(x, y)

        self.normal = pygame.image.load("theseusn.png").convert_alpha()
        self.attack = pygame.image.load("theseusa.png").convert_alpha()
        self.block = pygame.image.load("theseusb.png").convert_alpha()
        self.crouch = pygame.image.load("theseusc.png").convert_alpha()
        self.iframes = pygame.image.load("theseusi.png").convert_alpha()
        
        self.image = self.normal
        self.image = pygame.transform.scale(self.image, (100, 100))