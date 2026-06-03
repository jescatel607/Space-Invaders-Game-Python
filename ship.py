import pygame
from settings import PLAYER_SPEED, BULLET_SIZE
from bullet import Bullet

class Ship(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
        self.x = pos[0]
        self.y = pos[1]
        # Ship info
        img_path = 'assets/ship.png'
        self.image = pygame.image.load(img_path)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.mask = pygame.mask.from_surface(self.image)
        self.ship_speed = PLAYER_SPEED
        # Ship status
        self.life = 3
        self.player_bullet = pygame.sprite.Group()

        def move_left(self):
            self.x -= self.ship_speed
        
        def move_up(self):
            self.y -= self.ship_speed

        def move_right(self):
            self.x += self.ship_speed

        def move_down(self):
            self.y += self.ship_speed

        def _shoot(self):
            bullet = Bullet((self.x, self.y), BULLET_SIZE)
            self.player_bullet.add(bullet)
        
        def update(self):
            self.rect = self.image.get_rect(self.rect.x, self.rect.y)
