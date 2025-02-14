import pygame
from player import Player
import globalconstants as C

from screens.ui.controls_screen_ui import ControlsScreenUI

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
        self.ui = ControlsScreenUI(game)
        self.max_players = C.MAX_PLAYERS
        # ... rest of the code stays the same 