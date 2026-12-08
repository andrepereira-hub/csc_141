import pygame

class Ship:
    """class to manage the ship"""
    def __init__(self, ai_game):
        """initialize the ship and set its starting position"""
        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = self.screen.get_rect()

        # load ship image (Had AI help me troubleshoot this part) and get its rect
        from pathlib import Path
        image_path = Path(__file__).parent / "media" / "ship.png"
        self.image = pygame.image.load(str(image_path)).convert_alpha()
        self.rect = self.image.get_rect()

        # start each new ship in the center of the screen
        self.rect.center = self.screen_rect.center
        self.moving_right = False
        self.moving_left = False

        # ships exact horizontal position
        self.x = float(self.rect.x)

    def update(self):
        """update ship's position based on movement flag"""
        if self.moving_right:
            self.x += self.settings.ship_speed
        if self.moving_left:
            self.x -= self.settings.ship_speed
        self.x = max(0, min(self.x, self.screen_rect.width - self.rect.width))
        self.rect.x = self.x
    
    def blitme(self):
        """draw ship at current location"""
        self.screen.blit(self.image, self.rect)