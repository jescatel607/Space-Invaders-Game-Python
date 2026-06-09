import pygame
from settings import PLAYER_SPEED, BULLET_SIZE
from bullet import Bullet

class Ship(pygame.sprite.Sprite):
    def __init__(self, pos, size):
        super().__init__()
       
        img_path = 'ship/ship.png' 
        self.image = pygame.image.load(img_path)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect(topleft=pos)
        self.mask = pygame.mask.from_surface(self.image)
        self.ship_speed = PLAYER_SPEED
        # Ship status
        self.life = 3
        self.player_bullets = pygame.sprite.Group()

    
    def move_left(self):
        self.rect.x -= self.ship_speed 

    def move_up(self):
        self.rect.y -= self.ship_speed

    def move_right(self):
        self.rect.x += self.ship_speed

    def move_bottom(self):
        self.rect.y += self.ship_speed

    def _shoot(self):
        bullet = Bullet((self.rect.x, self.rect.y), BULLET_SIZE, "player")
        self.player_bullets.add(bullet)

    def update(self):
        pass 