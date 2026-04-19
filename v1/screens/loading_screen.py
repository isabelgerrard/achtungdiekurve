import pygame
import time
import os
from screens.controls_screen import ControlsScreen

class LoadingScreen:
    def __init__(self, game):
        self.game = game
        self.start_time = time.time()
        self.duration = 4  # seconds
        # self.font = pygame.font.Font(None, 48)
        
        # Load and scale background to fill entire window
        bg_path = os.path.join(game.asset_path, "backgrounds", "loading.png")
        original_bg = pygame.image.load(bg_path).convert_alpha()  # Use convert_alpha() for PNG transparency
        
        # Calculate scaling to fill window while maintaining aspect ratio
        bg_ratio = original_bg.get_width() / original_bg.get_height()
        window_ratio = game.width / game.height
        
        if window_ratio > bg_ratio:  # Window is wider than background
            new_width = game.width
            new_height = int(game.width / bg_ratio)
        else:  # Window is taller than background
            new_height = game.height
            new_width = int(game.height * bg_ratio)
        
        self.bg_image = pygame.transform.scale(original_bg, (new_width, new_height))
        
        # Calculate position to center the background
        self.bg_x = (game.width - new_width) // 2
        self.bg_y = (game.height - new_height) // 2
        
    def handle_event(self, event):
        pass
        
    def update(self):
        if time.time() - self.start_time > self.duration:
            self.game.change_screen(ControlsScreen(self.game))
            
    def draw(self):
        # Fill screen with black first
        self.game.screen.fill((0, 0, 0))
        # Draw scaled background at centered position
        self.game.screen.blit(self.bg_image, (self.bg_x, self.bg_y))
        
        # Optional: Draw loading text over the background
        # text = self.font.render("Loading...", True, (255, 255, 255))
        # text_rect = text.get_rect(center=(self.game.width/2, self.game.height - 50))
        # self.game.screen.blit(text, text_rect) 