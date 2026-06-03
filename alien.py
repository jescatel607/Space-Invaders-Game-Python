import pygame
from settings import BULLET_SIZE
from bullet import Bullet

class Alien(pygame.sprite.Sprite):
    def __init__ (self, pos, size, row_num):
        super().__init__()
        self.x = pos[0]
        self.y = pos[1]
        
        # Alien info
        img_path = f'assets/alien{row_num}.png'
        self.image = pygame.image.load(img_path)
        self.image = pygame.transform.scale(self.image, (size, size))
        self.rect = self.image.get_rect(self.image)
        self.mask = pygame.mask.from_surface(self.image)
        self.move_speed = 5
        self.to_direction = 1
        # Alien status

    def right(self):
        self.x += self.move_speed

    def left(self):
        self.x -= self.move_speed
    
    def move_bottom(self):
        self.y += self.move_speed

    def _shoot(self):
        specific_pos = (self.rect.centerx - (BULLET_SIZE // 2), self.rect.centery)
        self.bullets.add(specific_pos, BULLET_SIZE, "enemy")
    
    def update(self):
        self.rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y))