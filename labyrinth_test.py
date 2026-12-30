#imports
import pygame
import sys
import math
import random as ran
import time
from mobs.enemies import Harpy, Siren
from plyr import Theseus
from solids import Solid
from test import enemy_hitbox


pygame.init()
pygame.display.init()
pygame.font.init()

#the width and height of the screen obviously
SCREEN_WIDTH = 1480
SCREEN_HEIGHT = 850
#plyr cant go passed 0 or 1280 on the x axis, and 0 or 720 on the y axis

class Scene:
    def handle_event(self, ev): pass
    def update(self): pass
    def draw(self, surf): pass
    
class MenuScene(Scene):
    def __init__(self, game):
        self.game = game
        self.options = ["PLAY", "QUIT"]
        self.sel = 0

#prepin stuff to get loaded
class Game:
    def __init__(self):
        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
        self.solids = [Solid("ground.jpg", 0, 510, SCREEN_WIDTH, 210)]
        pygame.display.set_caption("The Labyrinth")
        self.scene: Scene = MenuScene(self)

    def sirens(self):
        self.Sireny = Siren(12,210)
        self.Sireny.render(self.screen)

    def sirensMove(self):
        self.Sireny.move()
        self.Sireny.apply_gravity(self.solids)
        self.Sireny.render(self.screen)
        
    def harpy(self):
        self.harp = Harpy(500,100)
        self.harp.render(self.screen)

    def harpyMove(self):
       #self.harp.move()
        self.harp.apply_gravity(self.solids)
        self.harp.render(self.screen)

    def TheseusInitial(self):
        self.theo = Theseus(640,360)
        self.theo.render(self.screen)

    def Theseus(self):
        keys = pygame.key.get_pressed()
        self.theo.move(keys)
        self.theo.apply_gravity(self.solids)
        self.theo.light_attack(self.screen, keys)
        self.theo.heavy_attack(self.screen, keys)
        self.theo.dodges(keys)
        self.theo.blocks(self.screen, keys)
        self.theo.render(self.screen)
        self.theo.hp(self.screen)

    def testing(surface):
        enemy_hitbox(surface)
        pygame.draw.rect(surface, (255, 255, 255), enemy_hitbox, 2)

    def draw_solids(self, surface):
        for solid in self.solids:
            solid.draw(surface)

#the actual loading and playing of the game
    def run(self):
        self.TheseusInitial()
        self.sirens()
        self.harpy()

#refreshes every frame
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            self.screen.fill((255, 255, 255))
            self.scene.draw(self.screen)
            self.Theseus()
            #temporarily removeing the monsters from the game for testing purposes
            #self.sirensMove()
            #self.harpyMove()
            self.draw_solids(self.screen)
            pygame.display.flip()
            self.clock.tick(60)
            

if __name__ == "__main__":
    Game().run()
