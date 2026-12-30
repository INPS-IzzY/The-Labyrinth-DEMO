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

#adds smoothness to light attacks
LIGHT_ATTACK_BUFFER = 9

#adds smoothness to heavy attacks
HEAVY_ATTACK_BUFFER = 10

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
        self.lattack_buffer = 0
        self.hattack_buffer = 0
        self.top = 0
        self.height = 100
        self.left_held = False
        self.right_held = False
        self.space_held = False
        self.blocking = False
        self.attack_timer = 0
        self.spotDodge_timer = 0
        self.roll_timer = 0
        self.attack_cooldown = 0
        self.max_hp = 100
        self.cur_hp = 17

    #so he can bleed
    def get_hurtbox(self):
        if self.spotDodge_timer > 50 or self.roll_timer > 25:
            return pygame.Rect(0, 0, 0, 0)
        return pygame.Rect(self.x, self.y + self.top, 100, self.height)
        
    
    #so he can be seen
    def render(self, surface):
        #makes mboi turn
        #right
        if self.facing:
            surface.blit(self.image, (self.x, self.y))
        #left
        else:
            ifextrawidth = self.image.get_width() - 100
            surface.blit(pygame.transform.flip(self.image, True, False), (self.x -ifextrawidth, self.y))

        #i wanna see him get hurt
        pygame.draw.rect(surface, (255, 0, 0), self.get_hurtbox(), 2)

    def hp(self, surface):
        surface.blit(self.final, (30, 30))
        max_hearts = (self.max_hp - 20) // 20
        for i in range(max_hearts):
            surface.blit(self.empty, (60 + (i * 30), 30))
        cur_hearts = self.cur_hp // 20
        for i in range(cur_hearts):
            surface.blit(self.full, (30 + (i * 30), 30))
        leftover = self.cur_hp % 20
        surface.blit(self.full, (30 + (cur_hearts * 30), 30), (0, 0, leftover * 1.5, 30))

    #small violence
    def light_attack(self, surface, keys):
        #left click
        click = pygame.mouse.get_pressed()[0]

        #start the buffer
        if click and not self.left_held:
            self.lattack_buffer = LIGHT_ATTACK_BUFFER
        self.left_held = click
        
        #the attack buffer countdown
        if self.lattack_buffer > 0:
            self.lattack_buffer -= 1

        #so attack cooldown is decreasing
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1

        #cant light attack while dodging
        if self.spotDodge_timer > 50 or self.roll_timer > 22:
            return

        #cant light attack while blocking
        if self.blocking:
            return

        #crouch light attack
        if self.lattack_buffer > 0 and self.attack_timer == 0 and keys[pygame.K_s] and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 17
            self.attack_cooldown = 30
        
        #jumping light attack
        if self.lattack_buffer > 0 and self.attack_timer == 0 and not self.on_ground and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 1
            self.attack_cooldown = 25

        #normal light attack
        if self.lattack_buffer > 0 and self.attack_timer == 0 and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.lightAttack, (200, 100))
            self.attack_timer = 11
            self.attack_cooldown = 25

        #light timer and hitbox stuff
        #light on ground
        if self.attack_timer > 0 and self.on_ground:
            self.attack_timer -= 1
            #right
            if self.facing:
                lattack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            #left
            else:
                lattack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            #hitbox
            pygame.draw.rect(surface, (0, 255, 0), lattack_rect, 2)

        #light off ground
        elif self.attack_timer > 0:
            #right
            if self.facing:
                lattack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            #left
            else:
                lattack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            #hitbox
            pygame.draw.rect(surface, (0, 255, 0), lattack_rect, 2)

    #big violence
    def heavy_attack(self, surface, keys):
        #right click
        click = pygame.mouse.get_pressed()[2]

        #start the buffer
        if click and not self.right_held:
            self.hattack_buffer = HEAVY_ATTACK_BUFFER
        self.right_held = click
        
        #the attack buffer countdown
        if self.hattack_buffer > 0:
            self.hattack_buffer -= 1

        #cant heavy attack while dodging
        if self.spotDodge_timer > 50 or self.roll_timer > 22:
            return

        #cant light attack while blocking
        if self.blocking:
            return
        
        #crouch heavy attack
        if self.hattack_buffer > 0 and self.attack_timer == 0 and keys[pygame.K_s] and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 32
            self.attack_cooldown = 50

        #jumping heavy attack
        if self.hattack_buffer > 0 and self.attack_timer == 0 and not self.on_ground and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 1
            self.attack_cooldown = 40

        #normal heavy attack
        if self.hattack_buffer > 0 and self.attack_timer == 0 and self.attack_cooldown == 0:
            self.image = pygame.transform.scale(self.heavyAttack, (200, 100))
            self.attack_timer = 22
            self.attack_cooldown = 40

        #makes sure the button isnt being held
        self.right_held = click

        #heavy hitbox stuff 
        #heavy on ground
        if self.attack_timer > 0 and self.on_ground:
            #right
            if self.facing:
                hattack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            #left
            else:
                hattack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            #hitbox
            pygame.draw.rect(surface, (0, 255, 0), hattack_rect, 2)

        #heavy off ground
        elif self.attack_timer > 0:
            #right
            if self.facing:
                hattack_rect = pygame.Rect(self.x + 100, self.y, 100, 100)
            #left
            else:
                hattack_rect = pygame.Rect(self.x - 100, self.y, 100, 100)
            #hitbox
            pygame.draw.rect(surface, (0, 255, 0), hattack_rect, 2)

    #basic movement yknow
    def move(self, keys, speed = 6):
        SWING_AIR_SPEED = 4
        #cant move while dodging
        if self.spotDodge_timer > 50 or self.roll_timer > 25:
            return
        if self.roll_timer > 22 and self.on_ground:
            return
        #movement while attacking
        if self.attack_timer > 0:
            #attacking in the air
            if not self.on_ground:
                body.GRAVITY = max(body.GRAVITY, 1)
                #if moving right
                if keys[pygame.K_d] and self.x + SWING_AIR_SPEED <= 1380:
                    self.x += SWING_AIR_SPEED
                #if moving left
                if keys[pygame.K_a] and self.x - SWING_AIR_SPEED >= 0:
                    self.x -= SWING_AIR_SPEED
            return
        
        #start the buffer
        if keys[pygame.K_w] and not self.jump_held and not self.blocking:
            self.jump_buffer = JUMP_BUFFER
        self.jump_held = keys[pygame.K_w]
        #jump if w was pressed during the buffer
        if self.jump_buffer > 0 and self.on_ground:
            self.vel_y = JUMP_STRENGTH
            self.on_ground = False
            self.jump_buffer = 0
        #the jump buffer countdown
        if self.jump_buffer > 0:
            self.jump_buffer -= 1

        #tap jump
        if not keys[pygame.K_w] and self.vel_y < TAP_STRENGTH:
            self.vel_y = TAP_STRENGTH
        #jumping distance
        if not self.on_ground:
            speed = AIR_SPEED

        #crouching
        if keys[pygame.K_s] and not self.blocking:
            self.image = pygame.transform.scale(self.crouch, (100, 100))
            self.top = 40
            self.height = 60
            speed = 3.5
            #crouching midair
            if self.on_ground == False:
                body.GRAVITY = 7
        #not crouching
        else:
            self.image = pygame.transform.scale(self.normal, (100, 100))
            self.top = 0
            self.height = 100
            body.GRAVITY = 0.4 * (1.3 ** 2)

        if self.blocking:
            speed = 2.5
        
        #sprinting right with D
        if keys[pygame.K_d] and keys [pygame.K_LSHIFT] and not self.blocking:
            self.x += speed * 1.6
            self.facing = True
            

        #walking right with D
        elif keys[pygame.K_d]:
            self.x += speed
            self.facing = True
            

        #sprinting left with A      
        if keys[pygame.K_a] and keys [pygame.K_LSHIFT] and not self.blocking:
            self.x -= speed * 1.6
            self.facing = False
            

        #walking left with A      
        elif keys[pygame.K_a]:
            self.x -= speed
            self.facing = False

        #keeps him on screen
        self.x = max(0, min(self.x, 1380))

    #dodging and iframes stuff, soulslike bread and butter
    def dodges(self, keys, speed = 14):

        #spot dodge
        press = keys[pygame.K_SPACE]

        #will the spot dodge go through
        if press and not self.space_held and self.on_ground and self.spotDodge_timer == 0 and self.attack_timer == 0 and not self.blocking:
            self.spotDodge_timer = 70

        #will the player roll
        elif press and not self.space_held and self.spotDodge_timer > 50 and self.roll_timer == 0 and not self.blocking:
            self.spotDodge_timer = 50
            self.roll_timer = 50

        #air roll
        elif press and not self.space_held and not self.on_ground and self.spotDodge_timer == 0 and self.roll_timer == 0 and self.attack_timer == 0:
            self.spotDodge_timer = 50
            self.roll_timer = 50
            body.GRAVITY = 0.4 * (1.3 ** 2)

        #makes sure the button isnt held
        self.space_held = press

        #spot dodge cooldown
        if self.spotDodge_timer > 0:
            self.spotDodge_timer -= 1

        #how long the spot dodge is active for
        if self.spotDodge_timer > 50:
            self.image = pygame.transform.scale(self.spotDodge, (100, 100))

        #roll cooldown
        if self.roll_timer > 0:
            self.roll_timer -= 1
        #when roll is active
        if self.roll_timer > 25:
            if not self.on_ground:
                speed = 10
            #keeps the roll straight mid air
            if self.roll_timer > 30:
                self.vel_y = 0
            else:
                body.GRAVITY = 2
            #if facing right
            if self.facing:
                self.x += speed
            #if facing left
            else:
                self.x -= speed
            #keeps him on the screen
            self.x = max(0, min(self.x, 1380))
            #the animation
            self.image = pygame.transform.scale(self.roll, (100, 100))

    #blocking
    def get_blockbox(self, keys):
        if keys[pygame.K_f] and self.on_ground and self.attack_timer == 0 and self.spotDodge_timer <= 50 and self.roll_timer <= 22:
            self.blocking = True
            self.image = pygame.transform.scale(self.block, (100, 100))
            return pygame.Rect(self.x - 15, self.y - 15, 130, 130)
        else:
            self.blocking = False
            return pygame.Rect(self.x, self.y, 0, 0)
    def blocks(self, surface, keys):
        pygame.draw.rect(surface, (0, 255, 160), self.get_blockbox(keys), 2)
            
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
        self.spotDodge = pygame.image.load("theseusd.png").convert_alpha()
        self.roll = pygame.image.load("theseusr.png").convert_alpha()
        self.parry = pygame.image.load("theseusp.png").convert_alpha()
        
        self.image = pygame.transform.scale(self.normal, (100, 100))

        #hearts
        self.full = pygame.transform.scale(pygame.image.load("heart_full.png").convert_alpha(), (30, 30))
        self.empty = pygame.transform.scale(pygame.image.load("heart_empty.png").convert_alpha(), (30, 30))
        self.final = pygame.transform.scale(pygame.image.load("heart_final.png").convert_alpha(), (30, 30))