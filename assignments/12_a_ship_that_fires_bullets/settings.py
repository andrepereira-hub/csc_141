class Settings:
    def __init__(self):
        # screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.fullscreen = False
        self.bg_color = (10, 10, 30)
        self.background_image = "assignments/12_a_ship_that_fires_Bullets/media/space.jpg"

        # ship settings
        self.ship_image = "assignments/12_a_ship_that_fires_Bullets/media/ship.png"
        self.ship_width = 50
        self.ship_height = 50
        self.ship_scale = 0.5
        self.ship_speed = 3

        # alien settings
        self.alien_image = "assignments/12_a_ship_that_fires_Bullets/media/alien.png"
        self.alien_width = 5
        self.alien_height = 5
        self.alien_speed = 0.75
        self.alien_direction = 1

        # bullet settings
        self.bullet_speed = 4.0
        self.bullet_width = 6
        self.bullet_height = 25
        self.bullets_allowed = 10

        # music settings
        self.music_file = "assignments/12_a_ship_that_fires_Bullets/media/music.mp4"
        self.music_volume = 0.5
        self.gun_sound_file = "assignments/12_a_ship_that_fires_Bullets/media/pew.mp4"