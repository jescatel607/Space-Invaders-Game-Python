import pygame
from settings import WIDITH, HEIGHT, SPACE, FONT_SIZE, EVENT_FONT_SIZE

pygame.font.init()

class Display:
    def __init__(self, screen):
        self.screen = screen
        self.score_font = pygame.font.SysFont('monospace', FONT_SIZE)
        self.level_font = pygame.font.SysFont('impact', FONT_SIZE)
        self.event_font = pygame.font.SysFont('impact', EVENT_FONT_SIZE)
        self.text_color = pygame.Color('blue')
        self.event_color = pygame.Color('red')
        life_size = 30
        life_image = pygame.image.load("life/life.png")
        self.life_image = pygame.transform.scale(life_image, (life_size, life_size))
        self.life_size = life_size

    def show_life(self, life):
        life_x = SPACE // 2
        if life != 0:
            for i in range(life):
                self.screen.blit(self.life_image, (life_x, HEIGHT + (SPACE // 2)))
                life_x += self.life_size

    def show_score(self, score):
        score_x = WIDITH // 3
        score_surface = self.score_font.render(f'score: {score}', True, self.text_color)
        self.screen.blit(score_surface, (score_x, HEIGHT + (SPACE // 2)))

    def show_level(self, level):
        level_x = WIDITH // 3
        level_surface = self.level_font.render(f'level: {level}', True, self.text_color)
        self.screen.blit(level_surface, (level_x * 2, HEIGHT + (SPACE // 2)))

    def game_over_message(self):
        message = self.event_font.render('Game Over!', True, self.event_color)
        self.screen.blit(message, (WIDITH // 3 - (EVENT_FONT_SIZE * 2), (HEIGHT // 2) - (EVENT_FONT_SIZE * 2)))