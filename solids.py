import pygame

class Solid:
    def __init__(self, image_file, x, y, width, height):
        self.image = pygame.image.load(image_file).convert()
        self.image = pygame.transform.scale(self.image, (width, height))
        self.rect = self.image.get_rect(topleft=(x, y))

    def draw(self, surface):
        surface.blit(self.image, self.rect)