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
        self.left_held = False
        self.right_held = False
        self.attack_timer = 0

    #so he can bleed
    def get_hurtbox(self):
        return pygame.Rect(self.x, self.y + self.top, 100, self.height)
    
    #so he can be seen
    def render(self, surface):
        #makes mboi turn
        if self.facing:
            surface.blit(self.image, (self.x, self.y))
        else:
            ifextrawidth = self.image.get_width() - 100
            surface.blit(pygame.transform.flip(self.image, True, False), (self.x -ifextrawidth, self.y))

        #i wanna see him get hurt
        pygame.draw.rect(surface, (255, 0, 0), self.get_hurtbox(), 2)

    #small violence
    def light_attack(self, surface, keys):
        click = pygame.mouse.get_pressed()[0]

        #crouch light attack
        if click and not self.click_held and self.attack_timer == 0 and keys[pygame.K_s]:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 35

        #jumping light attack
        if click and not self.click_held and self.attack_timer == 0 and not self.on_ground:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 1

        #normal light attack
        if click and not self.click_held and self.attack_timer == 0:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 23
        self.click_held = click

        #hitbox stuff
        #on ground
        if self.attack_timer > 0 and self.on_ground:
            self.attack_timer -= 1

            if self.facing:
                attack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            else:
                attack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            pygame.draw.rect(surface, (0, 255, 0), attack_rect, 2)

        #off ground
        elif self.attack_timer > 0:
            if self.facing:
                attack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            else:
                attack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            pygame.draw.rect(surface, (0, 255, 0), attack_rect, 2)

    #big violence
    def heavy_attack(self, surface, keys):
        click = pygame.mouse.get_pressed()[2]

        #crouch heavy attack
        if click and not self.click_held and self.attack_timer == 0 and keys[pygame.K_s]:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 65

        #jumping heavy attack
        if click and not self.click_held and self.attack_timer == 0 and not self.on_ground:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 1 #SIX SEVEN >D

        #normal heavy attack
        if click and not self.click_held and self.attack_timer == 0:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 55
        self.click_held = click

        #timer and hitbox stuff
        #on ground
        if self.attack_timer > 0 and self.on_ground:
            self.attack_timer -= 1

            if self.facing:
                attack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            else:
                attack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            pygame.draw.rect(surface, (0, 255, 0), attack_rect, 2)

        #off ground
        elif self.attack_timer > 0:
            if self.facing:
                attack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            else:
                attack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            pygame.draw.rect(surface, (0, 255, 0), attack_rect, 2)
            
    #movement yknow
    def move(self, keys, speed = 5):
        SWING_AIR_SPEED = 4
        if self.attack_timer > 0:
            if not self.on_ground:
                body.GRAVITY = max(body.GRAVITY, 1)
                if keys[pygame.K_d] and self.x + SWING_AIR_SPEED <= 1180:
                    self.x += SWING_AIR_SPEED
                if keys[pygame.K_a] and self.x - SWING_AIR_SPEED >= 0:
                    self.x -= SWING_AIR_SPEED
            return
        
        if self.attack_timer > 0:
            return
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
            self.image = pygame.transform.scale(self.crouch, (100, 100))
            self.top = 40
            self.height = 60
            speed = 3.5
            if self.on_ground == False:
                body.GRAVITY = 7
        else:
            self.image = pygame.transform.scale(self.normal, (100, 100))
            self.top = 0
            self.height = 100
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

        #current states
        self.normal = pygame.image.load("theseusn.png").convert_alpha()
        self.lightAttack = pygame.image.load("theseusl.png").convert_alpha()
        self.heavyAttack = pygame.image.load("theseush.png").convert_alpha()
        self.block = pygame.image.load("theseusb.png").convert_alpha()
        self.crouch = pygame.image.load("theseusc.png").convert_alpha()
        self.iframes = pygame.image.load("theseusi.png").convert_alpha()
        
        self.image = pygame.transform.scale(self.normal, (100, 100))