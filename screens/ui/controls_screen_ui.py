import pygame
import os
import globalconstants as C

# %% ############################################################
# Controls Screen Constants

PLAYER_UI_POSITIONS = { # left, top, right, bottom
    # ... positions stay the same
} 

# %% ############################################################
# Controls Screen UI Functionality

class ControlsScreenUI:
    def __init__(self, game):
        self.game = game
        
        # Load background
        bg_path = os.path.join(game.asset_path, "backgrounds", "controls.png")
        self.background = pygame.image.load(bg_path)
        self.background = pygame.transform.scale(self.background, (game.width, game.height))
        
        # Load player sprites
        self.player_sprites = {}
        for player_name in C.PLAYER_NAMES:
            sprite_path = os.path.join(
                game.asset_path, 
                "ui", 
                "controls_screen", 
                f"{player_name}.png"
            )
            self.player_sprites[player_name] = pygame.image.load(sprite_path)
        # ... rest of the code stays the same 