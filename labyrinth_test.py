"""# Pseudocode

# Start function

# Menu
# - Play button
# TODO: Different versions or ways to start the game

# All runs start in the NPC area
# - Talk to Ariadne
# - Ariadne ties the string around your waist

# Theseus
# - Can move in two directions [left, right]
# - Can pick up items (e.g., sword, shield) 
# - Can use items [e]
# - Interact [q]
# - Can strike with weapons - starts with a sword
    # - Light attack [Left click]
    # - Heavy attack [Right click]
    # - Can block with weapon [space]
# Can jump - jumping [up arrow]
# Dodge-roll [double tap down arrow to dodge-roll backwards]
# Player can spot dodge and parry [spot-dodge is down arrow, parry is space at the perfect time]




# - Can interact with NPCs (e.g., talk to Ariadne, ask for hints [e]
# - Can check inventory [I]

#Bugs
#9/24 siren moves correctly but does not flip and stil registers as going the same direction even though it goes a diff direciton
Harpy not rendering
"""

#imports
import pygame
import sys
import math
import random as ran
import time
from mobs.enemies import Harpy, Siren
from plyr import Theseus
from solids import Solid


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
    
    def TheseusInitial(self):
        self.theo = Theseus(640,360)
        self.theo.render(self.screen)

    def TheseusMove(self):
        keys = pygame.key.get_pressed()
        self.theo.move(keys)
        self.theo.apply_gravity(self.solids)
        self.theo.render(self.screen)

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
            self.TheseusMove()
            self.sirensMove()
            self.harpy()
            self.draw_solids(self.screen)
            pygame.display.flip()
            self.clock.tick(60)
            

if __name__ == "__main__":
    Game().run()
