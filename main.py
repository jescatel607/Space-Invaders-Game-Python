import pygame, sys
from settings import WIDITH, HEIGHT, NAV_THICKNESS
import time

pygame.init()

screen = pygame.display.set_mode((WIDITH, HEIGHT + NAV_THICKNESS))
pygame.display.set_caption("Space Invader")
time.sleep(5)

class Main:
    def __init__(self, screen):
        self.screen = screen
        self.FPS = pygame.time.Clock()
    
    def main(self):
        world = world(self.screen)
        while True:
            self.screen.fill("black")

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        world.player_move(attack = True)
        
        world.player_move()
        world.update()
        pygame.display.update()
        self.FPS.tick(30)

if __name__ == "__main__":
    play = Main(screen)
    play.main