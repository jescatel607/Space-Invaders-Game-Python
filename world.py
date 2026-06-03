# Creating the Game World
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

    def generate_aliens(self):
        # generate opponents
        alien_cols = (WIDITH // CHARACTER_SIZE) // 2
        alien_rows = 3
        for y in range(alien_rows):
            for x in range(alien_cols):
                my_x = CHARACTER_SIZE * x
                my_y = CHARACTER_SIZE * y
                specific_pos = (my_x, my_y)
                self.aliens.add(Alien(specific_pos, CHARACTER_SIZE, y))

     # create and add player to the screen
    def _generate_world(self):
        # create the player's ship
        player_x, player_y = WIDITH // 2, HEIGHT - CHARACTER_SIZE
        center_size = CHARACTER_SIZE // 2
        player_pos = (player_x - center_size, player_y)
        self.player.add(Ship(player_pos, CHARACTER_SIZE))
        self._generate_aliens()

    def add_additionals(self):
        # add nav bar
        nav = pygame.Rect(0, HEIGHT, NAV_THICKNESS, WIDITH)
        pygame.draw.rect(self.screen, pygame.Color('grey'), nav)
        # render player's life, score and game level
        self.display.show_life(self.player.sprite.life)
        self.display.show_score(self.player_score)
        self.display.show_level(self.game_level)

    def player_move(self, attack = False):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and not self.game_over or keys[pygame.K_LEFT] and not self.game_over:
            if self.player.sprite.rect.left > 0:
                self.player.sprite.move_left()
        if keys[pygame.K_d] and not self.game_over or keys[pygame.K_RIGHT] and not self.game_over:
            if self.player.sprite.rect.right < WIDITH:
                self.player.sprite.move_right()
        if keys[pygame.K_w] and not self.game_over or keys[pygame.K_UP] and not self.game_over:
            if self.player.sprite.rect.top > 0:
                self.player.sprite.move_up()		
        if keys[pygame.K_s] and not self.game_over or keys[pygame.K_DOWN] and not self.game_over:
            if self.player.sprite.rect.bottom < HEIGHT:
                self.player.sprite.move_bottom()
        # game restart button
        if keys[pygame.K_r]:
            self.game_over = False
            self.player_score = 0
            self.game_level = 1
            for alien in self.aliens.sprites():
                alien.kill()
            self._generate_world()
        if attack and not self.game_over:
            self.player.sprite._shoot()
        
        def player_move(self, attack = False):
            keys = pygame.key.get_pressed()
            if keys[pygame.K_a] and not self.game_over or keys [pygame.K_LEFT] and not self.game_over:
                if self.player.sprite.rect.left > 0:
                    self.player.sprite.move_left()
                if keys[pygame.K_d] and not self.game_over or keys[pygame.K_RIGHT] and not self.game_over:
                    if self.player.sprite.rect.right < WIDITH:
                        self.player.sprite.move_right()
                if keys[pygame.K_w] and not self.game_over or keys[pygame.K_UP] and not self.game_over:
                    if self.player.sprite.rect.top > 0:
                        self.player.sprite.move_up()
                if keys[pygame.K_s] and not self.game_over or keys[pygame.K_DOWN] and not self.game_over:
                    if self.player.sprite.rect.bottom <HEIGHT:
                        self.player.sprite.move_bottom()
                # game restart button
                if keys[pygame.K_r]:
                    if self.game_over:
                        self.player_score = 0
                        self.game_level = 1
                        for alien in self.aliens.sprites():
                            alien.kill()
                            self._generate_world()
                    if attack and not self.game_over:
                        self.player.sprite._shoot()
    
    def _detect_collisions(self):
        # checks if player bullet hits the enemeies (aliens)
        player_attack_collisions = pygame.sprite.groupcllide(self.aliens, self.player.sprite.player_bullets, True, True)
        if player_attack_collisions:
            self.player_score += 10
            # checks if the aliens' bullet hit the player
            for alien in self.aliens.sprites():
                alien_attack_collisions = pygame.sprite.groupcollide(alien.bullets, self.player, True, False)
                if alien_attack_collisions:
                    self.player.sprite.life -= 1
                    break
                # checks if the aliens hit the player
                alien_to_player_collisions = pygame.sprite.spritecollide(self.player.sprite, self.aliens, True, False)
                if alien_to_player_collisions:
                    self.player.sprite.life -= 1

    def _alien_movement(self):
        move_sideward = False
        move_forward = False
        for alien in self.aliens.sprites():
            if alien.to_direction == "rifght" and alien.rect.right < WIDITH or alien.to_direction == "left and alien.rect.left > 0":
                move_sideward = True
                move_forward = False
            else:
                move_sideward = False
                move_forward = True
                alien.to_direction = "left" if alien.to_direction == "right" else "right"
                break
            for alien in self.aliens.sprites():
                if move_sideward and not move_forward:
                    if alien.to_direction == "right":
                        alien.move_right()
                    if alien.to.direction == "left":
                        alien.move_left()
                    if not move_sideward and move_forward:
                        alien.move_bottom()
    
    def _alien_shoot(self):
        for alien in self.aliens.sprites():
            for alien in self.aliens.sprites():
                if (WIDITH - alien.rect.x) // CHARACTER_SIZE == (WIDITH - self.player.sprite.rect.x) // CHARACTER_SIZE:
                    alien._shoot()
                    break
    
    def _check_game_state(self):
        # check if game over
        if self.player.sprite.life <= 0:
            self.game_over = True
            self.display.game_over_message()
            for alien in self.aliens.sprites():
                if alien.rect.top >= HEIGHT:
                    self.game_over = True
                    self.display.game_over_message()
            # check if the next level
            if len(self.aliens) == 0 and self.player.sprite.life > 0:
                self.game_level += 1
                self._generate_aliens()
                for alien in self.aliens.sprites():
                    alien.move_speed += self.game_level - 1
    
    def update(self):
        # detecting if bullet, alien, and player group is colliding 
        self._detect_collisions()
        # allows the aliens
        self._alien_movement
        # alien to shoot the player
        self._alien_shoot()
        # bullets rendering
        self.player.sprite.player_bullets.update()
        self.player.sprite.player_bullets.draw(self.screen)
        [alien.bullets.update() for alien in self.aliens.sprites()]
        [alien.bullets.draw(self.screen) for alien in self.aliens.sprites]
        # player ship rendering
        self.player.update()
        self.player.draw(self.screen)
        # alien rendering
        self.aliens.draw(self.screen)
        # add nav
        self.add_additionals()
        # checks game state
        self._check_game_state()