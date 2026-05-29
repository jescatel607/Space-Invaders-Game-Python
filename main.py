import pygame
import sys
from settings import WIDITH, HEIGHT, NAV_THICKNESS
import time
from world import World

pygame.init()

screen = pygame.display.set_mode((WIDITH, HEIGHT + NAV_THICKNESS))
time.sleep(8)
pygame.display.set_caption("Space Invaders")

class Main:
    def __init__(self):
        world = World(self.screen)
        while True:
            self.screen.fill("black")
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        world.player_move(attack = True)
                        pass
            world.player_move()
            world.update()
            pygame.display.update()
            self.FPS.tick(30)


if __name__ == "__main__":
    pass