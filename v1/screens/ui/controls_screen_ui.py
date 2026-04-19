import pygame
import os
from utils.globalconstants import (
    PLAYER_NAMES,
    WHITE,
    MAX_PLAYERS
)

# %% ############################################################
# Controls Screen Constants

PLAYER_UI_SIZE = 70

# These offsets will be relative to screen center

# vertical spacing * (num player / 2) + height 

def get_player_positions(bg_width, bg_height, w, h):
    """Generate player positions based on background image dimensions"""
    VERTICAL_SPACING = 57  # Pixels between each player
    w_offset, h_offset = w/2, h/2
    FIRST_PLAYER_OFFSET = -(VERTICAL_SPACING * (MAX_PLAYERS / 2) + h_offset)  # Starting Y position from center (vertical)
    
    positions = {}
    x_pos = bg_width - 300 - w_offset
    
    for i, name in enumerate(PLAYER_NAMES):
        y_pos = FIRST_PLAYER_OFFSET + (i * VERTICAL_SPACING)
        positions[name] = {
            "key": getattr(pygame, f'K_{i+1}'),
            "pos": (x_pos, y_pos),
            "click_area": (x_pos-w_offset, y_pos-h_offset, x_pos+w_offset, y_pos+h_offset)
        }
    return positions

def get_ui_positions(bg_width, bg_height):
    """Generate UI element positions based on background dimensions"""
    # Position assign_keys_box relative to player positions
    right_margin = 150  # Match player positioning
    x_pos = bg_width//2 - right_margin + 18  # Slight offset for box alignment
    y_pos = -109  # Keep vertical position the same
    
    return {
        "assign_keys_box": (x_pos, y_pos)
    }

KEY_DISPLAY_OFFSETS = {
    "left": {"x": 200, "y": -20},
    "right": {"x": 200, "y": 20}
}

# %% ############################################################
# Controls Screen UI Functionality

class ControlsScreenUI:
    def __init__(self, game):
        self.game = game
        
        # Load and scale background first
        bg_path = os.path.join(game.asset_path, "backgrounds", "controls.png")
        original_bg = pygame.image.load(bg_path).convert_alpha()
        
        # Calculate scaling to fill window while maintaining aspect ratio
        bg_ratio = original_bg.get_width() / original_bg.get_height()
        window_ratio = game.width / game.height
        
        if window_ratio > bg_ratio:
            new_width = game.width
            new_height = int(game.width / bg_ratio)
        else:
            new_height = game.height
            new_width = int(game.height * bg_ratio)
        
        self.background = pygame.transform.scale(original_bg, (new_width, new_height))
        
        # Calculate position to center the background
        self.bg_x = (game.width - new_width) // 2
        self.bg_y = (game.height - new_height) // 2
        
        
        ui_path = os.path.join(game.asset_path, "ui", "controls_screen")

        # Load both active and inactive player sprites with scaling
        self.player_sprites = {}
        
        for player_name in PLAYER_NAMES:
            # Load original sprites first
            active_sprite = pygame.image.load(os.path.join(ui_path, f"{player_name}_active.png"))
            inactive_sprite = pygame.image.load(os.path.join(ui_path, f"{player_name}_inactive.png"))
            
            w = active_sprite.get_width() * PLAYER_UI_SIZE / 100
            h = active_sprite.get_height() * PLAYER_UI_SIZE / 100
            
            # Scale sprites maintaining aspect ratio
            self.player_sprites[player_name] = {
                'active': pygame.transform.smoothscale(active_sprite, (w, h)),
                'inactive': pygame.transform.smoothscale(inactive_sprite, (w, h))
            }

        # Get dynamic positions based on background size
        self.PLAYER_UI_POSITIONS = get_player_positions(self.bg_x, self.bg_y, w, h)
        self.UI_ASSET_POSITIONS = get_ui_positions(self.bg_x, self.bg_y)
        
        
        # Load static UI elements that should always be visible
        self.assign_keys_box = pygame.image.load(os.path.join(ui_path, "assign_keys_box.png"))
        
        # Add font for key display
        self.key_font = pygame.font.Font(None, 36)
        
    def get_formatted_key_name(self, key):
        """Convert pygame key to display format"""
        key_name = pygame.key.name(key).upper()
        # Handle special cases
        if key_name.startswith('LEFT') or key_name.startswith('RIGHT'):
            return key_name.split('_')[-1]  # Remove LEFT_ or RIGHT_ prefix
        return key_name
        
    def get_clicked_player(self, mouse_pos):
        """Return player name if click is in their area, None otherwise"""
        x, y = mouse_pos
        for player_name, info in self.PLAYER_UI_POSITIONS.items():
            screen_rect = self.game.screen_coords.to_screen_rect(info["click_area"])
            if (screen_rect[0] <= x <= screen_rect[2] and 
                screen_rect[1] <= y <= screen_rect[3]):
                return player_name
        return None
        
    def draw(self, screen, game_state):
        """Draw all UI elements based on current game state"""
        # Fill screen with black first
        screen.fill((0, 0, 0))
        
        # Draw scaled background at centered position
        screen.blit(self.background, (self.bg_x, self.bg_y))
        
        # Draw assign keys box
        screen.blit(
            self.assign_keys_box, 
            self.game.screen_coords.to_screen_pos(self.UI_ASSET_POSITIONS["assign_keys_box"])
        )
        
        # Get list of selected player names for easy checking
        selected_players = {player.name for player in game_state.players}
        
        # Draw all player sprites (active or inactive)
        for player_name in PLAYER_NAMES:
            sprite_pos = self.game.screen_coords.to_screen_pos(
                self.PLAYER_UI_POSITIONS[player_name]["pos"]
            )
            
            # Choose active or inactive sprite based on selection state
            sprite_state = 'active' if player_name in selected_players else 'inactive'
            sprite = self.player_sprites[player_name][sprite_state]
            
            screen.blit(sprite, sprite_pos)
            
            if player_name in selected_players:
                player = next(p for p in game_state.players if p.name == player_name)
                base_pos = self.PLAYER_UI_POSITIONS[player_name]["pos"]
                
                if player.left_key:
                    key_text = self.get_formatted_key_name(player.left_key)
                    text_surface = self.key_font.render(key_text, True, WHITE)
                    screen.blit(text_surface, self.game.screen_coords.to_screen_pos((
                        KEY_DISPLAY_OFFSETS["left"]["x"],
                        base_pos[1] + KEY_DISPLAY_OFFSETS["left"]["y"]
                    )))
                
                if player.right_key:
                    key_text = self.get_formatted_key_name(player.right_key)
                    text_surface = self.key_font.render(key_text, True, WHITE)
                    screen.blit(text_surface, self.game.screen_coords.to_screen_pos((
                        KEY_DISPLAY_OFFSETS["right"]["x"],
                        base_pos[1] + KEY_DISPLAY_OFFSETS["right"]["y"]
                    )))

    def draw_player_status(self, screen, player):
        """Draw player-specific UI elements like assigned keys"""
        pos = PLAYER_UI_POSITIONS[player.name]["pos"]
        # Draw assigned keys if they exist
        if player.left_key:
            key_name = pygame.key.name(player.left_key)
            # Draw left key indicator
        if player.right_key:
            key_name = pygame.key.name(player.right_key)
            # Draw right key indicator 