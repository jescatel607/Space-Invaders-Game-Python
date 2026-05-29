import pygame
from ship import Ship
from alien import Alien
from settings import WIDITH, HEIGHT, NAV_THICKNESS, ENEMY_SPEED, CHARACTER_SIZE, BULLET_SIZE
from bullet import Bullet
from display import Display

class World:
    def __init__(self, screen):
        self.screen = screen
        self.player = pygame.sprite.GroupSingle()
        self.aliens = pygame.sprite.Group()
        self.bullets = Display(self.screen)
        self.game_over = False
        self.player_score = 1
        self.generate_world()