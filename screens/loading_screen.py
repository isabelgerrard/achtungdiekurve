import pygame
import time
import os
from screens.controls_screen import ControlsScreen

class LoadingScreen:
    def __init__(self, game):
        self.game = game
        self.start_time = time.time()
        self.duration = 5  # seconds
        # self.font = pygame.font.Font(None, 48)
        
        # Load and scale background image
        bg_path = os.path.join(game.asset_path, "backgrounds", "loading.png")
        self.bg_image = pygame.image.load(bg_path)
        self.bg_image = pygame.transform.scale(self.bg_image, (game.width, game.height))
        
    def handle_event(self, event):
        pass
        
    def update(self):
        if time.time() - self.start_time > self.duration:
            self.game.change_screen(ControlsScreen(self.game))
            
    def draw(self):
        # Draw background image
        self.game.screen.blit(self.bg_image, (0, 0))
        
        # Optional: Draw loading text over the background
        # text = self.font.render("Loading...", True, (255, 255, 255))
        # text_rect = text.get_rect(center=(self.game.width/2, self.game.height - 50))
        # self.game.screen.blit(text, text_rect) 