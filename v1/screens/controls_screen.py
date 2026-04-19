import pygame
from player import Player
from utils.globalconstants import (
    MAX_PLAYERS,
    PLAYER_NAMES
)
# Or use: import utils.globalconstants as GC    

import screens.ui.controls_screen_ui as ui
# from screens.ui.controls_screen_ui import ControlsScreenUI

class ControlsScreenState:
    """Class to hold the current state of the controls screen"""
    def __init__(self):
        self.players = []  # List of Player objects 
        self.waiting_for_key = False
        self.current_player = None
        self.current_key = None  # 'left' or 'right'

class ControlsScreen:
    def __init__(self, game):
        self.game = game
        self.state = ControlsScreenState()
        self.ui = ui.ControlsScreenUI(game)
        self.max_players = MAX_PLAYERS
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if self.state.waiting_for_key:
                self.assign_key(event.key)
            elif event.key == pygame.K_SPACE and len(self.state.players) >= 2:
                from screens.game_screen import GameScreen
                self.game.change_screen(GameScreen(self.game, self.state.players))
            else:
                # Check if key corresponds to a player selection
                for player_name, info in self.ui.PLAYER_UI_POSITIONS.items():
                    if event.key == info["key"]:
                        self.select_player(player_name)
                        break

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                clicked_player = self.ui.get_clicked_player(event.pos)
                if clicked_player:
                    self.select_player(clicked_player)

    def assign_key(self, key):
        if self.state.current_key == 'left':
            self.state.current_player.left_key = key
            self.state.current_key = 'right'
        elif self.state.current_key == 'right':
            self.state.current_player.right_key = key
            self.state.waiting_for_key = False
            self.state.current_key = None
            self.state.current_player = None
            
    def select_player(self, player_name):
        """Handle player selection by name"""
        if not self.state.waiting_for_key:  # Only allow selection if not waiting for keys
            player_index = PLAYER_NAMES.index(player_name)
            if player_index < self.max_players:
                player = Player(
                    name=player_name,
                    left_key=None, 
                    right_key=None
                )
                self.state.players.append(player)
                self.state.current_player = player
                self.state.waiting_for_key = True
                self.state.current_key = 'left'
    
    def draw(self):
        # Let the UI manager handle all drawing
        self.ui.draw(self.game.screen, self.state)
    
    def update(self):
        pass 