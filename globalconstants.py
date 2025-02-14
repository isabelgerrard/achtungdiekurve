import colorsys
import pygame

def hsv_to_rgb(hue, saturation, value):
    """
    Convert HSV to RGB color
    hue: 0-360 degrees
    saturation: 0-100 percent
    value: 0-100 percent
    Returns: tuple of (r, g, b) from 0-255
    """
    # Convert to 0-1 range that colorsys expects
    h = hue / 360
    s = saturation / 100
    v = value / 100
    
    # Get rgb values in 0-1 range
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    
    # Convert to 0-255 range and return as integers
    return (int(r * 255), int(g * 255), int(b * 255))

# Window/Game Settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FPS = 60
GAME_TITLE = "Trail Game"

PLAYER_NAMES = ["fred", "greenlee", "pinkney", "bluebell", "willem", "greydon"]

# Player Settings
PLAYER_COLORS = {
    "fred": hsv_to_rgb(0, 100, 100),   # Red 
    "pinkney": hsv_to_rgb(82, 100, 100),  # Pink 
    "bluebell": hsv_to_rgb(49, 100, 100),  # Blue 
    "greenlee": hsv_to_rgb(32, 100, 100),  # Green
    "willem": hsv_to_rgb(11, 100, 100),  # Orange 
    "greydon": hsv_to_rgb(0, 0, 65),  # Grey 
    "head": hsv_to_rgb(17,89,100) # Yellow 
}

PLAYER_START_POSITIONS = [
    (WINDOW_WIDTH * 0.25, WINDOW_HEIGHT * 0.5),  # Left
    (WINDOW_WIDTH * 0.75, WINDOW_HEIGHT * 0.5),  # Right
    (WINDOW_WIDTH * 0.5, WINDOW_HEIGHT * 0.25),  # Top
    (WINDOW_WIDTH * 0.5, WINDOW_HEIGHT * 0.75),  # Bottom
]

PLAYER_RADIUS = 5
PLAYER_SPEED = 3
TRAIL_WIDTH = 2

# Screen Settings
MAX_PLAYERS = 6
LOADING_SCREEN_DURATION = 2  # seconds

# Font Settings
LARGE_FONT_SIZE = 48
MEDIUM_FONT_SIZE = 36
SMALL_FONT_SIZE = 24

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)

# File Paths
ASSETS_DIR = "assets"
FONTS_DIR = "fonts"
SAVES_DIR = "saves"

# Add these constants
GAME_AREA_MARGIN = 50  # Distance from screen edges
MIN_PLAYER_SPACING = 100  # Minimum distance between players 

# Player Selection UI
# PLAYER_UI_POSITIONS = {
#     "fred":     {"key": pygame.K_1, "pos": (-50, -44), "click_area": (30, 40, 150, 80)},
#     "greenlee": {"key": pygame.K_2, "pos": (-50, -22), "click_area": (30, 90, 150, 130)},
#     "pinkney":  {"key": pygame.K_3, "pos": (-50, 0),   "click_area": (30, 140, 150, 180)},
#     "bluebell": {"key": pygame.K_4, "pos": (-50, 22),  "click_area": (30, 190, 150, 230)},
#     "willem":   {"key": pygame.K_5, "pos": (-50, 44),  "click_area": (30, 240, 150, 280)},
#     "greydon":  {"key": pygame.K_6, "pos": (-50, 66),  "click_area": (30, 290, 150, 330)}
# } 