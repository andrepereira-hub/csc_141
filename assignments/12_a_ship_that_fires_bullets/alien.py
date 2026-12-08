import pygame
from pygame.sprite import Sprite

class Alien(Sprite):

	def __init__(self, ai_game):
		super().__init__()
		self.screen = ai_game.screen
		self.settings = ai_game.settings

		# Load the image (Had AI help me troubleshoot this part)
		image_path = ("assignments/12_a_ship_that_fires_Bullets/media/alien.png")
		self.image = pygame.image.load(str(image_path))
		self.image = pygame.transform.scale(
			self.image,
			(max(1, self.image.get_width() // 8), max(1, self.image.get_height() // 8)),
		)
		self.rect = self.image.get_rect()
		self.rect.x = self.rect.width
		self.rect.y = self.rect.height
		self.x = float(self.rect.x)

	def update(self):
		"""Move the alien back and forth horizontally."""
		self.x += self.settings.alien_speed * self.settings.alien_direction
		self.x = max(0, min(self.x, self.screen.get_width() - self.rect.width))
		self.rect.x = round(self.x)

		# Reverse direction when the alien reaches either edge.
		if self.check_edges():
			self.settings.alien_direction *= -1

	def check_edges(self):
		"""Return True when the alien reaches a horizontal screen edge."""
		screen_rect = self.screen.get_rect()
		return self.rect.right >= screen_rect.right or self.rect.left <= screen_rect.left