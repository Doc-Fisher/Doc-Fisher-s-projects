class Settings:
    def __init__(self):
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)

        self.ship_limit = 3

        self.fleet_drop_speed = 8

        self.bullet_width = 6
        self.bullet_height = 18
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 10

        self.speedup_scale = 1.5
        self.score_scale = 2

        self.initialize_dynamic_settings()

    def initialize_dynamic_settings(self):
        self.ship_speed = 2.8
        self.bullet_speed = 2.5
        self.alien_speed = 1.25

        self.fleet_direction = 1 #1向右移动，-1向左移动

        self.alien_points = 10

    def increase_speed(self):
        self.alien_speed *= self.speedup_scale
        self.alien_points *= self.score_scale