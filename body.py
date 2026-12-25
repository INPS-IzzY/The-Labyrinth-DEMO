GRAVITY = 0.4 * (1.3 ** 2) #non arbitrary number but what does work best

class Body:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vel_y = 0
        self.on_ground = False
        self.has_gravity = True

    def apply_gravity(self, solids):
        if not self.has_gravity:
            return

        self.vel_y += GRAVITY
        self.y += self.vel_y

        self.on_ground = False
        my_rect = self.image.get_rect(topleft=(self.x, self.y))
        for solid in solids:
            if self.vel_y >= 0 and my_rect.colliderect(solid.rect):
                self.y = solid.rect.top - my_rect.height
                self.vel_y = 0
                self.on_ground = True