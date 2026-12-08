import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien

class AlienInvasion:
    '''Overall class to manage game assets and behavior.'''
    def __init__(self):
        pygame.init()

        self.settings = Settings()

        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load("assignments/12_a_ship_that_fires_Bullets/media/music.wav")
        pygame.mixer.music.set_volume(0.25)
        pygame.mixer.music.play(-1)

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height))
        self.background = pygame.image.load('assignments/12_a_ship_that_fires_Bullets/media/space.jpg')
        self.background = pygame.transform.scale(self.background,(self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")
        self.clock = pygame.time.Clock()

        self.ship = Ship(self)
        ship_size = (
            int(getattr(self.settings, 'ship_width', self.ship.rect.width) * 1.1),
            int(getattr(self.settings, 'ship_height', self.ship.rect.height) * 1.1),
        )
        if ship_size != self.ship.image.get_size():
            center = self.ship.rect.center
            self.ship.image = pygame.transform.scale(
                self.ship.image, ship_size
            )
            self.ship.rect = self.ship.image.get_rect(center=center)

        # Start the ship horizontally centered above the bottom of the screen.
        self.ship.rect.midbottom = (
            self.screen.get_rect().centerx,
            self.screen.get_rect().bottom,
        )
        if hasattr(self.ship, 'x'):
            self.ship.x = float(self.ship.rect.x)

        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()
        self.moving_forward = False
        self.moving_backward = False
        self._create_fleet()

    def _create_fleet(self):
        """Create a fleet using the size and position data of Alien."""
        sample_alien = Alien(self)
        alien_width = sample_alien.rect.width
        alien_height = sample_alien.rect.height

        spacing_x = 2 * alien_width
        spacing_y = 2 * alien_height
        available_width = self.screen.get_width() - 2 * alien_width
        columns = max(1, available_width // spacing_x)

        available_height = (
            self.screen.get_height()
            - self.ship.rect.height
            - 3 * alien_height
        )
        rows = max(1, available_height // spacing_y)

        for row in range(rows):
            for column in range(columns):
                alien = Alien(self)
                alien.rect.x = alien_width + column * spacing_x
                alien.rect.y = alien_height + row * spacing_y

                # Keep float position attributes (when used by Alien.update)
                # in sync with the fleet's starting rectangle position.
                if hasattr(alien, 'x'):
                    alien.x = float(alien.rect.x)
                if hasattr(alien, 'y'):
                    alien.y = float(alien.rect.y)

                self.aliens.add(alien)

    def run_game(self):
        while True:
            self._check_events()
            self.ship.update()
            if self.moving_forward:
                self.ship.rect.y = max(0, self.ship.rect.y - 3)
                if hasattr(self.ship, 'y'):
                    self.ship.y = float(self.ship.rect.y)
            if self.moving_backward:
                self.ship.rect.y = min(
                    self.screen.get_rect().bottom - self.ship.rect.height,
                    self.ship.rect.y + 3,
                )
                if hasattr(self.ship, 'y'):
                    self.ship.y = float(self.ship.rect.y)
            self._update_bullets()
            self.aliens.update()
            self._update_screen()
            self.clock.tick(60)

    def _check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)

    def _update_bullets(self):
        self.bullets.update()
        pygame.sprite.groupcollide(self.bullets, self.aliens, True, True)

        if len(self.aliens) == 0:
            self.create_fleet()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

    def create_fleet(self):
        """Create a new fleet when all aliens have been destroyed."""
        self._create_multiple()

    def _update_screen(self):
        self.screen.blit(self.background, (0, 0))


        for bullet in self.bullets:
            bullet.draw_bullet()

        self.aliens.draw(self.screen)
        self.ship.blitme()
        pygame.display.flip()

    def _check_keydown_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = True
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = True
        elif event.key in (pygame.K_q, pygame.K_ESCAPE):
            pygame.quit()
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.moving_forward = True
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.moving_backward = True

    def _check_keyup_events(self, event):
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False
        elif event.key in (pygame.K_UP, pygame.K_w):
            self.moving_forward = False
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.moving_backward = False

    def _fire_bullet(self):
        if len(self.bullets) < self.settings.bullets_allowed:
            self.bullets.add(Bullet(self))

if __name__ == '__main__':
    game = AlienInvasion()
    game.run_game()