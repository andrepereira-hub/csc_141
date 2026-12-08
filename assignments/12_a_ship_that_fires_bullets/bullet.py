import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self, ai_game):
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.image = pygame.Surface(
            (self.settings.bullet_width, self.settings.bullet_height)
        )
        self.image.fill((255, 220, 40))
        self.rect = self.image.get_rect(midtop=ai_game.ship.rect.midtop)

    def update(self):
        self.rect.y -= self.settings.bullet_speed

    def draw_bullet(self):
        self.screen.blit(self.image, self.rect)